"""style.layers, toward simpler: remove a layer that does not pay (a delegate used in one place that only forwards)."""

# before: service and repository layers that each just pass the call on
class UserRepository:
    def __init__(self, store): self.store = store
    def get(self, user_id): return self.store.get(user_id)

class UserService:
    def __init__(self, repo): self.repo = repo
    def get_user(self, user_id): return self.repo.get(user_id)

def handler_before(service, user_id):
    return service.get_user(user_id) or {"error": "not found"}

# after: the handler talks to the store; add a layer back when it starts doing work of its own
def handler_after(store, user_id):
    return store.get(user_id) or {"error": "not found"}

if __name__ == "__main__":
    store = {7: {"name": "Ada"}}
    service = UserService(UserRepository(store))
    for uid in (7, 8):
        assert handler_before(service, uid) == handler_after(store, uid)
    print("ok: same results; two forwarding classes removed")
