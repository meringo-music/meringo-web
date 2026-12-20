#!/usr/bin/env python3
"""Check the Meringo giveaway draw yourself.

    python draw.py LIST.txt 6814286

LIST.txt is the entry list exactly as it was published before the draw: one
line per eligible entry, "number time", in entry order, for example

    0001 2027-01-05T09:02:11-05:00
    0002 2027-01-05T09:05:40-05:00

The list holds no names and no email addresses. Copy it into a plain text file
with one entry per line and nothing else.

What this script does:

  1. Hashes the list with SHA-256. The hash must equal the one published with
     the list, which was posted before the random number existed.
  2. Fetches the given round from drand, a public randomness service run by
     independent organisations (https://drand.love). Round 6814286 of the
     default chain is due on 2027-01-13 at 17:00:00 UTC.
  3. Picks the winner: the round's randomness, read as a hexadecimal number,
     modulo the number of entries, plus 1.
  4. Picks the alternates the same way from sha256(randomness + ":1"),
     sha256(randomness + ":2") and so on, skipping numbers already picked.

The bytes that are hashed: every line exactly as published, joined by a single
line feed (0x0A), with one more line feed after the last line, as UTF-8 with no
byte order mark. This script drops a byte order mark, blank lines and Windows line endings first,
so a copy saved on any system gives the same hash. If you hash the published
file directly (sha256sum, certutil), you get the same value as long as your
copy still has Unix line endings.

It needs Python 3 and nothing else, reads one file and writes nothing.

It checks that the randomness is the SHA-256 of the round's signature, as drand
defines it. It does not check the signature itself; to do that, use drand's own
client (https://github.com/drand/drand-client) with the chain hash below.

Public domain (CC0). No warranty.
"""
import hashlib
import json
import sys
import urllib.request

CHAIN = "8990e7a9aaed2ffed73dbd7092123d6f289930540d7651336225dc172e51b2ce"
URLS = (
    "https://api.drand.sh/public/{round}",
    "https://api.drand.sh/" + CHAIN + "/public/{round}",
)


def list_hash(lines):
    return hashlib.sha256(("\n".join(lines) + "\n").encode("utf-8")).hexdigest()


def fetch_round(r):
    last = None
    for url in URLS:
        try:
            with urllib.request.urlopen(url.format(round=r), timeout=30) as resp:
                data = json.load(resp)
        except Exception as e:  # any network failure: try the next address
            last = e
            continue
        if data.get("round") != r or not data.get("randomness"):
            sys.exit("drand answered something other than round %d: %r" % (r, data))
        sig = data.get("signature", "")
        if sig and hashlib.sha256(bytes.fromhex(sig)).hexdigest() != data["randomness"]:
            sys.exit("the randomness is not the SHA-256 of the signature: do not trust this answer")
        return data["randomness"]
    sys.exit("could not fetch drand round %d (%s). It may not exist yet." % (r, last))


def pick(randomness, n, alternates=2):
    picks = [int(randomness, 16) % n + 1]
    k = 1
    while len(picks) < min(n, 1 + alternates):
        cand = int(hashlib.sha256(("%s:%d" % (randomness, k)).encode()).hexdigest(), 16) % n + 1
        if cand not in picks:
            picks.append(cand)
        k += 1
    return picks


def main(argv):
    if len(argv) != 3 or not argv[2].isdigit():
        sys.exit(__doc__)
    with open(argv[1], encoding="utf-8-sig") as f:
        lines = [ln.strip() for ln in f if ln.strip()]
    if not lines:
        sys.exit("the list is empty")
    n = len(lines)
    print("entries:    %d" % n)
    print("list hash:  %s" % list_hash(lines))
    randomness = fetch_round(int(argv[2]))
    picks = pick(randomness, n)
    print("round:      %s" % argv[2])
    print("randomness: %s" % randomness)
    print("winner:     entry number %d" % picks[0])
    if len(picks) > 1:
        print("alternates: %s" % ", ".join(str(p) for p in picks[1:]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
