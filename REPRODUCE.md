# How this repository was made (Turkmenistan)

## Source

| Source | Address | Licence |
| --- | --- | --- |
| Türkmenistanyň Mejlisi (the Mejlis of Turkmenistan): codes and laws, in Turkmen | <https://mejlis.gov.tm/codes?lang=tm>, <https://mejlis.gov.tm/laws?lang=tm> | Official legislative texts are not objects of copyright (Law No. 257-IV of 10 January 2012 on copyright and related rights, article 7) |

The Mejlis lists its codes and laws as JSON (`/codes?lang=tm&ajax=true`, `/laws?lang=tm&ajax=true`) and serves each
text as one HTML page (`/single-code/<id>?lang=tm`, `/single-law/<id>?lang=tm`); the Constitution is
`/single-law/107?lang=tm`. Every word of law here is copied from those pages by code; no text is retyped, translated,
corrected or recognised from images.

## Steps

Scripts: `scripts/turkmenistan-law/runner/` in the Lexifina tools.

1. `tm_fetch.py`: both lists, then every page, one request in flight about a second apart; 429/5xx back off, a
   challenge, login or 403 stops the run. Pages are cached as fetched.
2. `tm_parse.py`: the page's text block into one file per article, `giris.md` (text before article 1) and
   `bolumler.md` (headings); the closing block's signature day and number; the commencement clause; the dates of
   the publisher's amendment notes.
3. `tm_build.py`: one commit per text, dated by the rules in [STRUCTURE.md](STRUCTURE.md), appended to `main` with
   `git fast-import` and pushed fast-forward. History is never rewritten.

## What it holds

271 acts on record from this build (22 codes); by `Date-basis`:

| Date-basis | Acts |
| --- | ---: |
| `commencement` | 16 |
| `existing` | 1 |
| `latest-amendment-signed` | 217 |
| `signature-publication` | 37 |

`existing` is a text already on record from an earlier build on the same day, kept as it was.

## Held

61 texts the Mejlis lists are not on record:

| Reason | Texts |
| --- | ---: |
| no day (no commencement clause) | 60 |
| on record at 2016-01-01; page dates 2015-07-01, not later | 1 |

"no day" is a text with neither a commencement clause nor an amendment note (most treaty ratifications and budgets),
which the Law on Normative Legal Acts (No. 589-V, article 42) puts into force ten days after official publication, a day
the page does not print.
