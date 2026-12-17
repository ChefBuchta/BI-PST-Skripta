# Ověření shody s BI-PST-Textbook.pdf

Kontrola proběhla 17. prosince 2026 nad sestaveným webem a samostatným PDF ze složky Downloads. Otisk SHA-256 vstupu, projektové kopie a PDF nabízeného čtenáři je shodný.

| Část skript | Výsledek |
| --- | --- |
| Titulní strana a tištěný obsah, str. 1–4 | Znění titulních údajů souhlasí. Všech 119 položek obsahu má odpovídající text, číslo strany a platný odkaz na oddíl. |
| Výklad, str. 5–156 | Organizace předmětu a všech 10 číslovaných kapitol prošly porovnáním po stranách. |
| Matematická sazba a ilustrace | Všech 686 výřezů sestaveného webu souhlasí po pixelech s odpovídající oblastí PDF při trojnásobném rozlišení. U přesunutých názvů bloků se porovnává obraz po vyjmutí názvu do HTML záhlaví. |
| Studijní bloky | 50 zelených definic, 147 žlutých příkladů a 45 modrých vět a lemmat. Všech 42 modrých důkazů se načítá sbalených. |
| Hranice důkazů | 41 důkazů končí v místě koncového čtverečku. Krátký důkaz na str. 23 končí před lemmatem 2.12. Důkaz na str. 14 pokračuje v témže rozbalovacím bloku na str. 15. |

## Metoda

Skript `tools/verify.py` čte text výsledného HTML včetně rozbalovacích bloků a textové vrstvy výřezů. Pro každou stranu vyhledá každý zdrojový řádek a porovná četnost všech jeho tisknutelných znaků v souhrnu za stranu. Při porovnání sjednocuje mezery, zalomení a podobu dělicího spojovníku. Vzorce a obrázky ve výřezech kontroluje samostatně vykreslením z původního PDF.

Web používá průběžný text. Opakovaná tisková záhlaví a zápatí nahrazují odkazy na stránky PDF. V obsahu jsou místo tečkovaných vodítek klikatelné řádky. Vyhledávací index zahrnuje titulní stranu, organizaci předmětu a každou kapitolu.

Příkaz `mkdocs build --strict` prošel. V prohlížeči bylo ověřeno výchozí sbalení, otevření a opětovné zavření důkazu a barvy záhlaví definice, příkladu a věty. Postup k opakování kontroly je v [README](README.md).
