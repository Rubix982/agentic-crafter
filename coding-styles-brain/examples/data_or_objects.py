"""style.data-or-objects, toward object-oriented: move the rule onto the class that owns the data, so callers stop reaching in.
(The opposite move, plain data plus functions, is equally valid; the card's point is to avoid the half-and-half hybrid shown first.)"""

# before: a hybrid; the class holds the data but every caller re-implements the rule
class AccountBefore:
    def __init__(self, balance, overdraft_limit):
        self.balance, self.overdraft_limit = balance, overdraft_limit

def withdraw_before(acct, amount):
    if acct.balance - amount >= -acct.overdraft_limit:   # the rule lives out here, copied wherever withdrawals happen
        acct.balance -= amount
        return True
    return False

# after: the object answers for its own rule
class Account:
    def __init__(self, balance, overdraft_limit):
        self._balance, self._limit = balance, overdraft_limit
    def withdraw(self, amount):
        if self._balance - amount < -self._limit:
            return False
        self._balance -= amount
        return True
    @property
    def balance(self): return self._balance

if __name__ == "__main__":
    for start, limit, amt in [(100, 50, 120), (100, 50, 151), (0, 0, 1)]:
        a, b = AccountBefore(start, limit), Account(start, limit)
        assert withdraw_before(a, amt) == b.withdraw(amt) and a.balance == b.balance
    print("ok: same results; the overdraft rule now lives in one place")
