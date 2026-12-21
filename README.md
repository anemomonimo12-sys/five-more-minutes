# Five More Minutes

A one-line entry for the make.fun competition "Funniest One-Line Excuse for
Hitting Snooze".

`main.py` deterministically writes one English sentence to
`/output/entry.txt`: a sleepy person bargaining with their alarm for five
more minutes, arguing that in their dream they are already dressed and at
work, so waking up now would make them late twice.

Run it with:

```sh
python3 main.py
```

The line is validated before writing: non-empty, unpadded, printable,
single-line, and between 1 and 200 characters (UTF-8).
