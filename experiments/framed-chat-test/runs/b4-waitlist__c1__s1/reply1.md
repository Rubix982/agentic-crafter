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
