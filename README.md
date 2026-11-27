# Türkmenistan: kanunçylygyň git-däki taryhy

**Türkmen dili** · [English](README.en.md)

<picture>
<source media="(prefers-color-scheme: dark)" srcset="data/tk/effort-dark.svg">
<img alt="Bu repozitoriýadaky Türkmenistanyň hukugy: onda näme bar, güýje giren ýyly boýunça üýtgeşmeler, resmi çeşmelere görä dolulygy we mazmunyň dogrulygy" src="data/tk/effort-light.svg" width="880">
</picture>

Türkmenistanyň kanunçylygy git taryhy görnüşinde: her madda üçin bir faýl, her wersiýa üçin onuň güýje giren güni bilen senelenen bir kommit, kommitiň awtory bolsa şol güni öz tekstinde görkezýän kanun (beýle bolmasa — neşir ediji). `git blame` her setiriň aňyrsyndaky namany görkezýär; `git log` maddanyň ähli üýtgeşmelerini sanap görkezýär; bir sene saýlanyňda şol gün güýjünde bolan tekst alynýar.

Ähli ýurtlaryň hukugy üçin ýeke-täk git taryhy bolan [lexifina/global-law](https://github.com/lexifina/global-law) taslamasynyň bölegi: bu Türkmenistanyň milli hukugy bolup, global-law ony `turkmenistan/national/acts/` ýolundan okaýar.

**Häzir onda näme bar:** Mejlisden Konstitusiýa, 22 kodeks (olaryň arasynda Raýat, Jenaýat, Raýat iş ýörediş, Jenaýat iş ýörediş, Zähmet, Maşgala we Administratiw hukuk bozulmalary hakynda kodeksler) we 284 kanun, her biri häzirki teksti bilen. [`REPRODUCE.md`](REPRODUCE.md) olary we saklanyp galan tekstleri sanaýar.

Konstitusiýa `konstitusiya/`, her kodeks `kodeksler/<ady>/` (`kodeksler/zahmet-kodeksi/` — Zähmet kodeksi), her kanun bolsa `kanunlar/<gol çekilen ýyly>/<belgisi>-<ady>/` bukjasynda (`kanunlar/2025/180-vii-wirtual-aktiwler/` — Wirtual aktiwler hakynda Kanun): her madda üçin bir faýl (`art-050.md`; 6¹-nji madda `art-006-1.md`), birinji maddadan öňki tekst (tassyklaýjy kanun, preambula) `giris.md` faýlynda (Konstitusiýada `preambula.md`), bölekleriň we baplaryň atlary `bolumler.md` faýlynda we olary sanap görkezýän `README.md`. Gurluşy [`STRUCTURE.md`](STRUCTURE.md) beýan edýär.

Tekst döwlet dili bolan türkmen dilinde (Konstitusiýanyň 21-nji maddasy), Mejlisiň neşir edişi ýaly berilýär. Rus we iňlis dillerindäki tekstler bu ýazga girmeýär.

## Git buýruklary görnüşindäki soraglar

| Sorag | Buýruk |
| --- | --- |
| Konstitusiýanyň 50-nji maddasynyň (dynç alyş hukugy) ähli üýtgeşmeleri | `git log -p --word-diff -- konstitusiya/art-050.md` |
| 50-nji maddanyň her setirini haýsy nama ýazdy? | `git blame konstitusiya/art-050.md` |
| Konstitusiýanyň ähli wersiýalary, her biriniň güýje giren güni bilen | `git log --format="%h %(trailers:key=In-force,valueonly,separator=) %an" -- konstitusiya ":(exclude)konstitusiya/README.md"` |
| 2024-nji ýylyň 1-nji ýanwaryndaky güýjünde bolan 50-nji madda | `python tools/on.py 2024-01-01 konstitusiya art-050` |

**Git-den daşarda** biz bu ýazgyny mugt we hemmeler üçin açyk ýerleşdirýäris:

- **[Claude-dan Türkmenistanyň hukugy barada soraň](https://global-law.lexifina.com/v1/try_claude?country=turkmenistan)**: Claude-y taýýar ilkinji sorag bilen açýar.
- **[ChatGPT-den soraň](https://global-law.lexifina.com/v1/try_chatgpt?country=turkmenistan)**: şol bir sorag ChatGPT-de.
- **[Saýtymyzda Türkmenistanyň hukugyndan gözläň](https://lexifina.com/law?country=turkmenistan&q=miras)**: "miras" sözi boýunça gözleg, her düzgüniň teksti we wersiýalary bilen, hasap açmak gerek däl.
- **[Işläp düzüjiler üçin REST API](https://global-law.lexifina.com/v1/search_law?query=miras&jurisdiction=turkmenistan)**: şol bir gözleg JSON görnüşinde, açarsyz. [Resminamalar şu ýerde](https://lexifina.com/api/global-law).

Iki kömekçi hem ýazgyny mugt Global law birikdirijisi (MCP, `https://global-law.lexifina.com/mcp`) arkaly okaýar; ilkinji gezek çat ony goşmak üçin salgylanma berýär. Türkmen ýa-da iňlis dilinde soraň.

**Ony aňsatlyk bilen özüňiz ýerleşdiriň.** Diňe git we Python gerek, gurallar bolsa siziň kompýuteriňizde işleýär:

```sh
git clone --depth 1 https://github.com/lexifina/global-law && cd global-law
python3 tools/countries.py add turkmenistan/national/acts
python3 tools/law.py show 2024-01-01 turkmenistan/national/acts/konstitusiya/art-050.md
```

Claude Code, Cursor, VS Code ýa-da Codex-de açylanda, klon şol bir gurallar bilen ýerli MCP serweri hem işledýär ([MCP.md](https://github.com/lexifina/global-law/blob/main/MCP.md)).

## Seneler

Her kommit wersiýanyň güýje giren gününiň günortan wagty (Asia/Ashgabat) bilen senelenýär we şol güni `In-force:` treýlerinde saklaýar; `Date-basis:` güniň nireden alnandygyny görkezýär:

- `commencement`: tekstiň öz maddasynda görkezilen gün ýa-da, gol çekilen pursadyndan güýje girýän bolsa, gol çekilen güni (Konstitusiýa: 2023-nji ýylyň 21-nji ýanwary, 531-VI belgili Konstitusion Kanun; Raýat kodeksi: 2026-njy ýylyň 1-nji ýanwary, Kanun № 162-VII). Bu kommitler kanuna degişli edilýär;
- `latest-amendment-signed`: üýtgetme bellikleri bolan jemlenen tekst (kodeksleriň köpüsi), bellikleriň atlandyrýan iň soňky üýtgediji kanunynyň gol çekilen güni bilen senelenýär (`Amended-to:`). Ol kanun şol gün ýa-da ondan biraz soň resmi taýdan çap edilen güni güýje girdi; Mejlisiň sahypasy muny görkezmeýär, şonuň üçin bu kommitler neşir edijä degişli edilýär;
- `signature-publication`: resmi taýdan çap edilen gününden güýje girýän üýtgedilmedik kanun, gol çekilen güni, ýagny güýje girip biljek iň irki güni bilen senelenýär; neşir edijä degişli edilýär.

Güýje giriş maddasy hem, üýtgetme belligi hem bolmadyk tekstler (halkara şertnamalary tassyklamak hakyndaky kanunlaryň we býujetleriň köpüsi) saklanyp galýar. Namalar öňki gurluşlaryň üstünden goşuldy, şonuň üçin kommitleriň tertibi seneleriň tertibine gabat gelmeýär: senäni `git log --before` bilen däl-de, `In-force:` treýlerini okaýan `tools/on.py` bilen soraň.

## Nähili barlanýar

- Her tekst Mejlisiň alnan sahypasyndan kod bilen derňelýär; şol bir keş şol bir kommitleri berýär.
- `tools/check_repo.py` her wersiýany güýje giren gününde we ondan öňki günde git-den yzyna okaýar we ony özünden gurlan korpus bilen deňeşdirýär. [`REPRODUCE.md`](REPRODUCE.md) korpusyň sha256-syny berýär, emma onuň üçin barlagyň işledilişini ýa-da ikinji gurluşy entek ýazga geçirmeýär.
- Şol bir barlag her kommitiň treýlerleriniň derňelmegini, birleşdiriji (merge) kommitleriň bolmazlygyny, kommit seneleriniň yza gitmezligini we geljekki sene bilen hiç zadyň bolmazlygyny talap edýär. Taryh diňe goşulýar: neşir edilen hiç bir kommit täzeden ýazylmaýar.
- [vulnerabilities/](vulnerabilities/): bu hukukda bolup biljek redaksiýa ýalňyşlyklary, global-law detektorlary tapýar we el bilen barlanýar. Entek işledilmedi.

## Nämäni görkezmeýär

- **Güni görkezilmedik tekstleri.** Mejlisiň sanap görkezýän 393 tekstinden 86-si saklanyp galýar: olaryň köpüsi güýje giriş maddasy bolmadyk halkara şertnamalary tassyklamak hakyndaky kanunlar we býujetler (seret: [`REPRODUCE.md`](REPRODUCE.md)).
- **Öňki wersiýalary.** Mejlis diňe häzirki tekstleri neşir edýär, şonuň üçin her namanyň bir wersiýasy bar; 2016-njy ýylda kabul edilen Konstitusiýa we onuň 2017 we 2020-nji ýyllardaky üýtgetmelerden soňky tekstleri, şeýle hem kodeksleriň iň soňky üýtgetmelerden öňki tekstleri şu ýerde ýok.
- **Raýat kodeksiniň 1087-nji maddasyny** aýratyn faýl hökmünde: onuň ady çeşmede ýalňyş ýazylan ("mada"), şonuň üçin onuň teksti `art-1086.md` faýlynyň ahyrynda.
- **Permanlary, kararlary, kazyýet tejribesini, ýerli namalary we halkara şertnamalary**: entek hiç biri ýok.

## Çeşmeler

| Çeşme | Görnüşi | Öňki wersiýalar | Bellikler |
| --- | --- | --- | --- |
| [Türkmenistanyň Mejlisi](https://mejlis.gov.tm/laws?lang=tm) (mejlis.gov.tm) | Kanunlaryň we kodeksleriň Mejlis tarapyndan berilýän tekstleri | ýok, diňe häzirki tekst | Bu ýerdäki her namanyň teksti |

## Ygtyýarnama

Seret: [`LICENSE`](LICENSE). Türkmenistanda kanunlar we beýleki resmi resminamalar awtorlyk hukugynyň obýekti däldir (Awtorlyk hukugy we oňa degişli hukuklar hakyndaky 2012-nji ýylyň 10-njy ýanwaryndaky 257-IV belgili Kanun, 7-nji madda); Lexifina-nyň düzüşi, kommit habarlary, tablisalary we gurallary CC0 1.0 boýunça jemgyýetçilik eýeçiligine berilýär.

Hiç bir emeli aň modeli hukuk tekstini ýazmady, terjime etmedi we düzetmedi, taryh gurlanda hem hiç biri işledilmeýär; skriptleri Claude Opus 5.5 modelinde işleýän Claude Code ýazdy, GPT-6 bolsa çykaryş we barlag kodlaryny ýazdy (seret: [`REPRODUCE.md`](REPRODUCE.md)).

Bu tekst iňlis dilindäki nusganyň ([README.en.md](README.en.md)) terjimesidir; tapawut bar bolsa, iňlis dilindäki nusga esas edilip alynýar.

## Wizuallaşdyrmalar

- [visualisations/](visualisations/): bu ammardan çekilen diagrammalar. Entek çekilmedi.

## Goşmaça maglumat

[lexifina/global-law](https://github.com/lexifina/global-law) repozitoriýasyndan (iňlis dilindäki sahypalar):

- [FEATURES.md](https://github.com/lexifina/global-law/blob/main/FEATURES.md): ähli mümkinçilikler we her korpusyň goldamaly zatlary (`git blame`, `law.py`, MCP gurallary)
- [FAQ.md](https://github.com/lexifina/global-law/blob/main/FAQ.md): soraglar we jogaplar · [CONTRIBUTING.md](https://github.com/lexifina/global-law/blob/main/CONTRIBUTING.md): üýtgeşmeleri teklip etmek · [MCP.md](https://github.com/lexifina/global-law/blob/main/MCP.md): MCP serweri · [REPRODUCE.md](https://github.com/lexifina/global-law/blob/main/REPRODUCE.md): nähili gurlandygy · [CHANGELOG.md](https://github.com/lexifina/global-law/blob/main/CHANGELOG.md)
- [FRESHNESS.md](https://github.com/lexifina/global-law/blob/main/FRESHNESS.md): her korpusyň näçe täzedigi · [Monitoring](https://github.com/lexifina/global-law/tree/main/monitoring): täzelenmeleriň işleýändigi · [WATCHING.md](https://github.com/lexifina/global-law/blob/main/WATCHING.md): her resmi çeşmäniň üýtgeşmeler üçin nähili yzarlanýandygy
- [performance/](https://github.com/lexifina/global-law/tree/main/performance): gurallaryň ölçelen tizligi
- [visualisations/](https://github.com/lexifina/global-law/tree/main/visualisations): dünýä hukugy boýunça diagrammalar we baglanyşyklar
- [Ejizlikler](https://github.com/lexifina/global-law/tree/main/vulnerabilities): neşir edilişi ýaly kanunçylykdaky ýalňyşlar
