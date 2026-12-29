"""style.third-party-boundaries, toward decoupled: one wrapper per outside dependency, exposing only what the application uses.
FakeSDK stands in for a vendor client; when the vendor's API or the vendor changes, only Summarizer changes."""

class FakeSDK:   # the vendor's shape: verbose, versioned, changes between releases
    def create(self, model, max_tokens, messages):
        return {"content": [{"type": "text", "text": "summary of: " + messages[0]["content"][:20]}]}

# before: every caller knows the vendor's request and response format
def summarize_ticket_before(sdk, text):
    r = sdk.create(model="model-x", max_tokens=200, messages=[{"role": "user", "content": text}])
    return r["content"][0]["text"]

# after: callers know one method; the vendor's format lives in one class
class Summarizer:
    def __init__(self, sdk, model="model-x"): self._sdk, self._model = sdk, model
    def summarize(self, text):
        r = self._sdk.create(model=self._model, max_tokens=200, messages=[{"role": "user", "content": text}])
        return r["content"][0]["text"]

def summarize_ticket_after(summarizer, text):
    return summarizer.summarize(text)

if __name__ == "__main__":
    sdk, text = FakeSDK(), "Printer on floor 3 jams on duplex jobs"
    assert summarize_ticket_before(sdk, text) == summarize_ticket_after(Summarizer(sdk), text)
    print("ok: same result; the vendor's format is now known in one place")
