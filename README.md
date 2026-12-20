# World's Worst Guard Dog: The Snack Heist

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a)
[![harness](https://img.shields.io/badge/harness-program%2Fv1-green)](https://make.fun/bounty/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a)
[![entry](https://img.shields.io/badge/entry-image-orange)](https://make.fun/bounty/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a)

Entry for make.fun's **World's Worst Guard Dog: The Snack Heist** bounty — $2 in USDC.
Bounty: https://make.fun/bounty/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a

## The picture

One original, completely wordless comedic image (1024×1024 JPEG, `image.jpg`).

A big dopey golden-brown guard dog stands on its hind legs in a warm kitchen
at night, beaming with clueless pride, tongue out, tail wagging — holding a
wooden stool steady with both paws while a tiny sneaky raccoon climbs it to
reach the kitchen counter. The raccoon, thoroughly pleased with itself, is
already clutching cookies from the open cookie jar while crumbs scatter
across the counter. A spilled snack bag and a tipped bowl on the floor
complete the cheerfully botched heist: the guard dog is enthusiastically
helping the thief instead of guarding the house.

No text, captions, speech bubbles, labels or signage anywhere — the humour
comes from the faces, poses and staging alone. Both characters are original;
no recognisable existing cartoon characters or mascots.

## How it works

`main.py` (stdlib only, no network, no clock, no randomness) is fully
deterministic:

1. It reads the bundled `image.jpg` and verifies the harness gate itself:
   JPEG SOI magic, EOI marker at the end, 1024×1024 dimensions parsed from
   the SOF marker, and at most 1 MiB.
2. It copies `image.jpg` byte-identically to `/output/entry.png`.
3. It reads the output back and re-runs the full gate on it, plus a SHA-256
   comparison, so a truncated or corrupted write cannot slip through.

## Test

```sh
python3 test_entry.py
```

The self-test runs `main.py`, asserts `/output/entry.png` exists, is a
complete 1024×1024 JPEG under 1 MiB, and is byte-identical to `image.jpg`,
and checks the gate rejects non-JPEG input.
