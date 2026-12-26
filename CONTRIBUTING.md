# Changing something

## A typo

Tell us in an issue. The deck is generated, so a fix in `index.html` alone gets wiped by the next build.

## A slide

1. Edit the line in `zagre/make.py`.
2. Run it:

```bash
python3 zagre/make.py
```

3. Build with the Zagre tool, `wd`, which lives outside this repo:

```bash
wd build zagre/deck.json --embed
```

4. Copy `build/deck.html` over `index.html`, and `build/assets/*` into `assets/`.
5. Make the PDF again.
6. Look at every slide. Then push. It's live in a minute.

## What gets a yes

- Fewer words.
- A picture that finishes the sentence better.
- A receipt for a claim that has none.

## What gets a no

- A second thought on one slide.
- A quote nobody said.
- Making it neat. It's rough on purpose.

## If a bad version goes live

`git revert <commit>` and push. The old version comes back the same way the bad one arrived.

## You see this, do that

| You see | Do |
|---|---|
| The letters don't wobble | Someone pressed **B**. Press it again |
| A slide changed and the PDF didn't | Step 5 |
| `wd: command not found` | You need Zagre. Ask Sai |
