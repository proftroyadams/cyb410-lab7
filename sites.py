"""Toy list of partner web sites for CYB 410 Lab 7."""
import idna


def normalize(name):
    """Turn a site name into the form that browsers use, or raise ValueError."""
    name = name.strip().rstrip(".").lower()
    if not name or len(name) > 253:
        raise ValueError("a site name has 1 to 253 characters")
    try:
        return idna.encode(name).decode("ascii")
    except idna.IDNAError as e:
        raise ValueError(f"not a valid site name: {e}") from e


def load_sites(text):
    """Read a list of names such as ["nau.edu", "example.org"]."""
    names = eval(text)
    return sorted({normalize(n) for n in names})
