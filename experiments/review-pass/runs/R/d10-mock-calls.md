**Review: contact sync tests**

The happy path is covered, but the pagination test can't catch the bug it was written for, and the riskiest cases have no tests. Most costly first:

1. **The two-page test passes even when pagination is broken.** `side_effect` returns page 2 no matter what was requested. Code that ignores `next` and asks for the first page twice still passes. So does code that commits after every page or never commits. Assert that the second request sent `page="p2"`, and check what ended up stored: both contacts and exactly one commit. Then break the code on purpose (hard-code `page=None`) and make sure the test fails.

2. **Nothing tests failure, which is where a sync job loses data.** There are no tests for a 500, 401 or 429 response, a timeout, or an error on page 2 after page 1 was already upserted. `mock_get.return_value` is a bare Mock, so `raise_for_status()` and `status_code` never fail, and these tests can't show whether errors are checked at all. Add a test where page 2 fails: the exception should reach the caller and nothing should be committed (or it rolls back). Also test an empty `contacts` list, a missing `next` key and a contact with no `email`.

3. **Patching `requests.get` tests how the library is called, not what is sent.** Switching to `requests.Session`, using `from requests import get`, or adding a header breaks both tests even though behaviour is the same. Two fixes:
   - Stub at the HTTP level with `responses` or `requests-mock`, matching on URL, query and `Authorization` header.
   - Or put the CRM behind a small `CrmClient.iter_contacts()` that you own and pass in. Fake it in the sync tests, and test the client on its own against stubbed HTTP.

4. **The database mock checks calls, not results.** `db.mock_calls == [...]` fails if `upsert_contact` is called with keyword arguments. A plain `Mock()` also accepts misspelled methods: test 2 would still pass if the code called `db.comit()`. Use a small fake that keeps the results (match the real method signatures):

```python
class FakeDb:
    def __init__(self):
        self.pending, self.rows, self.commits = {}, {}, 0
    def begin(self):
        self.pending = {}
    def upsert_contact(self, contact_id, email):
        self.pending[contact_id] = email
    def commit(self):
        self.rows.update(self.pending)
        self.commits += 1
    def rollback(self):
        self.pending = {}
```

Then check `db.rows == {1: "a@x.com", 2: "b@x.com"}` and `db.commits == 1`. If you keep a mock, `mock.create_autospec(RealDb, instance=True)` at least rejects misspelled methods.

5. **Minor:** `assert_called_once_with(..., params={"page": None}, timeout=10)` fixes every argument of the request in place. Once point 3 is done, assert only what the CRM needs: the URL, the auth header and the page cursor.

I haven't run any of this; `sync.py` wasn't included.

Sources: Freeman & Pryce, *Growing Object-Oriented Software* pp. 69–70 (mock only types you own); Fowler, "Mocks Aren't Stubs"; *The Pragmatic Programmer* pp. 244–245 (break the code to test the tests; cover states, not lines).