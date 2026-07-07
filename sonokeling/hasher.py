"""File hashing utilities."""

import hashlib


def file_hash(path, chunk_size=8192):
    """Compute SHA-256 hash of a file, or None on error."""
    h = hashlib.sha256()
    try:
        with open(path, "rb") as f:
            while data := f.read(chunk_size):
                h.update(data)
        return h.hexdigest()
    except (PermissionError, OSError):
        return None
