def normalize(plate: str) -> str:
    """Drops the spaces and dashes people type, so one car always has one plate."""
    return plate.replace(" ", "").replace("-", "").upper()
