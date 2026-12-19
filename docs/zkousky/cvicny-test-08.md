# Cvičný test 8

**6 úloh · 60 bodů**

U spojitého rozdělení označuje qₚ kvantil, pro který platí P(X ≤ qₚ) = p.

## 1. Losování týmů

Osm různých hráčů náhodně rozdělíme na červený a modrý tým po čtyřech.<br>
Všechny čtveřice pro červený tým jsou stejně pravděpodobné.

**(a) 5 bodů.** Jaká je pravděpodobnost, že sourozenci Eva a Jan budou ve stejném týmu?

**(b) 5 bodů.** Jsou-li sourozenci spolu, jaká je pravděpodobnost, že ve stejném týmu bude i hráč Petr?

??? proof "Řešení"
    **(a)**

    - Zařazením Evy je určen její tým a pro dalších sedm hráčů v něm zbývají tři místa.
    - Jan je se stejnou pravděpodobností na kterémkoli ze sedmi míst, takže výsledek je **3/7**.

    **(b)**

    - Po obsazení dvou míst sourozenci jsou v jejich týmu volná dvě místa a zbývá šest hráčů.
    - Podmíněná pravděpodobnost je **2/6 = 1/3**.

    [Výklad ve skriptech · 1.1](../oddil-1-1.md)

## 2. Doba čtení štítku

Doba načtení X v sekundách má distribuční funkci F(x) = 0 pro x < 0, F(x) = x²/9 pro 0 ≤ x ≤ 3 a F(x) = 1 pro x > 3.

**(a) 5 bodů.** Najděte 64% kvantil a hustotu X.

**(b) 5 bodů.** Jak ze vstupu U ∼ Unif(0,1) simulovat X a jaká hodnota vznikne při U = 0,36?

??? proof "Řešení"
    **(a)**

    - Na intervalu růstu řešíme x²/9 = 0,64 a bereme kladný kořen, tedy **2,4 s**.
    - Derivací dostáváme **f(x) = 2x/9** na (0,3), mimo tento interval 0.

    **(b)**

    - Inverzní metoda dosadí rovnoměrné číslo do kvantilové funkce získané řešením F(x) = u.
    - Použijeme **X = 3√U**, pro zadaný vstup tedy **1,8 s**.

    [Výklad ve skriptech · 3.5](../oddil-3-5.md)

## 3. Balíček dvou služeb

Zákazník koupí službu A s pravděpodobností 0,4 a službu B s pravděpodobností 0,3.<br>
Obě koupí s pravděpodobností 0,18.<br>
Obchod získá 100 Kč za A a 200 Kč za B, ceny se sčítají.

**(a) 5 bodů.** Sestavte celé rozdělení tržby R za zákazníka.

**(b) 5 bodů.** Určete střední tržbu a její rozptyl.

??? proof "Řešení"
    **(a)**

    - Pouze A má pravděpodobnost 0,4 − 0,18 = 0,22 a pouze B pravděpodobnost 0,3 − 0,18 = 0,12.
    - Obojí má pravděpodobnost 0,18 a žádná koupě zbývajících 0,48.
    - Hodnotám **0, 100, 200 a 300 Kč** tedy odpovídají pravděpodobnosti **0,48, 0,22, 0,12 a 0,18**.

    **(b)**

    - E(R) = 100 · 0,22 + 200 · 0,12 + 300 · 0,18 = **100 Kč**.
    - Druhý moment je 10 000 · 0,22 + 40 000 · 0,12 + 90 000 · 0,18 = 23 200 Kč².
    - Var(R) = E(R²) − E(R)² = **13 200 Kč²**.

    [Výklad ve skriptech · 4.1](../oddil-4-1.md)

## 4. Histogram s nestejně širokými třídami

Ze 40 naměřených dob spadlo 8 do intervalu [0,2), 20 do [2,6) a 12 do [6,12) sekund.<br>
Sestavujete histogram odhadující hustotu, jehož celková plocha má být jedna.

**(a) 5 bodů.** Určete výšky všech sloupců a vysvětlete vliv jejich šířky.

**(b) 5 bodů.** Odhadněte z histogramu podíl měření mezi 3 a 5 sekundami a vysvětlete, zda lze tento podíl ze zadaných četností určit přesně.

??? proof "Řešení"
    **(a)**

    - Plochy mají být rovny relativním četnostem 0,2, 0,5 a 0,3.
    - Výška je plocha dělená šířkou třídy, tedy postupně **0,10; 0,125; 0,05** v jednotkách 1/s.

    **(b)**

    - Interval [3,5] zabírá šířku 2 uvnitř druhé třídy, proto z plochy vyjde **2 · 0,125 = 0,25**.
    - Jde o odhad s rovnoměrným rozprostřením hmoty uvnitř třídy; přesná poloha dvaceti měření v této třídě chybí.

    [Výklad ve skriptech · 6.3](../oddil-6-3.md)

## 5. Kolísání objemu při plnění lahviček

Změřili jsme objem ve 13 nezávisle naplněných lahvičkách.<br>
Předpokládejte normální rozdělení objemu s neznámou střední hodnotou a neznámým rozptylem σ².<br>
Opravený výběrový rozptyl je s² = 1,44 ml².<br>
Pro rozdělení χ² s 12 stupni volnosti použijte q₀,₀₂₅ ≈ 4,404 a q₀,₉₇₅ ≈ 23,337.

**(a) 5 bodů.** Sestrojte oboustranný 95% interval spolehlivosti pro rozptyl.

**(b) 2 body.** Určete odpovídající interval pro směrodatnou odchylku v ml.

**(c) 3 body.** Pomocí intervalu rozhodněte na hladině 5 %, zda se rozptyl liší od referenční hodnoty 1 ml².

??? proof "Řešení"
    **(a)**

    - U normálního výběru má veličina (n − 1)S²/σ² rozdělení χ² s n − 1 stupni volnosti.
    - Středních 95 % tohoto rozdělení leží mezi zadanými kvantily, po 2,5 % zbývá v každém chvostu.
    - Po vyjádření σ² dělíme pro dolní mez větším kvantilem a pro horní mez menším.
    - (n − 1)s² = 12 · 1,44 = 17,28 ml².
    - Interval pro σ² je **(17,28/23,337; 17,28/4,404) ≈ (0,740; 3,924) ml²**.

    **(b)**

    - Odmocnina je na kladných číslech rostoucí, takže stačí odmocnit obě meze ve stejném pořadí.
    - Interval pro σ je přibližně **(0,861; 1,981) ml**.

    **(c)**

    - Testujeme H₀: σ² = 1 ml² proti H₁: σ² ≠ 1 ml².
    - Oboustranné alternativě na hladině 5 % odpovídá oboustranný 95% interval pro rozptyl z části (a).
    - Hodnota 1 ml² leží uvnitř tohoto intervalu, takže **H₀ nezamítáme**.
    - Ačkoli ve výběru vyšlo 1,44 ml², při této velikosti výběru jsou data slučitelná i s referenčním rozptylem.

    [Výklad ve skriptech · Intervalové odhady pro rozptyl](../oddil-8-3.md)

## 6. Regrese po změně jednotek

Pro čas výroby y v minutách podle délky x v centimetrech vyšla regresní přímka ŷ = 4 + 0,3x.<br>
Výběrová korelace je 0,75.

**(a) 5 bodů.** Přepište model pro délku v metrech a čas v sekundách a zjistěte, jak se změní korelace.

**(b) 5 bodů.** Zakázka dlouhá 0,4 m trvala 1 020 sekund: určete reziduum a podíl variability vysvětlený původní přímkou.

??? proof "Řešení"
    **(a)**

    - Pro délku u v metrech dosadíme x = 100u a celý předpis vynásobíme 60 sekundami za minutu.
    - Nová přímka je **ŷ v sekundách = 240 + 1 800u**.
    - Korelace je bezrozměrná a při těchto kladných změnách měřítka zůstane **0,75**.

    **(b)**

    - Odhad pro tuto zakázku je 240 + 1 800 · 0,4 = 960 sekund.
    - Reziduum ve směru pozorování minus předpověď je **+60 sekund**, tedy jedna minuta navíc.
    - V jednoduché regresi s absolutním členem přímka vysvětluje **r² = 0,5625**, tedy 56,25 % výběrové variability.

    [Výklad ve skriptech · 10.2](../oddil-10-2.md)
