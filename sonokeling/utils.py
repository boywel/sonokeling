"""Shared utilities for safe file operations and formatting."""

import os


def safe_getsize(path):
    """Return file size in bytes, or None on error."""
    try:
        return os.path.getsize(path)
    except (PermissionError, OSError):
        return None


def human_size(b):
    """Format byte count as a human-readable string."""
    for unit in ["B", "KB", "MB", "GB"]:
        if b < 1024:
            return f"{b:.1f} {unit}"
        b /= 1024
    return f"{b:.1f} TB"
