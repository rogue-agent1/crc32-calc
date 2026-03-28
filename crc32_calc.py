#!/usr/bin/env python3
"""CRC32 checksum calculator."""
import sys, zlib

def crc32_file(path):
    crc = 0
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(65536), b''):
            crc = zlib.crc32(chunk, crc)
    return crc & 0xFFFFFFFF

def crc32_text(text):
    return zlib.crc32(text.encode()) & 0xFFFFFFFF

if __name__ == '__main__':
    if len(sys.argv) < 2: print("Usage: crc32_calc.py <file|text> [--text]"); sys.exit(1)
    if '--text' in sys.argv:
        text = ' '.join(a for a in sys.argv[1:] if a != '--text')
        print(f"{crc32_text(text):08x}  (text)")
    elif '--verify' in sys.argv:
        expected = sys.argv[2].lower()
        actual = f"{crc32_file(sys.argv[1]):08x}"
        print(f"{'✓ MATCH' if actual == expected else '✗ MISMATCH'}: {actual} {'==' if actual==expected else '!='} {expected}")
    else:
        for path in sys.argv[1:]:
            print(f"{crc32_file(path):08x}  {path}")
