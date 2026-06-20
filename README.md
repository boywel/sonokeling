# Sonokeling 🔍

Find and report duplicate files in a directory tree using SHA-256 hashing.

## Usage

```bash
python sonokeling.py /path/to/scan
python sonokeling.py /path/to/scan --delete   # interactive delete
python sonokeling.py /path/to/scan --json      # JSON output
```

## Example Output
```
🔍 Scanning /home/user/photos...
   1,247 files, 3.2 GB

📋 Found 12 duplicate groups (2.4 MB wasted):
   Group 1 (3 copies, 1.2 MB each):
     • /photos/IMG_001.jpg
     • /photos/backup/IMG_001.jpg
     • /photos/old/IMG_001.jpg
```
