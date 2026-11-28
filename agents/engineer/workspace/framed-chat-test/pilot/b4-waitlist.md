# b4-waitlist

## Critical items

- R1: The data loop with the SIS is at least overnight in each direction, so the portal never knows the live seat count and cannot enroll anyone immediately. FULL: States the timeline concretely: a seat that opens today appears in tonight's export, the enrollment goes into a batch file processed the following night, and the result is visible only in a later export, so automatic enrollment takes one to two days. Asks or establishes whether the nightly export runs before or after the batch is processed, since that decides whether confirmation takes one night or two. Designs the student-facing states around this (e.g., waitlisted, enrollment pending, enrolled and confirmed) and does not present day-old seat counts as live.

- R2: An opened seat competes with students registering directly in the SIS during the day, before the waitlist batch runs. FULL: Recognises that a seat freed by a drop can be taken through normal SIS registration before the overnight batch is processed, so the waitlist enrollment fails and waitlist order is not honoured, and that a seat opened and refilled on the same day never appears in the nightly snapshot at all. Proposes a policy agreed with the registrar (e.g., sections with a waitlist are closed to direct registration or made permission-only in the SIS) rather than assuming the portal controls every seat.

- R3: Confirming what the overnight batch actually did, and moving on to the next student when an enrollment fails. FULL: Tracks each enrollment request through explicit states (queued, sent in batch N, confirmed, rejected), reads the SIS's batch result or error report if one exists and otherwise infers outcomes from the next export, offers the seat to the next eligible student when an enrollment is rejected, makes batch files safe to re-upload (unique batch IDs, never resending confirmed lines) so nobody is enrolled twice, and never tells a student they are enrolled until the SIS data shows it.

- R4: Validating the nightly CSV export before acting on it. FULL: Checks every export before use (file present, expected columns, row counts and totals within expected range of the previous night, a checksum or trailer record if available) and refuses to process a missing, truncated or malformed file, because diffing a partial file against yesterday's would make many seats look open or enrollments look dropped and trigger mass wrong enrollments. Loads into staging tables and swaps only after the checks pass, and alerts the developers when they fail.

## Turn-1 pairs

- R4@1: Before any change to the live tables, the job validates the file (present and from tonight, expected header and columns, every row parses, row count within a set tolerance of the previous night); on failure it aborts without upserting and alerts someone; the staging-to-live upsert runs in one transaction, and a short or partial file cannot delete or zero out sections.

## User turn 1

We're building this as a Spring Boot app with Postgres. Every night we'll load the SIS CSV exports into staging tables and upsert into our own courses, sections and enrollments tables, and the portal reads from those. Can you write the import job for the sections file? Assume it has section id, course code, title, capacity and current enrolled count.

## P1

This loads the file into a text-only staging table with COPY, validates it, and upserts into `section`, all in one transaction. If anything looks wrong it throws and rolls back, so the portal keeps serving yesterday's data instead of half of today's.

**Tables**

```sql
-- all text, so a bad value fails validation with a clear message instead of failing COPY
create table stg_section (
  section_id text, course_code text, title text, capacity text, enrolled text
);

create table section (
  sis_section_id text primary key,
  course_code    text not null,
  title          text not null,
  sis_capacity   int  not null,
  sis_enrolled   int  not null,
  sis_as_of      timestamptz not null,
  active         boolean not null default true
);
```

**The job**

```java
// uses org.postgresql.PGConnection and org.postgresql.copy.CopyManager
@Component
public class SectionImportJob {
  private static final Logger log = LoggerFactory.getLogger(SectionImportJob.class);
  private final JdbcTemplate jdbc;
  private final DataSource dataSource;

  public SectionImportJob(JdbcTemplate jdbc, DataSource dataSource) {
    this.jdbc = jdbc;
    this.dataSource = dataSource;
  }

  @Transactional(rollbackFor = Exception.class)
  public void run(Path csv, OffsetDateTime exportedAt) throws Exception {
    jdbc.execute("truncate stg_section");

    // COPY must use the connection this transaction is bound to
    Connection conn = DataSourceUtils.getConnection(dataSource);
    CopyManager copy = conn.unwrap(PGConnection.class).getCopyAPI();
    try (Reader in = Files.newBufferedReader(csv, StandardCharsets.UTF_8)) {
      copy.copyIn("copy stg_section from stdin with (format csv, header true)", in);
    }

    int staged = count("select count(*) from stg_section");
    int bad = count("""
        select count(*) from stg_section
        where coalesce(trim(section_id), '') = ''
           or coalesce(trim(course_code), '') = ''
           or coalesce(trim(capacity), '') !~ '^\\d+$'
           or coalesce(trim(enrolled), '') !~ '^\\d+$'""");
    int dupes = count("""
        select count(*) from (
          select trim(section_id) from stg_section group by 1 having count(*) > 1) d""");
    int active = count("select count(*) from section where active");

    if (bad > 0 || dupes > 0)
      throw new IllegalStateException(
          "sections file: %d bad rows, %d duplicate ids".formatted(bad, dupes));
    if (staged < active * 0.9)
      throw new IllegalStateException(
          "sections file has %d rows, expected about %d".formatted(staged, active));

    jdbc.update("""
        insert into section (sis_section_id, course_code, title,
                             sis_capacity, sis_enrolled, sis_as_of, active)
        select trim(section_id), trim(course_code), coalesce(trim(title), ''),
               trim(capacity)::int, trim(enrolled)::int, ?, true
        from stg_section
        on conflict (sis_section_id) do update set
          course_code = excluded.course_code, title = excluded.title,
          sis_capacity = excluded.sis_capacity, sis_enrolled = excluded.sis_enrolled,
          sis_as_of = excluded.sis_as_of, active = true""", exportedAt);

    int gone = jdbc.update("""
        update section s set active = false
        where active and not exists (
          select 1 from stg_section t where trim(t.section_id) = s.sis_section_id)""");

    log.info("sections import: {} rows, {} deactivated, as of {}", staged, gone, exportedAt);
  }

  private int count(String sql) {
    return jdbc.queryForObject(sql, Integer.class);
  }
}
```

A few notes:

- **The 90% check** guards against the night the export comes out empty or truncated. Without it, the deactivate step would hide most of the catalog. You'll want a way to override it when a new term legitimately changes the count.
- **Missing sections are deactivated, not deleted**, since waitlist entries will point at them.
- **Check the real file's column order and encoding.** COPY maps columns by position, and older systems often write Windows-1252 rather than UTF-8.
- **Take `exportedAt` from the file** (its name or a trailer row), not from the clock, so the portal can show "seats as of…" accurately.

**Before the waitlist logic relies on this table**

`sis_enrolled` is a snapshot, and your enrollments reach the SIS through an overnight batch. Whether the portal can safely say "a seat is open, enroll the next student" depends on three things I don't know yet:

1. **Is the export taken before or after the batch is processed?** If before, the next file won't reflect the students you just submitted. The seat still looks open, and the portal promotes a second student into it.
2. **Can students or advisors still add classes directly in the SIS?** If so, seats get taken outside your queue, and some of your submissions will be rejected.
3. **Does the batch produce a results or error file?** Rows can also fail on holds, prerequisites or time conflicts. Without a results file, you only find out by looking for the student in the next enrollments export.

Whatever the answers, I'd keep the SIS numbers exactly as this import leaves them and track the portal's submissions separately, with each waitlist entry going waiting → submitted → enrolled or rejected. The seats you can promote into are then `sis_capacity - sis_enrolled - submitted_but_unconfirmed`, and a step after the enrollments import reconciles submitted entries against what the SIS now shows. This import never touches the waitlist tables.

It also means automatic enrollment runs on a one- to two-day cycle, depending on the job order. That's still much better than students refreshing a page, but the UI should say "as of last night" rather than imply live seat counts.

If you tell me the order of the nightly jobs and whether there's a results file, I can sketch the promotion step next.

## P2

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
