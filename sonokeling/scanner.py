"""Directory scanning and duplicate detection."""

import os
from collections import defaultdict

from sonokeling.hasher import file_hash
from sonokeling.utils import safe_getsize


def _group_by_size(directory):
    """Group files by size, skipping empty files and unreadable paths."""
    size_groups = defaultdict(list)
    for root, _, files in os.walk(directory):
        for name in files:
            path = os.path.join(root, name)
            sz = safe_getsize(path)
            if sz and sz > 0:
                size_groups[sz].append(path)
    return size_groups


def _group_by_hash(size_groups):
    """From size-grouped files, find actual duplicates via hashing."""
    hash_groups = defaultdict(list)
    for paths in size_groups.values():
        if len(paths) < 2:
            continue
        for path in paths:
            h = file_hash(path)
            if h:
                hash_groups[h].append(path)
    return {h: ps for h, ps in hash_groups.items() if len(ps) > 1}


def scan(directory):
    """Scan directory for duplicate files. Returns {hash: [paths...]}."""
    size_groups = _group_by_size(directory)
    return _group_by_hash(size_groups)
