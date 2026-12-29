"""style.duplication-or-abstraction, backing out of a wrong abstraction: when a shared function's parameters mostly choose which
branch runs, inline it into each caller and keep only the branch each one uses."""

# before: one "reusable" function, steered by flags from its two callers
def format_name_before(user, for_email=False, for_badge=False):
    if for_email:
        return f"{user['first']} {user['last']} <{user['email']}>"
    if for_badge:
        return f"{user['first'].upper()} {user['last'][0]}."
    return f"{user['first']} {user['last']}"

def email_header_before(u): return format_name_before(u, for_email=True)
def badge_text_before(u): return format_name_before(u, for_badge=True)

# after: each caller owns its few lines; nothing is shared that does not change together
def email_header(u): return f"{u['first']} {u['last']} <{u['email']}>"
def badge_text(u): return f"{u['first'].upper()} {u['last'][0]}."

if __name__ == "__main__":
    u = {"first": "Ada", "last": "Lovelace", "email": "ada@example.org"}
    assert email_header_before(u) == email_header(u) and badge_text_before(u) == badge_text(u)
    print("ok: same output; the flag-steered helper is gone")
