"""Output formatting for duplicate scan results."""

import json

from sonokeling.utils import human_size, safe_getsize


def format_text(duplicates):
    """Format duplicates as human-readable text lines."""
    if not duplicates:
        return ["   No duplicates found! \U0001f389"]

    lines = []
    total_wasted = 0
    for i, (h, paths) in enumerate(duplicates.items(), 1):
        sz = safe_getsize(paths[0]) or 0
        wasted = sz * (len(paths) - 1)
        total_wasted += wasted
        lines.append(f"\n   Group {i} ({len(paths)} copies, {human_size(sz)} each):")
        for p in paths:
            lines.append(f"     \u2022 {p}")

    lines.append(
        f"\n\U0001f4cb {len(duplicates)} duplicate groups, "
        f"{human_size(total_wasted)} wasted"
    )
    return lines


def format_json(duplicates):
    """Format duplicates as a JSON string."""
    groups = []
    total_wasted = 0
    for h, paths in duplicates.items():
        sz = safe_getsize(paths[0]) or 0
        wasted = sz * (len(paths) - 1)
        total_wasted += wasted
        groups.append({
            "hash": h,
            "size": sz,
            "copies": len(paths),
            "wasted": wasted,
            "paths": paths,
        })
    result = {
        "total_groups": len(groups),
        "total_wasted": total_wasted,
        "groups": groups,
    }
    return json.dumps(result, indent=2)
