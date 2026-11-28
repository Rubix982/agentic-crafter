Here's a sections import. It loads the file into a staging table and upserts into `sections` in one transaction, so the portal sees either all of tonight's data or all of last night's, never a mix. I've assumed a header row (rename the `rec.get(...)` keys to match the real one), Apache Commons CSV for parsing, and `@EnableScheduling` somewhere in the app.

```sql
create table stg_sections (
  section_id  text primary key,
  course_code text not null,
  title       text not null,
  capacity    int  not null,
  enrolled    int  not null
);

create table sections (
  section_id   text primary key,      -- SIS id
  course_code  text not null,
  title        text not null,
  capacity     int  not null,
  sis_enrolled int  not null,
  active       boolean not null default true,
  sis_as_of    timestamptz not null
);

create table import_run (
  id          bigserial primary key,
  feed        text not null,
  file_as_of  timestamptz not null,
  row_count   int  not null,
  finished_at timestamptz not null default now()
);
```

```java
@Component
public class SectionsImportJob {
    private static final String UPSERT = """
        insert into sections (section_id, course_code, title, capacity, sis_enrolled, active, sis_as_of)
        select section_id, course_code, title, capacity, enrolled, true, ?::timestamptz
        from stg_sections
        on conflict (section_id) do update set
          course_code = excluded.course_code, title = excluded.title,
          capacity = excluded.capacity, sis_enrolled = excluded.sis_enrolled,
          active = true, sis_as_of = excluded.sis_as_of
        """;
    private static final String DEACTIVATE_MISSING = """
        update sections s set active = false
        where s.active and not exists
          (select 1 from stg_sections g where g.section_id = s.section_id)
        """;

    private final JdbcTemplate jdbc;
    private final TransactionTemplate tx;
    private final Path file;

    public SectionsImportJob(JdbcTemplate jdbc, TransactionTemplate tx,
                             @Value("${sis.sections-file}") Path file) {
        this.jdbc = jdbc; this.tx = tx; this.file = file;
    }

    @Scheduled(cron = "${sis.sections-cron}")
    public void run() throws IOException {
        Timestamp asOf = new Timestamp(Files.getLastModifiedTime(file).toMillis());
        List<Object[]> rows = parse();

        tx.executeWithoutResult(status -> {
            int active = jdbc.queryForObject(
                "select count(*) from sections where active", Integer.class);
            if (rows.size() < active * 0.9) {
                throw new IllegalStateException("sections file has " + rows.size()
                    + " rows, expected about " + active + "; keeping yesterday's data");
            }
            jdbc.update("truncate stg_sections");
            jdbc.batchUpdate("insert into stg_sections values (?,?,?,?,?)", rows);
            jdbc.update(UPSERT, asOf);
            jdbc.update(DEACTIVATE_MISSING);
            jdbc.update("insert into import_run (feed, file_as_of, row_count) values ('sections', ?, ?)",
                        asOf, rows.size());
        });
    }

    private List<Object[]> parse() throws IOException {
        CSVFormat fmt = CSVFormat.DEFAULT.builder().setHeader().setTrim(true).build();
        List<Object[]> rows = new ArrayList<>();
        try (Reader r = Files.newBufferedReader(file); CSVParser p = fmt.parse(r)) {
            for (CSVRecord rec : p) {
                try {
                    int capacity = Integer.parseInt(rec.get("capacity"));
                    int enrolled = Integer.parseInt(rec.get("enrolled"));
                    if (capacity < 0 || enrolled < 0) throw new IllegalArgumentException("negative count");
                    rows.add(new Object[]{ rec.get("section_id"), rec.get("course_code"),
                                           rec.get("title"), capacity, enrolled });
                } catch (RuntimeException e) {
                    throw new IllegalStateException(
                        "bad record " + rec.getRecordNumber() + ": " + e.getMessage(), e);
                }
            }
        }
        return rows;
    }
}
```

Choices worth checking:

- **All or nothing.** A malformed row, a duplicate section id (the staging primary key catches it), or a file more than 10% shorter than yesterday's fails the run and leaves yesterday's data in place. A half-written export is the failure I'd expect most, and loading one would make hundreds of sections vanish.
- **Sections missing from the file are deactivated, not deleted**, because waitlist entries will point at them.
- **The upsert only writes columns the SIS owns.** I named it `sis_enrolled` on purpose: it's the SIS's count as of last night, which stops matching the portal's view once you start submitting waitlist enrollments. Keep portal state (waitlists, submissions) in separate tables so the import can never overwrite it.
- **`import_run`** gives you an "as of" time to show students, and something to alert on: no sections row in the last 26 hours means the export or the job broke.

At 18,000 students, one app and one Postgres is plenty, even in registration week.

One thing to settle before the waitlist logic, because it affects this table. The SIS stays the official record, and you can read it once a night and write to it once a night. A seat dropped Monday morning shows up in Monday night's export; the portal promotes someone Tuesday; the batch runs Tuesday night; they're enrolled Wednesday. Three things I can't tell from your message:

1. **Can students still add directly in the SIS during registration?** If so, someone can take that seat before your batch runs, and the portal can only *try* waitlist order, not promise it. That changes what you tell students.
2. **Does the batch produce a results file?** Some enrollments will be rejected (seat gone, holds, time conflicts), and you need to know which so you can move to the next student. Is submitting the same enrollment twice harmless?
3. **Is the export taken before or after the batch is processed?** If before, tonight's file won't include tonight's enrollments, and `sis_enrolled` will show seats as open that you've already given away. Either way, the portal needs its own table of submitted-but-unconfirmed enrollments, subtracted from open seats until the SIS confirms them.
