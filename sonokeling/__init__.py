"""Sonokeling - File deduplication tool."""

from sonokeling.scanner import scan
from sonokeling.hasher import file_hash
from sonokeling.utils import human_size, safe_getsize
from sonokeling.formatter import format_text, format_json

__all__ = [
    "scan",
    "file_hash",
    "human_size",
    "safe_getsize",
    "format_text",
    "format_json",
]
