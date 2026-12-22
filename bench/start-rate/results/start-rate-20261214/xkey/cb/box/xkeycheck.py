# xkeycheck.py KEYED UNKEYED_GROWN: decode the keyed sidecar (FCVMWSET v3: header 80 bytes, bitmap words, then one u16
# first-touch stamp per set granule; a stamp is tenths of a second after the clone's handshake, plus one, 0 unknown)
# and print its page count, recordings, tier table, and the pages stamped 2.8 to 3.0 s (stamps 29..31, a margin of one
# tenth each side: 28..32) and about 91.8 s (918..920, margin 915..922). Exit 0 on a decode, 3 if the file is not a v3 sidecar.
import struct, sys
B = [5, 10, 20, 40, 80, 160, 320, 640, 1280, 2560]; T = len(B) + 1
LAB = ["<=0.5s", "0.5-1s", "1-2s", "2-4s", "4-8s", "8-16s", "16-32s", "32-64s", "64-128s", "128-256s", ">256s/unknown"]
def tier(s):
    if s == 0: return T - 1
    for i, b in enumerate(B):
        if s <= b: return i
    return T - 1
def dec(p):
    b = open(p, 'rb').read()
    if len(b) < 80 or b[:8] != b'FCVMWSET': print("NOT-A-SIDECAR", p); sys.exit(3)
    ver, gran, mem, granules = struct.unpack_from('<4Q', b, 8); rec = struct.unpack_from('<Q', b, 72)[0]
    words = (granules + 63) // 64; W = struct.unpack_from('<%dQ' % words, b, 80)
    t = 80 + words * 8; first = {}
    for i, w in enumerate(W):
        while w:
            lo = w & -w; g = i * 64 + lo.bit_length() - 1; w ^= lo
            first[g] = struct.unpack_from('<H', b, t)[0]; t += 2
    if t != len(b): print("BAD-LENGTH", p, t, len(b)); sys.exit(3)
    return dict(ver=ver, rec=rec, key=b[40:72].hex()[:12], first=first)
k = dec(sys.argv[1]); f = k['first']
print("keyed", sys.argv[1], "version", k['ver'], "recordings", k['rec'], "key", k['key'], "pages", len(f))
c = [0] * T
for s in f.values(): c[tier(s)] += 1
for i in range(T): print("%-14s %7d" % (LAB[i], c[i]))
n28 = sum(1 for s in f.values() if 28 <= s <= 32); n918 = sum(1 for s in f.values() if 915 <= s <= 922)
print("PAGES-2.8-3.0s", n28); print("PAGES-91.8s", n918)
if len(sys.argv) > 2:
    g = dec(sys.argv[2]); gf = g['first']
    print("unkeyed grown pages", len(gf), "recordings", g['rec'], "key", g['key'], "| keyed pages not in grown", len(set(f) - set(gf)), "| in both", len(set(f) & set(gf)))
