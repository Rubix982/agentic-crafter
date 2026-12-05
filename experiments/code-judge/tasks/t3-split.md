This class is about 400 lines in our repo and every new report touches it. Here is a cut-down version. How should I split it? We're a team of five, and we add a report about twice a month.

```python
class ReportService:
    def __init__(self, db_url, smtp_host, cache_dir):
        self.db = psycopg.connect(db_url)
        self.smtp = smtplib.SMTP(smtp_host)
        self.cache_dir = cache_dir

    def sales_report(self, start, end, fmt="csv", email_to=None):
        key = f"sales-{start}-{end}-{fmt}"
        data = self._read_cache(key)
        if data is None:
            rows = self.db.execute(
                "SELECT region, SUM(amount) FROM sales WHERE day BETWEEN %s AND %s GROUP BY region",
                (start, end)).fetchall()
            data = self._format(rows, ["region", "total"], fmt)
            self._write_cache(key, data)
        if email_to:
            self._send(email_to, f"Sales {start} to {end}", data)
        return data

    def churn_report(self, month, fmt="csv", email_to=None):
        key = f"churn-{month}-{fmt}"
        data = self._read_cache(key)
        if data is None:
            rows = self.db.execute(
                "SELECT plan, COUNT(*) FROM cancellations WHERE date_trunc('month', day) = %s GROUP BY plan",
                (month,)).fetchall()
            data = self._format(rows, ["plan", "cancelled"], fmt)
            self._write_cache(key, data)
        if email_to:
            self._send(email_to, f"Churn {month}", data)
        return data

    def _format(self, rows, headers, fmt):
        if fmt == "csv":
            return "\n".join([",".join(headers)] + [",".join(map(str, r)) for r in rows])
        elif fmt == "html":
            cells = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
            return f"<table><tr>{''.join(f'<th>{h}</th>' for h in headers)}</tr>{cells}</table>"
        raise ValueError(fmt)

    def _read_cache(self, key):
        path = os.path.join(self.cache_dir, key)
        return open(path).read() if os.path.exists(path) else None

    def _write_cache(self, key, data):
        with open(os.path.join(self.cache_dir, key), "w") as f:
            f.write(data)

    def _send(self, to, subject, body):
        msg = EmailMessage()
        msg["To"], msg["Subject"] = to, subject
        msg.set_content(body)
        self.smtp.send_message(msg)
```
