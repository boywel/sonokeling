#!/usr/bin/env python3
"""Sonokeling - File deduplication tool."""
import os, sys, hashlib, json
from collections import defaultdict

def file_hash(path, chunk=8192):
    h = hashlib.sha256()
    try:
        with open(path, "rb") as f:
            while chunk := f.read(8192): h.update(chunk)
        return h.hexdigest()
    except (PermissionError, OSError): return None

def scan(directory):
    size_groups = defaultdict(list)
    for root, _, files in os.walk(directory):
        for name in files:
            path = os.path.join(root, name)
            try:
                sz = os.path.getsize(path)
                if sz > 0: size_groups[sz].append(path)
            except OSError: pass

    hash_groups = defaultdict(list)
    for sz, paths in size_groups.items():
        if len(paths) < 2: continue
        for p in paths:
            h = file_hash(p)
            if h: hash_groups[h].append(p)

    return {h: ps for h, ps in hash_groups.items() if len(ps) > 1}

def human_size(b):
    for u in ["B","KB","MB","GB"]:
        if b < 1024: return f"{b:.1f} {u}"
        b /= 1024
    return f"{b:.1f} TB"

def main():
    if len(sys.argv) < 2:
        print("Usage: python sonokeling.py <directory> [--delete] [--json]")
        sys.exit(1)
    directory = sys.argv[1]
    print(f"🔍 Scanning {directory}...")
    dupes = scan(directory)
    if not dupes:
        print("   No duplicates found! 🎉"); return
    total_wasted = 0
    for i, (h, paths) in enumerate(dupes.items(), 1):
        sz = os.path.getsize(paths[0])
        wasted = sz * (len(paths) - 1)
        total_wasted += wasted
        if "--json" not in sys.argv:
            print(f"\n   Group {i} ({len(paths)} copies, {human_size(sz)} each):")
            for p in paths: print(f"     • {p}")
    print(f"\n📋 {len(dupes)} duplicate groups, {human_size(total_wasted)} wasted")

if __name__ == "__main__":
    main()
