"""style.build-for-now, toward simpler: build only what today's requirement needs; add the extension point when a second
variation actually exists."""
import csv, io

# before: a registry and options for formats nobody has asked for
class ExporterRegistry:
    _formats = {}
    @classmethod
    def register(cls, name):
        def deco(fn): cls._formats[name] = fn; return fn
        return deco
    @classmethod
    def export(cls, name, rows, **options):
        return cls._formats[name](rows, **options)

@ExporterRegistry.register("csv")
def _csv(rows, delimiter=",", quoting=csv.QUOTE_MINIMAL, header=None):
    out = io.StringIO(); w = csv.writer(out, delimiter=delimiter, quoting=quoting, lineterminator="\n")
    if header: w.writerow(header)
    w.writerows(rows); return out.getvalue()

# after: the one export that is needed
def export_csv(rows):
    out = io.StringIO(); csv.writer(out, lineterminator="\n").writerows(rows); return out.getvalue()

if __name__ == "__main__":
    rows = [["id", "total"], [1, "9.50"]]
    assert ExporterRegistry.export("csv", rows) == export_csv(rows)
    print("ok: same output from a quarter of the code")
