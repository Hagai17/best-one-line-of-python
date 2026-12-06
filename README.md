[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/Hagai17/best-one-line-of-python/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875) [![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/Hagai17/best-one-line-of-python/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875) [![make.fun](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

# Best One Line of Python

One line of Python that peeks inside any JSON Web Token — no library, no website, just the standard library:

```python
print(__import__('json').loads(__import__('base64').urlsafe_b64decode(input().split('.')[1]+'==')))
```

Paste a JWT on stdin and it prints the claims dict. A JWT is three base64url
parts joined by dots; the middle part is the payload, and base64url drops its
`=` padding — so the line splits on `.`, takes part `[1]`, re-adds the padding,
decodes it, and parses the JSON. That is the whole trick, and it is the fastest
way to debug an auth token: what scopes does this token carry, who is it for,
when does it expire — answered in one line.

```text
$ echo 'eyJhbGciOiJub25lIn0.eyJzdWIiOiIxMjMiLCJuYW1lIjoiQWRhIiwiYWRtaW4iOnRydWV9.sig' | python3 entry.py
{'sub': '123', 'name': 'Ada', 'admin': True}
```

## Why this line

- **Surprising:** a token that looks like opaque gibberish turns out to be
  plain JSON with its padding snipped off — and two characters of padding
  bring it back.
- **Useful:** every developer debugging auth has pasted a token into a
  website to read it. This does it locally, offline, in one line.
- **Runs as written:** verified against real JWTs of every payload length;
  99 characters, standard library only.

## Files

- `main.py` — the entry program: writes the one-liner to `/output/entry.txt`.
  Deterministic (no clock, no randomness, no network); two runs produce
  byte-identical output.

## License

MIT — see [LICENSE](LICENSE).
