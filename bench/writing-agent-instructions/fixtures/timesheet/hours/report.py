"""Total the logged time per client, as the invoice bills it."""


def totals(entries):
    """Minutes per client, clients in alphabetical order."""
    result = {}
    for entry in entries:
        result[entry.client] = result.get(entry.client, 0) + entry.minutes
    return dict(sorted(result.items()))


def format_minutes(minutes):
    return f"{minutes // 60}:{minutes % 60:02d}"


def render(entries):
    return "".join(f"{client}\t{format_minutes(m)}\n" for client, m in totals(entries).items())
