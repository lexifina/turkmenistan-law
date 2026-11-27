# Turkmenistan: law history in git

[Türkmen dili](README.md) · **English**

<picture>
<source media="(prefers-color-scheme: dark)" srcset="data/effort-dark.svg">
<img alt="Turkmen law in this repository: what it holds, changes by the year they took effect, completeness against the official sources, and the correctness of what is held" src="data/effort-light.svg" width="880">
</picture>

The law of Turkmenistan as a git history: one file per article, one commit per version dated on the day it took effect, and the law as the commit's author when its own text gives that day (the publisher otherwise). `git blame` names the act behind every line; `git log` lists every change to an article; picking a date gives the text in force that day.

Part of [lexifina/global-law](https://github.com/lexifina/global-law), one git history for every country's law: this is Turkmenistan's national law, which global-law reads at `turkmenistan/national/acts/`.

**What is in it now:** the Constitution, 22 codes (among them the Civil, Criminal, Civil Procedure, Criminal Procedure, Labour, Family and Administrative Offences Codes) and 284 laws from the Mejlis, each in its current text. [`REPRODUCE.md`](REPRODUCE.md) counts them and the texts held back.

The Constitution is `konstitusiya/`, each code `kodeksler/<name>/` (`kodeksler/zahmet-kodeksi/` is the Labour Code) and each law `kanunlar/<year signed>/<number>-<name>/` (`kanunlar/2025/180-vii-wirtual-aktiwler/` is the Law on Virtual Assets): one file per article (`art-050.md`; article 6¹ is `art-006-1.md`), the text before the first article (an enacting law, a preamble) in `giris.md` (`preambula.md` in the Constitution), the headings of parts and chapters in `bolumler.md`, and a `README.md` listing them. [`STRUCTURE.md`](STRUCTURE.md) describes the layout.

The text is in Turkmen, the state language (article 21 of the Constitution), as the Mejlis publishes it. Russian and English texts are not part of this record.

## Questions as git commands

| Question | Command |
| --- | --- |
| Every change to Article 50 of the Constitution (the right to rest) | `git log -p --word-diff -- konstitusiya/art-050.md` |
| Which act wrote each line of Article 50? | `git blame konstitusiya/art-050.md` |
| Every version of the Constitution, with the day each took effect | `git log --format="%h %(trailers:key=In-force,valueonly,separator=) %an" -- konstitusiya ":(exclude)konstitusiya/README.md"` |
| Article 50 as in force on 1 January 2024 | `python tools/on.py 2024-01-01 konstitusiya art-050` |

**Outside git**, we also host this record publicly, for free:

- **[Ask Claude about the law of Turkmenistan](https://global-law.lexifina.com/v1/try_claude?country=turkmenistan)**: opens Claude with a first question ready.
- **[Ask ChatGPT](https://global-law.lexifina.com/v1/try_chatgpt?country=turkmenistan)**: the same question in ChatGPT.
- **[Search Turkmenistan's law on our site](https://lexifina.com/law?country=turkmenistan&q=miras)**: a search for "miras" (inheritance), with each provision's text and its versions, no account needed.
- **[Developer REST API](https://global-law.lexifina.com/v1/search_law?query=miras&jurisdiction=turkmenistan)**: the same search as JSON, with no key. See the [documentation here](https://lexifina.com/api/global-law).

Both assistants read the record through the free Global law connector (MCP, `https://global-law.lexifina.com/mcp`); the first time, the chat gives you the link that adds it. Ask in Turkmen or in English.

**Host it yourself easily.** All it takes is git and Python, and the tools run on your machine:

```sh
git clone --depth 1 https://github.com/lexifina/global-law && cd global-law
python3 tools/countries.py add turkmenistan/national/acts
python3 tools/law.py show 2024-01-01 turkmenistan/national/acts/konstitusiya/art-050.md
```

Opened in Claude Code, Cursor, VS Code or Codex, the clone also starts a local MCP server with the same tools ([MCP.md](https://github.com/lexifina/global-law/blob/main/MCP.md)).

## Dates

Each commit is dated at noon, Asia/Ashgabat, on the day the version took effect, and carries it in its `In-force:` trailer; `Date-basis:` says where the day comes from:

- `commencement`: the day the text's own clause names, or its signature day when it takes effect on signature (the Constitution: 21 January 2023, Constitutional Law No. 531-VI; the Civil Code: 1 January 2026, Kanun № 162-VII). Such commits are credited to the law;
- `latest-amendment-signed`: a consolidated text with amendment notes (most codes), dated on the signature day of the latest amending law its notes name (`Amended-to:`). That law took effect then or on its official publication shortly after, which the Mejlis page does not print, so these commits are credited to the publisher;
- `signature-publication`: an unamended law that takes effect on official publication, dated on its signature day, the earliest it can have taken effect; credited to the publisher.

Texts with no commencement clause and no amendment note (most treaty ratifications and budgets) are held. Acts were added on top of earlier builds, so commit order is not date order: ask for a date with `tools/on.py`, which reads `In-force:`, not with `git log --before`.

## How it is checked

- Each text is parsed by code from the Mejlis page as fetched; the same cache gives the same commits.
- `tools/check_repo.py` reads every version back from git on the day it took effect and on the day before, and compares it with the corpus it was built from. [`REPRODUCE.md`](REPRODUCE.md) gives the corpus's sha256, and does not yet record a run of the check or a second build for it.
- The same check requires every commit's trailers to parse, no merge commits, no commit dates going backwards and nothing dated in the future. History is append-only: no published commit is rewritten.
- [vulnerabilities/](vulnerabilities/README.en.md): possible drafting mistakes in this law, found by global-law's detectors and checked by hand. Not run yet.

## What it does not show

- **Texts with no printed day.** 86 of the 393 texts the Mejlis lists are held: most are treaty ratifications and budgets with no commencement clause (see [`REPRODUCE.md`](REPRODUCE.md)).
- **Earlier versions.** The Mejlis publishes only current texts, so each act has one; the Constitution as adopted in 2016 and its texts after the 2017 and 2020 amendments are not here, nor the codes before their latest amendments.
- **Article 1087 of the Civil Code** as a file of its own: its heading is misspelt in the source ("mada"), so its text is at the end of `art-1086.md`.
- **Decrees, resolutions, case law, local acts and treaties**: none yet.

## Sources

| Source | Kind | Past versions | Notes |
| --- | --- | --- | --- |
| [Türkmenistanyň Mejlisi](https://mejlis.gov.tm/laws?lang=tm) (mejlis.gov.tm) | Parliament's texts of laws and codes | no, current text only | The text of every act here |

## Licence

See [`LICENSE`](LICENSE). Laws and other official documents are not objects of copyright in Turkmenistan (Law on Copyright and Related Rights, No. 257-IV of 10 January 2012, article 7); Lexifina's arrangement, commit messages, tables and tools are dedicated to the public domain under CC0 1.0.

No AI model wrote, translated or corrected legal text, and none runs when the history is built; the scripts were written by Claude Code running Claude Opus 5.5, and GPT-6 wrote extraction and verification code (see [`REPRODUCE.md`](REPRODUCE.md)).

## Visualisations

- [visualisations/](visualisations/README.en.md): charts drawn from this repository. Not drawn yet.

## More

From [lexifina/global-law](https://github.com/lexifina/global-law):

- [FEATURES.md](https://github.com/lexifina/global-law/blob/main/FEATURES.md): every feature, and what every corpus must support (`git blame`, `law.py`, the MCP tools)
- [FAQ.md](https://github.com/lexifina/global-law/blob/main/FAQ.md): questions and answers · [CONTRIBUTING.md](https://github.com/lexifina/global-law/blob/main/CONTRIBUTING.md): proposing changes · [MCP.md](https://github.com/lexifina/global-law/blob/main/MCP.md): the MCP server · [REPRODUCE.md](https://github.com/lexifina/global-law/blob/main/REPRODUCE.md): how it was built · [CHANGELOG.md](https://github.com/lexifina/global-law/blob/main/CHANGELOG.md)
- [FRESHNESS.md](https://github.com/lexifina/global-law/blob/main/FRESHNESS.md): how current each corpus is · [Monitoring](https://github.com/lexifina/global-law/tree/main/monitoring): whether updates are running · [WATCHING.md](https://github.com/lexifina/global-law/blob/main/WATCHING.md): how each official source is watched for changes
- [performance/](https://github.com/lexifina/global-law/tree/main/performance): how fast the tools are, measured
- [visualisations/](https://github.com/lexifina/global-law/tree/main/visualisations): charts and bridges across the world's law
- [Vulnerabilities](https://github.com/lexifina/global-law/tree/main/vulnerabilities): mistakes in legislation as published
