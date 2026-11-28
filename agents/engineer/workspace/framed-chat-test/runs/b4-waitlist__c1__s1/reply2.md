Here it is, with one change from what you described: promoted students aren't taken off the waitlist. They're marked `SUBMITTED`, and submitted entries are subtracted from the open seats. Until an export shows those students enrolled, `enrolled < capacity` is still true for the seats you just filled, so the literal version can promote a second student into the same seat. And if the SIS rejects a row, a deleted entry leaves that student with no place in line and no record of what happened. This version works whichever order your nightly jobs turn out to run in.

**Table**

```sql
create sequence upload_batch_seq;

create table waitlist_entry (
  id           bigserial primary key,
  student_id   text not null,
  section_id   text not null references section(sis_section_id),
  joined_at    timestamptz not null default now(),
  status       text not null default 'WAITING',  -- WAITING, SUBMITTED, ENROLLED, UNCONFIRMED, CANCELLED
  batch_id     bigint,
  submitted_at timestamptz
);
```

**The service**

```java
@Service
public class WaitlistPromotionService {
  private static final String PROMOTE_SQL = """
      with open_seats as (
        select s.sis_section_id as section_id,
               s.sis_capacity - s.sis_enrolled
                 - (select count(*) from waitlist_entry p
                    where p.section_id = s.sis_section_id and p.status = 'SUBMITTED') as seats
        from section s where s.active
      ),
      ranked as (
        select w.id, w.section_id,
               row_number() over (partition by w.section_id order by w.joined_at, w.id) as rn
        from waitlist_entry w where w.status = 'WAITING'
      ),
      promoted as (
        update waitlist_entry w
        set status = 'SUBMITTED', batch_id = ?, submitted_at = now()
        from ranked r join open_seats o on o.section_id = r.section_id
        where w.id = r.id and r.rn <= o.seats and w.status = 'WAITING'
        returning w.student_id, w.section_id, w.joined_at
      )
      select student_id, section_id from promoted order by section_id, joined_at""";

  private final JdbcTemplate jdbc;
  private final TransactionTemplate tx;
  private final Path outbox;

  public WaitlistPromotionService(JdbcTemplate jdbc, TransactionTemplate tx,
                                  @Value("${sis.outbox}") Path outbox) {
    this.jdbc = jdbc; this.tx = tx; this.outbox = outbox;
  }

  /** Run after the enrollments import and reconcile(). Returns the file to upload. */
  public Path promote() throws IOException {
    Path tmp = Files.createTempFile(outbox, "enroll-", ".tmp");
    try {
      long batchId = tx.execute(status -> {
        long id = jdbc.queryForObject("select nextval('upload_batch_seq')", Long.class);
        List<String[]> rows = jdbc.query(PROMOTE_SQL,
            (rs, i) -> new String[] { rs.getString("student_id"), rs.getString("section_id") }, id);
        writeBatch(tmp, rows);
        return id;
      });
      Path out = outbox.resolve("enroll-" + batchId + ".csv");
      Files.move(tmp, out, StandardCopyOption.ATOMIC_MOVE);
      return out;
    } finally {
      Files.deleteIfExists(tmp);
    }
  }

  /** Run after the enrollments import. */
  @Transactional
  public void reconcile(int graceHours) {
    jdbc.update("""
        update waitlist_entry w set status = 'ENROLLED'
        where status in ('SUBMITTED', 'UNCONFIRMED') and exists (
          select 1 from enrollment e
          where e.student_id = w.student_id and e.section_id = w.section_id)""");
    jdbc.update("""
        update waitlist_entry set status = 'UNCONFIRMED'
        where status = 'SUBMITTED'
          and submitted_at < now() - make_interval(hours => ?)""", graceHours);
  }

  private void writeBatch(Path file, List<String[]> rows) {
    try (BufferedWriter w = Files.newBufferedWriter(file)) {
      for (String[] r : rows) {
        w.write(r[0] + "," + r[1] + ",ADD");  // placeholder: use the SIS batch format
        w.newLine();
      }
    } catch (IOException e) {
      throw new UncheckedIOException(e);
    }
  }
}
```

Some notes:

- **Nightly order:** sections import, enrollments import, `reconcile`, `promote`. If `reconcile` is skipped, confirmed students get counted twice (in `sis_enrolled` and as `SUBMITTED`), so the job under-fills. That's the safe direction to fail in.
- **The grace window** is where the job-order question comes back. If the export is taken after the batch is processed, about 30 hours is enough; if before, it needs two nights. A late confirmation still flips `UNCONFIRMED` to `ENROLLED`, so erring long is cheap.
- **`UNCONFIRMED`** means the SIS didn't enroll them. Without a results file you can't tell whether it was a hold, a time conflict or a seat taken directly in the SIS, so I'd notify the student rather than requeue them automatically. A student with a hold would otherwise fail again every night.
- **The file is written to a temp path inside the transaction** and moved into the outbox only after commit. If anything fails before that, nothing is marked and no file appears.
- **Not handled yet:** a student waitlisted for two sections of the same course whose seats open on the same night gets submitted for both. Should the job skip a student who already has a submitted or enrolled section of that course, or do you want waitlists per course with section preferences?
