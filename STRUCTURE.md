# Structure

| Folder | What it holds |
| --- | --- |
| `konstitusiya/` | Türkmenistanyň Konstitusiýasy (the Constitution) |
| `kodeksler/<slug>/` | A code, e.g. `kodeksler/zahmet-kodeksi/` (Labour Code), `kodeksler/jenayat-kodeksi/` (Criminal Code) |
| `kanunlar/<ýyl>/<nnn-roman>-<slug>/` | A law, by the year it was signed and its number, e.g. `kanunlar/2025/178-vii-wirtual-aktiwler/` (Kanun № 178-VII) |

Each act folder holds one file per article (`art-012.md` is the 12th article; `art-006-1.md` is article 6 superscript
1, which the publisher prints flat as "61-nji madda"), `giris.md` with the text before the first article (the
enacting law of a code, a preamble, the title block), `bolumler.md` with the part and chapter headings, each linked to
the article it opens, and a `README.md` with the signature day and number and the amendment notes the page carries.
Folder and file names are in Turkmen, transliterated to ASCII (ç c, ä a, ň n, ö o, ş s, ü u, ý y, ž z). No folder holds
more than 1,000 entries.

## Dates

Each version is one commit, dated 12:00 Asia/Ashgabat on the day it took effect, which its `In-force:` trailer
repeats. `Date-basis:` says where that day comes from:

- `commencement`: the text carries no amendment note and its own clause names the day, or makes it take effect on
  signature or adoption (the day in its closing block). Such commits are credited to the law.
- `signature-publication`: the text carries no amendment note and takes effect on official publication, which the
  page does not date; the commit is dated on the signature day, the earliest day it can have taken effect.
- `latest-amendment-signed`: the consolidated text carries amendment notes; the commit is dated on the signature day of
  the latest amending law they name (`Amended-to:`). That law took effect then or on its official publication shortly
  after. Such commits are credited to the publisher.

A text with neither a commencement clause nor an amendment note (most treaty ratifications and budgets) is held, not
dated: the Law on Normative Legal Acts (No. 589-V, article 42) then counts ten days from official publication, a day
the page does not print. No date in this repository is the day we downloaded anything.
