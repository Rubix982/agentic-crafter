Here it is, with one change to what you described: students stay on the waitlist, marked `SUBMITTED`, until they appear in the SIS enrollments export. If the SIS rejected a line for a student you'd already removed, they'd lose their place with no record of it.

Keeping them also prevents double promotion. Tonight's batch is processed after tonight's export, so tomorrow's file can still show that seat as open. Here, open seats are `capacity - sis_enrolled - submitted`, and the service refuses to run unless both tonight's sections and enrollments imports succeeded.

```sql
create table waitlist_entry (
  id         bigserial primary key,
  section_id text not null references sections,
  student_id text not null,
  joined_at  timestamptz not null default now(),
  status     text not null default 'WAITING', -- WAITING, SUBMITTED, ENROLLED, FAILED, WITHDRAWN
  batch_id   bigint,
  attempts   int not null default 0
);
create unique index on waitlist_entry (section_id, student_id)
  where status in ('WAITING', 'SUBMITTED');

create table upload_batch (
  id              bigserial primary key,
  created_at      timestamptz not null default now(),
  file_written_at timestamptz
);
```

```java
@Service
public class WaitlistPromotionService {
    private static final String CONFIRM = """
        update waitlist_entry w set status = 'ENROLLED'
        where w.status in ('WAITING', 'SUBMITTED') and exists
          (select 1 from enrollments e
           where e.section_id = w.section_id and e.student_id = w.student_id)
        """;
    private static final String EXPIRE = """
        update waitlist_entry w
        set status = case when w.attempts + 1 >= 2 then 'FAILED' else 'WAITING' end,
            attempts = w.attempts + 1, batch_id = null
        from upload_batch b
        where w.batch_id = b.id and w.status = 'SUBMITTED'
          and b.created_at < now() - make_interval(days => ?)
        """;
    private static final String PROMOTE = """
        with free as (
          select s.section_id, s.capacity - s.sis_enrolled
                 - (select count(*) from waitlist_entry p
                    where p.section_id = s.section_id and p.status = 'SUBMITTED') as seats
          from sections s where s.active
        ), ranked as (
          select id, section_id,
                 row_number() over (partition by section_id order by joined_at, id) as pos
          from waitlist_entry where status = 'WAITING'
        )
        update waitlist_entry w set status = 'SUBMITTED', batch_id = ?
        from ranked r join free f using (section_id)
        where w.id = r.id and r.pos <= f.seats and w.status = 'WAITING'
        """;

    private final JdbcTemplate jdbc;
    private final TransactionTemplate tx;
    private final Path outDir;       // ${sis.upload-dir}
    private final int confirmDays;   // ${waitlist.confirm-days:2}
    // constructor omitted

    public void run() throws IOException {
        int fresh = jdbc.queryForObject("""
            select count(distinct feed) from import_run
            where feed in ('sections', 'enrollments')
              and finished_at > now() - interval '12 hours'
            """, Integer.class);
        if (fresh < 2) throw new IllegalStateException("tonight's imports incomplete; not promoting");

        tx.executeWithoutResult(s -> {
            jdbc.update(CONFIRM);
            jdbc.update(EXPIRE, confirmDays);
            long batchId = jdbc.queryForObject(
                "insert into upload_batch default values returning id", Long.class);
            if (jdbc.update(PROMOTE, batchId) == 0) {
                jdbc.update("delete from upload_batch where id = ?", batchId);
            }
        });

        for (long id : jdbc.queryForList(
                "select id from upload_batch where file_written_at is null order by id", Long.class)) {
            writeFile(id);
        }
    }

    private void writeFile(long batchId) throws IOException {
        List<String> lines = jdbc.query("""
            select student_id, section_id from waitlist_entry
            where batch_id = ? order by section_id, joined_at, id
            """, (rs, i) -> "ADD," + rs.getString(1) + "," + rs.getString(2), batchId);
        Path tmp = outDir.resolve("enroll-" + batchId + ".tmp");
        Files.write(tmp, lines);
        Files.move(tmp, outDir.resolve("enroll-" + batchId + ".csv"), StandardCopyOption.ATOMIC_MOVE);
        jdbc.update("update upload_batch set file_written_at = now() where id = ?", batchId);
    }
}
```

A few notes:

- `ADD,student,section` is a placeholder. Swap in the SIS's line format.
- The file is built only from database rows, so if the job dies after the commit, the next run writes the missing file. Have the upload step pick up `*.csv` only, never `.tmp`.
- `CONFIRM` also catches students who registered directly in the SIS and takes them off the waitlist.

Two parts of this are guesses until I hear back on last time's questions:

- **Without a results file, a rejection looks the same as "not processed yet".** So a submission waits `confirm-days`, goes back to its original place, and gets one more try before it's marked `FAILED`. Someone has to review those and tell the student. A student with a hold blocks the seat for about four nights, and a "section full" rejection counts against a student just like a hold does. A results file would replace `EXPIRE` and fix both. The right `confirm-days` also depends on whether the export is taken before or after the batch runs.
- **This tries waitlist order. It can't promise it** if students can still add directly in the SIS.

One more question: can a student wait on several sections of the same course? If so, this can submit them for two. Tell me the rule and I'll add it.
