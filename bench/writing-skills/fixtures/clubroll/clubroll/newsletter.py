"""The newsletter mail merge: one line per subscribed member, email and greeting."""


def greeting(member):
    return f"Dear {member['name']},"


def lines(members):
    return [f"{m['email']}\t{greeting(m)}" for m in members if m.get("newsletter")]
