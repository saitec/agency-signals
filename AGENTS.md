# For agents

An 83-slide web deck. `index.html` is the finished deck and it's **generated**.

## Where things are

- `zagre/make.py`: the words and layouts. Edit here.
- `zagre/deck.json`: written by `make.py`. Don't edit it.
- `index.html`, `assets/`: built from `deck.json` by `wd`, the Zagre builder, which isn't in this repo.
- `slides/`, `deck.css`, `build.py`: the first cut. They make `v1.html`.

```bash
python3 zagre/make.py                  # writes deck.json
wd build zagre/deck.json --embed       # then copy build/deck.html to index.html, build/assets/* to assets/
python3 build.py                       # rebuilds v1.html
```

No `wd`? Then you can't rebuild the deck. Say so. Don't patch `index.html` and leave `deck.json` behind.

## Rules

1. One thought per slide, about four words. The picture does the other half.
2. Never make up a tweet, a headline or a quote.
3. No layout three times in a row.
4. The PDF is the same deck. If slides change, it needs making again.

## Done means

You looked at every slide, not a sample. Arrows, click and **B** all work. The slide count matches the README and the PDF. GitHub Pages serves `main` from the root, so a push is live in a minute, with no check first.
