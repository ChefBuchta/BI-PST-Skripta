# Ověření shody s BI-PST-Textbook.pdf

Kontrola proběhla 18. prosince 2026 nad sestaveným webem a samostatným PDF v kořeni pracovního adresáře PST. Otisk SHA-256 vstupu, projektové kopie a PDF nabízeného čtenáři je shodný.

| Část skript | Výsledek |
| --- | --- |
| Titulní strana a tištěný obsah, str. 1–4 | Znění titulních údajů souhlasí. Všech 119 položek obsahu má odpovídající text, číslo strany a platný odkaz na oddíl. |
| Výklad, str. 5–156 | Organizace předmětu a všech 10 číslovaných kapitol prošly porovnáním po stranách. |
| Matematická sazba a ilustrace | Všech 687 výřezů sestaveného webu souhlasí po pixelech s odpovídající oblastí PDF při trojnásobném rozlišení. U přesunutých názvů bloků se porovnává obraz po vyjmutí názvu do HTML záhlaví. |
| Studijní bloky | 50 zelených definic, 139 žlutých příkladů, 14 poznámek a 45 modrých vět a lemmat. Všech 42 modrých důkazů se načítá sbalených. |
| Hranice důkazů | 41 důkazů končí v místě koncového čtverečku. Krátký důkaz na str. 23 končí před lemmatem 2.12. Důkaz na str. 14 pokračuje v témže rozbalovacím bloku na str. 15. |

## Metoda

Skript `tools/verify.py` čte text výsledného HTML včetně rozbalovacích bloků a textové vrstvy výřezů. Pro každou stranu vyhledá každý zdrojový řádek a porovná četnost všech jeho tisknutelných znaků v souhrnu za stranu. Při porovnání sjednocuje mezery, zalomení a podobu dělicího spojovníku. Vzorce a obrázky ve výřezech kontroluje samostatně vykreslením z původního PDF.

Web používá průběžný text. Opakovaná tisková záhlaví a zápatí nahrazují odkazy na stránky PDF. V obsahu jsou místo tečkovaných vodítek klikatelné řádky. Vyhledávací index zahrnuje titulní stranu, organizaci předmětu a každou kapitolu.

## Sazba textu

V kapitolách a organizaci předmětu má 329 položek seznamů předsazenou odrážku nebo původní číslování. Pod „Cvičení“ jsou ve vnořeném seznamu čtyři podmínky, pod „Zkouška“ šest. Poslední podmínka se při zalomení zobrazuje celá v jedné položce.

Převod rozlišuje 178 mezititulků a přesouvá 95 názvů ze začátku odstavce do barevného záhlaví příslušného bloku. U příkladu 1.1 je tak název o hodu dvěma mincemi v záhlaví a otázka začíná samostatným odstavcem. Znění nadále pokrývá řádková kontrola proti PDF.

V Chromu se při šířkách 390 a 1280 px všech 12 stránek vešlo do okna bez vodorovného posouvání celé stránky. Kontrola ověřila také viditelnost mezititulků a odrážek, přiřazení podmínek ke cvičení a zkoušce a otevírání důkazů v kapitolách.

Příkaz `mkdocs build --strict` prošel. V prohlížeči bylo ověřeno výchozí sbalení, otevření a opětovné zavření důkazu a barvy záhlaví definice, příkladu a věty. Postup k opakování kontroly je v [README](README.md).
