#!/usr/bin/env python3
"""crc32_calc - CRC32 checksum calculator."""
import sys
TABLE=[0]*256
for i in range(256):
    c=i
    for _ in range(8):c=(c>>1)^0xEDB88320 if c&1 else c>>1
    TABLE[i]=c
def crc32(data):
    if isinstance(data,str):data=data.encode()
    crc=0xFFFFFFFF
    for b in data:crc=TABLE[(crc^b)&0xFF]^(crc>>8)
    return crc^0xFFFFFFFF
def crc32_file(path):
    crc=0xFFFFFFFF
    with open(path,"rb") as f:
        while True:
            chunk=f.read(8192)
            if not chunk:break
            for b in chunk:crc=TABLE[(crc^b)&0xFF]^(crc>>8)
    return crc^0xFFFFFFFF
if __name__=="__main__":
    if len(sys.argv)<2:print("Usage: crc32_calc.py <string|file> [--file]");sys.exit(1)
    if "--file" in sys.argv:
        for f in sys.argv[1:]:
            if f!="--file":print(f"{crc32_file(f):08x}  {f}")
    else:
        s=" ".join(sys.argv[1:]);print(f"{crc32(s):08x}")
