# Demo titles for the worn-word check

Every title here is invented; several come from the invented channel in `examples/demo-channel/`. `worked.txt` holds titles that worked, `flopped.txt` titles that flopped, one per line.

Run from the repo root:

```
python -I -X utf8 scripts/find_worn_title_words.py examples/worked-and-flopped/worked.txt examples/worked-and-flopped/flopped.txt
```

It prints the words the flopped titles use at least as often as the titles that worked, and exits with 1 because it found some.
