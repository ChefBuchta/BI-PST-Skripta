<a class="source-page" id="strana-75" href="assets/BI-PST-Textbook.pdf#page=75">Strana 75</a>

# 4 Náhodné vektory {#section-4}

<p>Někdy měříme na <em>jednom</em> <em>výsledku</em> experimentu <em>několik</em> náhodných <em>veličin</em> najednou. Např. hmotnost a výšku náhodně vybraného studenta.</p>

<p>Tyto soubory náhodných veličin označujeme jako náhodné vektory. Jednotlivé veličiny mohou mít různá rozdělení a hodnoty veličin na sobě mohou silně záviset. Je tedy vhodné <em>zkoumat</em> jejich <em>rozdělení</em> <em>společně</em> jako tzv. <em>sdružené</em> <em>rozdělení</em>.</p>

<div class="admonition definition"><p class="admonition-title">Definice 4.1.</p>

<div class="facsimile" style="width:40.914em" data-crop="75,235,638,1574,807" data-label-masks="8,3,140,35 140,3,156,35 156,3,215,35"><img src="assets/sazba/p075-235-638.webp" loading="lazy" width="1339" height="169" alt=""><span class="transcript">Máme-li dvě náhodné veličiny X a Y definované na stejném pravděpodob- nostním prostoru (Ω, F, P), pak definujeme jejich sdruženou distribuční funkci FX,Y (x, y) vztahem FX,Y (x, y) = P(X ≤x ∩Y ≤y).</span></div>

<p>Pro <em>n</em> náhodných veličin <em>X</em><sub>1</sub><em>, X</em><sub>2</sub><em>, . . . , X</em><sub><em>n</em></sub> definujeme sdruženou distribuční funkci</p>

<div class="facsimile" style="width:23.008em" data-crop="75,528,880,1281,930" data-label-masks=""><img src="assets/sazba/p075-528-880.webp" loading="lazy" width="753" height="50" alt=""><span class="transcript">FX(x) = P(X ≤x) = P(X1 ≤x1 ∩. . . ∩Xn ≤xn).</span></div>

<p>Zde používáme pro vektory značení<strong><em> x</em></strong> = (<em>x</em><sub>1</sub><em>, . . . , x</em><sub><em>n</em></sub>) a<strong><em> X</em></strong> = (<em>X</em><sub>1</sub><em>, . . . , X</em><sub><em>n</em></sub>). Dvojici (<em>X, Y</em> ) resp. <em>n</em>-tici <strong><em>X</em></strong> = (<em>X</em><sub>1</sub><em>, . . . , X</em><sub><em>n</em></sub>) nazýváme <em>náhodným</em> <em>vektorem</em>.</p>

</div>

<div class="admonition example"><p class="admonition-title">Příklad 4.2.</p>

<p>Nechť náhodné veličiny <em>X</em> a <em>Y</em> mají následující pravděpodobnosti jednotlivých kombinací hodnot:</p>

<div class="facsimile" style="width:16.836em" data-crop="75,629,1139,1180,1318" data-label-masks=""><img src="assets/sazba/p075-629-1139.webp" loading="lazy" width="551" height="179" alt=""><span class="transcript">x P(X = x ∩Y = y) 0.5 1 2 y 1 0.3 0.1 0.3 2 0 0.1 0.2</span></div>

<p><em>Určete</em> <em>sdruženou</em> <em>distribuční</em> <em>funkci</em> <em>F</em><sub><em>X,Y</em></sub><sub> (</sub><em>x, y</em>) = P(<em>X</em> ≤ <em>x</em> ∩ <em>Y</em> ≤ <em>y</em>)<em>.</em></p>

<div class="facsimile" style="width:15.003em" data-crop="75,663,1386,1154,1649" data-label-masks=""><img src="assets/sazba/p075-663-1386.webp" loading="lazy" width="491" height="263" alt=""><span class="transcript">y 0.3 0.5 1 0 2 0.3 0.4 0.7 0 1 0 0 0 0 x 0 0.5 1 2</span></div>

</div>

<p><strong>Vlastnosti</strong> <strong>sdružené</strong> <strong>distribuční</strong> <strong>funkce</strong></p>

<p>Sdružená distribuční funkce má analogické vlastnosti jako klasická distribuční funkce:</p>

<div class="admonition theorem"><p class="admonition-title">Věta 4.3.</p>

<p><em>Distribuční</em> <em>funkce</em> <em>F</em><sub><em>X,Y</em></sub> <em>náhodných</em> <em>veličin</em> <em>X</em> <em>a</em> <em>Y</em> <em>má</em> <em>následující</em> <em>vlastnosti:</em></p>

<p><em>i)</em> <em>Když</em> <em>x</em><sub>1</sub> <em>&lt; x</em><sub>2</sub> <em>a</em> <em>y</em><sub>1</sub> <em>&lt; y</em><sub>2</sub> <em>tak</em> <em>F</em><sub><em>X,Y</em></sub><sub> (</sub><em>x</em><sub>1</sub><em>, y</em><sub>1</sub>) ≤ <em>F</em><sub><em>X,Y</em></sub><sub> (</sub><em>x</em><sub>2</sub><em>, y</em><sub>2</sub>)</p>

<div class="facsimile" style="width:19.678em" data-crop="75,240,1925,884,2196" data-label-masks=""><img src="assets/sazba/p075-240-1925.webp" loading="lazy" width="644" height="271" alt=""><span class="transcript">ii) ∀y ∈R, lim x→−∞FX,Y (x, y) = 0 a ∀x ∈R, lim y→−∞FX,Y (x, y) = 0 iii) ∀y ∈R, lim x→∞FX,Y (x, y) = FY (y) a ∀x ∈R, lim y→∞FX,Y (x, y) = FX(x).</span></div>

</div>

<details class="proof"><summary>Důkaz.</summary>

<div class="facsimile" style="width:40.883em" data-crop="75,235,2210,1573,2248" data-label-masks="8,3,105,36"><img src="assets/sazba/p075-235-2210.webp" loading="lazy" width="1338" height="38" alt=""><span class="transcript">Analogicky jako u jedné proměnné.</span></div>

</details>

<a class="source-page" id="strana-76" href="assets/BI-PST-Textbook.pdf#page=76">Strana 76</a>

## 4.1 Diskrétní náhodné vektory {#subsection-4-1}

### 4.1.1 Diskrétní sdružené rozdělení {#subsubsection-4-1-1}

<p>Jsou-li veličiny <em>X</em> a <em>Y</em> <em>diskrétní</em>, je často výhodné popisovat jejich rozdělení pomocí pravdě&shy;podobností jednotlivých kombinací hodnot.</p>

<div class="admonition definition"><p class="admonition-title">Definice 4.4.</p>

<p>Diskrétní náhodné veličiny <em>X</em> a <em>Y</em> mají <em>sdružené</em> <em>pravděpodobnosti</em> možných hodnot</p>

<div class="facsimile" style="width:20.197em" data-crop="76,574,671,1235,717" data-label-masks=""><img src="assets/sazba/p076-574-671.webp" loading="lazy" width="661" height="46" alt=""><span class="transcript">P(X = x ∩Y = y) = P({X = x} ∩ {Y = y}).</span></div>

<p>Sdružené pravděpodobnosti lze uvažovat jako funkci <em>x</em> a <em>y</em>. Té pak říkáme <em>sdružená</em> <em>prav&shy;</em><em>děpodobnostní</em> <em>funkce</em> (<em>X, Y</em> ).</p>

<p><em>Sdružené</em> <em>rozdělení</em> diskrétního náhodného vektoru tak lze ekvivalentně zadat buďto po&shy;mocí sdružené distribuční funkce, nebo pomocí sdružených pravděpodobností.</p>

<p><em>Sdružená</em> <em>distribuční</em> <em>funkce</em> diskrétních náhodných veličin má tvar</p>

<div class="facsimile" style="width:31.136em" data-crop="76,395,987,1414,1077" data-label-masks=""><img src="assets/sazba/p076-395-987.webp" loading="lazy" width="1019" height="90" alt=""><span class="transcript">X X FX,Y (x, y) = P(X ≤x ∩Y ≤y) = P(X = xi ∩Y = yj) {i: xi≤x} {j: yj≤y}</span></div>

<p>Z toho vidíme, že <em>F</em><sub><em>X,Y</em></sub><sub> (</sub><em>x, y</em>) má v diskrétním případě “schodovitou” strukturu.</p>

<p>Pro diskrétní sdružené rozdělení platí <em>normalizační</em> <em>podmínka</em> podobně jako v jednoroz&shy;měrném případě:</p>

<div class="facsimile" style="width:32.481em" data-crop="76,373,1309,1436,1556" data-label-masks=""><img src="assets/sazba/p076-373-1309.webp" loading="lazy" width="1063" height="247" alt=""><span class="transcript">  X X X all yj{Y = yj} P(X = xi ∩Y = yj) = {X = xi} ∩S P all xi all yj all xi X X P ({X = xi} ∩ {Y ∈R}) = P (X = xi) = 1 = all xi all xi    S = P ({X ∈R}) = P(Ω) = 1 all xi{X = xi} podrobněji: = P</span></div>

</div>

<p><strong>Diskrétní</strong> <strong>sdružené</strong> <strong>rozdělení</strong> <strong>–</strong> <strong>vizualizace</strong></p>

<div class="facsimile" style="width:36.422em" data-crop="76,231,1642,1423,2263" data-label-masks=""><img src="assets/sazba/p076-231-1642.webp" loading="lazy" width="1192" height="621" alt=""><span class="transcript">Sdruˇzen´a distribuˇcn´ı funkce Sdruˇzen´e pravdˇepodobnosti 1 0.4 FX,Y P(X = x ∩Y = y) 0.3 0.5 0.2 0 0.5 1 2 3.5 0 1 2 3.5 0 0 0.5 1 2 1 2 x y x y y 0 0.3 0.5 1 2 0 0.3 0.4 0.7 x P(X = x ∩Y = y) 0.5 1 2 1 0 0 0 0 y 2 0 0.1 0.2 1 0.3 0.1 0.3 x 0 0.5 1 2</span></div>

<a class="source-page" id="strana-77" href="assets/BI-PST-Textbook.pdf#page=77">Strana 77</a>

### 4.1.2 Diskrétní marginální rozdělení {#subsubsection-4-1-2}

<p>Někdy známe <em>sdružené</em> <em>rozdělení</em> náhodných veličin <em>X</em> a <em>Y</em> , ale potřebujeme <em>pouze</em> <em>rozdělení</em> <em>veličiny</em> <em>X</em>. Takto získané rozdělení nazýváme <em>marginální</em> <em>rozdělení</em> náhodné veličiny <em>X</em>.</p>

<div class="admonition theorem"><p class="admonition-title">Věta 4.5.</p>

<p><em>Uvažujme</em> <em>diskrétní</em> <em>náhodné</em> <em>veličiny</em> <em>X</em> <em>a</em> <em>Y</em> <em>se</em> <em>sdruženými</em> <em>pravděpodobnostmi</em> P(<em>X</em> = <em>x</em> ∩ <em>Y</em> = <em>y</em>)<em>.</em> Marginální rozdělení <em>diskrétní</em> <em>náhodné</em> <em>veličiny</em> <em>X</em> <em>je</em> <em>určeno</em> <em>pravděpo&shy;</em><em>dobnostmi</em></p>

<div class="facsimile" style="width:26.919em" data-crop="77,273,638,1154,818" data-label-masks=""><img src="assets/sazba/p077-273-638.webp" loading="lazy" width="881" height="180" alt=""><span class="transcript">X P(X = x ∩Y = yj) P(X = x) = all yj X P(X = xi ∩Y = y). Podobně P(Y = y) = all xi</span></div>

</div>

<details class="proof"><summary>Důkaz.</summary>

<div class="facsimile" style="width:40.883em" data-crop="77,235,832,1573,1037" data-label-masks="7,3,105,36"><img src="assets/sazba/p077-235-832.webp" loading="lazy" width="1338" height="205" alt=""><span class="transcript">Všechny jevy {Y = yj} tvoří nejvýše spočetný disjunktní rozklad Ω = S j{Y = yj}: P(X = x) = P({X = x} ∩ {Y ∈R}) = P({X = x} ∩(S j{Y = yj})) =  =  [ X ({X = x} ∩ {Y = yj}) P({X = x} ∩ {Y = yj}). = P j j</span></div>

</details>

<div class="admonition example"><p class="admonition-title">Příklad 4.6.</p>

<p>Nechť náhodné veličiny <em>X</em> a <em>Y</em> mají následující sdružené pravděpodobnosti:</p>

<div class="facsimile" style="width:21.053em" data-crop="77,549,1122,1238,1343" data-label-masks=""><img src="assets/sazba/p077-549-1122.webp" loading="lazy" width="689" height="221" alt=""><span class="transcript">x P(X = x ∩Y = y) 0.5 1 2 P(Y = y) y 2 0 0.1 0.2 0.3 1 0.3 0.1 0.3 0.7 P(X = x) 0.3 0.2 0.5</span></div>

<p><em>Určete</em> <em>marginální</em> <em>pravděpodobnosti</em> P(<em>X</em> =<em> x</em>) <em>a</em> P(<em>Y</em> =<em> y</em>)<em>.</em></p>

<div class="facsimile" style="width:14.514em" data-crop="77,658,1407,1133,1739" data-label-masks=""><img src="assets/sazba/p077-658-1407.webp" loading="lazy" width="475" height="332" alt=""><span class="transcript">   0.7 pro y = 1 0.3 pro y = 2 0 jinde P(Y = y) =        0.3 pro x = 0.5 0.2 pro x = 1 0.5 pro x = 2 0 jinde. P(X = x) =    </span></div>

</div>

### 4.1.3 Nezávislost diskrétních náhodných veličin {#subsubsection-4-1-3}

<p>Stejně jako u náhodných jevů, často se nám hodí prozkoumat, zda znalost hodnoty jedné náhodné veličiny může ovlivnit rozdělení veličiny druhé.</p>

<div class="admonition definition"><p class="admonition-title">Definice 4.7.</p>

<div class="facsimile" style="width:40.914em" data-crop="77,235,1931,1574,2264" data-label-masks="8,7,140,40 140,7,155,40 155,7,214,40"><img src="assets/sazba/p077-235-1931.webp" loading="lazy" width="1339" height="333" alt=""><span class="transcript">Náhodné veličiny X a Y nazýváme nezávislé, pokud pro všechna x, y ∈R jsou jevy {X ≤x} a {Y ≤y} nezávislé. Tedy pokud pro všechna x, y ∈R platí rovnost P(X ≤x ∩Y ≤y) = P(X ≤x) · P(Y ≤y). Náhodné veličiny X1, . . . , Xn nazýváme nezávislé, jestliže pro každé x ∈Rn platí rovnost n Y P(X ≤x) = P(Xi ≤xi). i=1</span></div>

<a class="source-page" id="strana-78" href="assets/BI-PST-Textbook.pdf#page=78">Strana 78</a>

<div class="facsimile" style="width:40.944em" data-crop="78,235,337,1575,505" data-label-masks=""><img src="assets/sazba/p078-235-337.webp" loading="lazy" width="1340" height="168" alt=""><span class="transcript">Náhodné veličiny X1, X2, . . . tvořící spočetnou kolekci nazýváme nezávislé, pokud je každá konečná n-tice Xi1, . . . , Xin nezávislá. Pro diskrétní a spojité náhodné veličiny je možno ověření nezávislosti zjednodušit pomocí pravděpodobností a hustot.</span></div>

</div>

<div class="admonition theorem"><p class="admonition-title">Věta 4.8.</p>

<div class="facsimile" style="width:40.914em" data-crop="78,235,521,1574,867" data-label-masks="7,7,85,40 85,7,97,40 97,7,155,40"><img src="assets/sazba/p078-235-521.webp" loading="lazy" width="1339" height="346" alt=""><span class="transcript">Diskrétní náhodné veličiny X a Y jsou nezávislé, pokud pro všechna x, y ∈R jsou jevy {X = x} a {Y = y} nezávislé. Tedy pokud pro všechna x, y ∈R platí rovnost P(X = x ∩Y = y) = P(X = x) · P(Y = y). Náhodné veličiny X1, . . . , Xn jsou nezávislé, jestliže pro každé x ∈Rn platí rovnost n Y P(X = x) = P(Xi = xi). i=1</span></div>

</div>

<details class="proof"><summary>Důkaz.</summary>

<div class="facsimile" style="width:40.944em" data-crop="78,235,885,1575,1044" data-label-masks="8,2,105,35"><img src="assets/sazba/p078-235-885.webp" loading="lazy" width="1340" height="159" alt=""><span class="transcript">Pokud platí podmínka pro rovnosti, musí platit i pro nerovnosti (součet pravděpo- dobností disjunktních jevů). Pokud platí podmínka pro nerovnosti, musí platit i pro rovnosti (rozdíl pravděpodobností vhodných nerovností dá rovnosti).</span></div>

</details>

<div class="admonition example"><p class="admonition-title">Příklad 4.9</p>

<p>(– pokračování)<strong>.</strong> Náhodné veličiny<em> X</em> a<em> Y</em> mají následující sdružené a marginální pravděpodobnosti:</p>

<div class="facsimile" style="width:35.536em" data-crop="78,235,1166,1398,1508" data-label-masks=""><img src="assets/sazba/p078-235-1166.webp" loading="lazy" width="1163" height="342" alt=""><span class="transcript">x P(X = x ∩Y = y) 0.5 1 2 P(Y = y) y 2 0 0.1 0.2 0.3 1 0.3 0.1 0.3 0.7 P(X = x) 0.3 0.2 0.5 Jsou X a Y nezávislé? Nejsou, protože pro x = 0.5 a y = 2 platí 0 = P(X = 0.5 ∩Y = 2)̸ = P(X = 0.5) · P(Y = 2) = 0.3 · 0.3 = 0.09.</span></div>

</div>

<div class="admonition example"><p class="admonition-title">Příklad 4.10</p>

<p>(– Alice, Bob a sázka na hod kostkou)<strong>.</strong> Alice a Bob sází na výsledek hodu kostkou. Alice sází na sudé (2,4,6), Bob sází na vysoké hodnoty (4,5,6). Padne-li vsazená hodnota, příslušná osoba získá jednu korunu z banku, jinak jednu korunu prohraje. Nechť <em>X</em> je náhodná veličina, značící zisk či ztrátu Alice po jednom kole hry a<em> Y</em> totéž pro Boba.<em> Najděte</em> <em>sdružené</em> <em>rozdělení</em> <em>vektoru</em> (<em>X, Y</em> ). Na základě výsledku hodů kostkou každý z hráčů buď získá, nebo ztratí. Rozepišme možné výsledky:</p>

<div class="facsimile" style="width:23.925em" data-crop="78,513,1720,1296,1881" data-label-masks=""><img src="assets/sazba/p078-513-1720.webp" loading="lazy" width="783" height="161" alt=""><span class="transcript">Hodnota na kostce 1 2 3 4 5 6 Pravděpodobnost 1/6 1/6 1/6 1/6 1/6 1/6 Výhra Alice (X) -1 1 -1 1 -1 1 Výhra Boba (Y ) -1 -1 -1 1 1 1</span></div>

<p>Pro jednotlivé kombinace hodnot −1 a 1 můžeme najít sdružené pravděpodobnosti:</p>

<div class="facsimile" style="width:13.964em" data-crop="78,676,1943,1133,2102" data-label-masks=""><img src="assets/sazba/p078-676-1943.webp" loading="lazy" width="457" height="159" alt=""><span class="transcript">x P(X = x ∩Y = y) −1 1 y −1 2/6 1/6 1 1/6 2/6</span></div>

</div>

<div class="admonition example"><p class="admonition-title">Příklad 4.10</p>

<p>(– Alice, Bob a sázka na hod kostkou)<strong>.</strong> <em>Najděte</em> <em>marginální</em> <em>rozdělení</em> <em>výhry</em> <em>pro</em> <em>Alici</em> <em>a</em> <em>Boba</em> <em>zvlášť.</em></p>

<p>Marginální rozdělení získáme řádkovými a sloupcovými součty:</p>

<a class="source-page" id="strana-79" href="assets/BI-PST-Textbook.pdf#page=79">Strana 79</a>

<div class="facsimile" style="width:18.853em" data-crop="79,596,329,1213,525" data-label-masks=""><img src="assets/sazba/p079-596-329.webp" loading="lazy" width="617" height="196" alt=""><span class="transcript">x P(X = x ∩Y = y) −1 1 P(Y = y) y −1 2/6 1/6 1/2 1 1/6 2/6 1/2 P(X = x) 1/2 1/2</span></div>

<p>Výsledek bychom dokázali získat i bez znalosti teorie náhodných vektorů. Marginální rozdělení je jednorozměrné rozdělení náhodné veličiny, tak jak ho známe z dřívějška, bez ohledu na druhou veličinu. Zde můžeme snadno říct, že např. Alice má stejnou šanci na výhru i prohru, tedy 50:50.</p>

<p><em>Jsou</em> <em>hodnoty</em> <em>výhry</em> <em>Alice</em> <em>a</em> <em>Boba</em> <em>nezávislé?</em> Ne, snadno ověříme, že např.</p>

<div class="facsimile" style="width:27.225em" data-crop="79,459,695,1350,739" data-label-masks=""><img src="assets/sazba/p079-459-695.webp" loading="lazy" width="891" height="44" alt=""><span class="transcript">1/3 = P(X = 1 ∩Y = 1)̸ = P(X = 1) · P(Y = 1) = 1/2 · 1/2 = 1/4.</span></div>

</div>

### 4.1.4 Diskrétní podmíněné rozdělení {#subsubsection-4-1-4}

<div class="facsimile" style="width:40.944em" data-crop="79,235,840,1575,1008" data-label-masks=""><img src="assets/sazba/p079-235-840.webp" loading="lazy" width="1340" height="168" alt=""><span class="transcript">Zabývejme se nyní rozdělením náhodné veličiny X za předpokladu, že známe hodnotu náhodné veličiny Y = y. Zajímáme se, jak částečná informace o výsledku experimentu změní naše úvahy. Obecně se podmíněné rozdělení definuje pomocí podmíněné distribuční funkce. My se však budeme zabývat zvlášť diskrétními a spojitými náhodnými veličinami.</span></div>

<p>Pro<em> diskrétní</em> veličiny zavedeme podmíněné rozdělení pomocí<em> podmíněné</em> <em>pravděpodobnosti</em> za podmínky, že nastal jev {<em>Y</em> =<em> y</em>}:</p>

<div class="admonition definition"><p class="admonition-title">Definice 4.11.</p>

<p>Nechť P(<em>Y</em> = <em>y</em>) <em>&gt;</em> 0. Potom je <em>podmíněná</em> <em>distribuční</em> <em>funkce</em> <em>F</em><sub><em>X</em></sub><sub>|</sub><sub><em>Y</em></sub><sub> (</sub>·|<em>y</em>) veličiny <em>X</em> dáno (za podmínky) <em>Y</em> =<em> y</em> určena vztahem</p>

<div class="facsimile" style="width:23.253em" data-crop="79,524,1202,1285,1293" data-label-masks=""><img src="assets/sazba/p079-524-1202.webp" loading="lazy" width="761" height="91" alt=""><span class="transcript">FX|Y (x|y) = P(X ≤x|Y = y) = P(X ≤x ∩Y = y) P(Y = y) .</span></div>

<p><em>Podmíněné</em> <em>pravděpodobnosti</em> hodnot <em>X</em> dáno (za podmínky) <em>Y</em> =<em> y</em> jsou analogicky</p>

<div class="facsimile" style="width:17.569em" data-crop="79,617,1364,1192,1455" data-label-masks=""><img src="assets/sazba/p079-617-1364.webp" loading="lazy" width="575" height="91" alt=""><span class="transcript">P(X = x|Y = y) = P(X = x ∩Y = y) P(Y = y) .</span></div>

<p><strong>Ilustrace</strong> <strong>podmíněných</strong> <strong>pravděpodobností</strong> P(<em>X</em> =<em> x</em>|<em>Y</em> =<em> y</em>)</p>

<div class="facsimile" style="width:27.164em" data-crop="79,467,1579,1356,2209" data-label-masks=""><img src="assets/sazba/p079-467-1579.webp" loading="lazy" width="889" height="630" alt=""><span class="transcript">P(X=x|Y=3) P(X=x∩Y=y)   y P(X=x|Y=2) y = 3 x y = 2 x = 3 y = 1 x = 2 x = 1 P(X=x|Y=1)</span></div>

<a class="source-page" id="strana-80" href="assets/BI-PST-Textbook.pdf#page=80">Strana 80</a>

</div>

### 4.1.5 Podmíněná střední hodnota diskrétní náhodné veličiny {#subsubsection-4-1-5}

<p>Podmíněné pravděpodobnosti:</p>

<div class="facsimile" style="width:17.569em" data-crop="80,617,461,1192,552" data-label-masks=""><img src="assets/sazba/p080-617-461.webp" loading="lazy" width="575" height="91" alt=""><span class="transcript">P(X = x|Y = y) = P(X = x ∩Y = y) P(Y = y) .</span></div>

<div class="admonition definition"><p class="admonition-title">Definice 4.12.</p>

<p><em>Podmíněnou střední hodnotu</em> náhodné veličiny<em> X</em> při daném {<em>Y</em> =<em> y</em>} značíme E(<em>X</em>|<em>Y</em> = <em>y</em>) a definujeme ji jako střední hodnotu náhodné veličiny s podmíněnými pravdě&shy;podobnostmi P(<em>X</em> =<em> x</em>|<em>Y</em> =<em> y</em>). Nutným předpokladem je P(<em>Y</em> =<em> y</em>)<em> &gt;</em> 0.</p>

<p>Tato podmíněná střední hodnota je určitou funkcí <em>g</em> hodnoty <em>y</em>:</p>

<div class="facsimile" style="width:33.214em" data-crop="80,361,779,1448,882" data-label-masks=""><img src="assets/sazba/p080-361-779.webp" loading="lazy" width="1087" height="103" alt=""><span class="transcript">P(X = xi ∩Y = y) X X E(X|Y = y) = xi P(X = xi|Y = y) = xi P(Y = y) = g(y). i i</span></div>

</div>

<div class="admonition example"><p class="admonition-title">Příklad – Alice, Bob a sázka na hod kostkou</p>

</div>

<div class="admonition example"><p class="admonition-title">Příklad 4.13</p>

<p>(– podmíněné rozdělení)<strong>.</strong> Alice a Bob sází na výsledek hodu kostkou. Alice sází na sudé (2,4,6), Bob sází na vysoké hodnoty (4,5,6). Padne-li vsazená hodnota, příslušná osoba získá jednu korunu z banku, jinak jednu korunu prohraje. Nechť<em> X</em> je náhodná veličina, značící zisk či ztrátu Alice po jednom kole hry a <em>Y</em> totéž pro Boba. <em>Najděte</em> <em>podmíněné</em> <em>rozdělení</em> <em>X</em> <em>při</em> <em>daném</em> <em>Y</em> =<em> y</em><em>.</em> Sdružené a marginální rozdělení jsme spočítali minule:</p>

<div class="facsimile" style="width:20.319em" data-crop="80,572,1196,1237,1417" data-label-masks=""><img src="assets/sazba/p080-572-1196.webp" loading="lazy" width="665" height="221" alt=""><span class="transcript">y P(X = x ∩Y = y) −1 1 P(X = x) x −1 2/6 1/6 1/2 1 1/6 2/6 1/2 P(Y = y) 1/2 1/2</span></div>

<p>Podmíněné rozdělení získáme vyjádřením pravděpodobností</p>

<div class="facsimile" style="width:17.569em" data-crop="80,617,1489,1192,1580" data-label-masks=""><img src="assets/sazba/p080-617-1489.webp" loading="lazy" width="575" height="91" alt=""><span class="transcript">P(X = x|Y = y) = P(X = x ∩Y = y) P(Y = y) .</span></div>

</div>

<div class="admonition example"><p class="admonition-title">Příklad 4.13</p>

<div class="facsimile" style="width:40.914em" data-crop="80,235,1602,1574,1752" data-label-masks="7,3,129,35 129,3,141,35 141,3,208,35"><img src="assets/sazba/p080-235-1602.webp" loading="lazy" width="1339" height="150" alt=""><span class="transcript">(– podmíněné rozdělení, pokračování). Podmíněné rozdělení získáme vyjádře- ním pravděpodobností P(X = x|Y = y) = P(X = x ∩Y = y) P(Y = y) .</span></div>

<p>Potřebujeme vzít sdružené pravděpodobnosti z tabulky a podělit je marginálními pravděpo&shy;dobnostmi hodnot <em>Y</em> :</p>

<div class="facsimile" style="width:18.792em" data-crop="80,597,1843,1212,2073" data-label-masks=""><img src="assets/sazba/p080-597-1843.webp" loading="lazy" width="615" height="230" alt=""><span class="transcript">y P(X = x|Y = y) −1 1 x −1 2/6 1/2 = 2/3 1/6 1/2 = 1/3 1 1/6 1/2 = 1/3 2/6 1/2 = 2/3</span></div>

<p>Pokud víme, že Bob vyhrál, má Alice pravděpodobnost na výhru 2/3 a na prohru 1/3. Pokud víme, že Bob prohrál, má Alice pravděpodobnost na výhru 1/3 a na prohru 2/3. Výsledek bychom zvládli odvodit i intuitivně. Bob vyhrál, pokud padlo číslo 4, 5 nebo 6. Ve dvou z těchto tří možností Alice taky vyhraje a v jedné prohraje.</p>

<a class="source-page" id="strana-81" href="assets/BI-PST-Textbook.pdf#page=81">Strana 81</a>

</div>

<div class="admonition example"><p class="admonition-title">Příklad – Alice, Bob a sázka na hod kostkou</p>

</div>

<div class="admonition example"><p class="admonition-title">Příklad 4.14</p>

<p>(– podmíněná střední hodnota)<strong>.</strong> <em>Nalezněte</em> <em>podmíněnou</em> <em>střední</em> <em>hodnotu</em> <em>výhry</em> <em>Alice,</em> <em>když</em> <em>známe</em> <em>výhru</em> <em>Boba.</em> <em>Porovnejte</em> <em>ji</em> <em>se</em> <em>situací,</em> <em>kdy</em> <em>o</em> <em>výhře</em> <em>Boba</em> <em>nic</em> <em>nevíme.</em> Podmíněné rozdělení jsme už našli.</p>

<div class="facsimile" style="width:12.497em" data-crop="81,700,533,1109,681" data-label-masks=""><img src="assets/sazba/p081-700-533.webp" loading="lazy" width="409" height="148" alt=""><span class="transcript">y P(X = x|Y = y) −1 1 x −1 2/3 1/3 1 1/3 2/3</span></div>

<p>Podmíněnou střední hodnotu pro jednotlivé případy vyjádříme jako</p>

<div class="facsimile" style="width:14.331em" data-crop="81,670,758,1139,840" data-label-masks=""><img src="assets/sazba/p081-670-758.webp" loading="lazy" width="469" height="82" alt=""><span class="transcript">X E[X|Y = y] = x P(X = x|Y = y). x</span></div>

<p>Tedy</p>

<div class="facsimile" style="width:34.039em" data-crop="81,350,913,1464,1081" data-label-masks=""><img src="assets/sazba/p081-350-913.webp" loading="lazy" width="1114" height="168" alt=""><span class="transcript">E[X|Y = −1] = −1 P(X = −1|Y = −1) + 1 P(X = 1|Y = −1) = −1 · 2/3 + 1 · 1/3 = −1/3, E[X|Y = 1] = −1 P(X = −1|Y = 1) + 1 P(X = 1|Y = 1) = −1 · 1/3 + 1 · 2/3 = 1/3, X x P(X = x) = −1 · 1/2 + 1 · 1/2 = 0. E[X] = x</span></div>

<p>Vidíme, že znalost hodnoty jedné veličiny nám ovlivňuje podmíněnou střední hodnotu druhé.</p>

</div>

## 4.2 Spojité náhodné vektory {#subsection-4-2}

### 4.2.1 Spojité sdružené rozdělení {#subsubsection-4-2-1}

<p><strong>Soubory</strong> <strong>spojitých</strong> <strong>náhodných</strong> <strong>veličin</strong></p>

<p><em>Rozdělení</em> náhodných<em> veličin</em><em> X</em> a<em> Y</em> na stejném pravděpodobnostním prostoru popisujeme pomocí <em>sdružené</em> <em>distribuční</em> <em>funkce</em></p>

<div class="facsimile" style="width:14.636em" data-crop="81,665,1471,1144,1523" data-label-masks=""><img src="assets/sazba/p081-665-1471.webp" loading="lazy" width="479" height="52" alt=""><span class="transcript">FX,Y (x, y) = P(X ≤x ∩Y ≤y).</span></div>

<p>Jsou-li veličiny<em> X</em> a<em> Y</em> <em>spojité</em>, je běžné popisovat jejich rozdělení pomocí<em> sdružené</em> <em>hustoty</em> <em>pravděpodobnosti</em>.</p>

<div class="admonition definition"><p class="admonition-title">Definice 4.15.</p>

<div class="facsimile" style="width:40.914em" data-crop="81,235,1665,1574,1902" data-label-masks="7,3,140,35 140,3,152,35 152,3,229,35"><img src="assets/sazba/p081-235-1665.webp" loading="lazy" width="1339" height="237" alt=""><span class="transcript">Náhodné veličiny X a Y mají sdružené (absolutně) spojité rozdělení, jestliže existuje nezáporná funkce fX,Y : R2 →[0, ∞) taková, že pro každé x, y ∈R platí y Z x Z FX,Y (x, y) = fX,Y (u, v) du dv. −∞ −∞</span></div>

<p>Funkci <em>f</em><sub><em>X,Y</em></sub> v takovém případě nazýváme <em>sdruženou</em> <em>hustotou</em> pravděpodobnosti náhod&shy;ných veličin <em>X, Y</em> resp. náhodného vektoru (<em>X, Y</em> ).</p>

<div class="facsimile" style="width:16.714em" data-crop="81,631,2065,1178,2195" data-label-masks=""><img src="assets/sazba/p081-631-2065.webp" loading="lazy" width="547" height="130" alt=""><span class="transcript">y Z x Z FX,Y (x, y) = fX,Y (u, v) du dv. −∞ −∞</span></div>

<p>Podobně jako v jednorozměrném případě platí:</p>

<a class="source-page" id="strana-82" href="assets/BI-PST-Textbook.pdf#page=82">Strana 82</a>

<p>• V bodech (<em>x, y</em>), kde derivace existuje, platí</p>

<div class="facsimile" style="width:12.192em" data-crop="82,746,407,1145,502" data-label-masks=""><img src="assets/sazba/p082-746-407.webp" loading="lazy" width="399" height="95" alt=""><span class="transcript">fX,Y (x, y) = ∂2FX,Y ∂x∂y (x, y).</span></div>

<p>• <em>Sdružená</em> <em>distribuční</em> <em>funkce</em> je <em>spojitá</em>.</p>

<div class="facsimile" style="width:35.292em" data-crop="82,275,612,1430,924" data-label-masks=""><img src="assets/sazba/p082-275-612.webp" loading="lazy" width="1155" height="312" alt=""><span class="transcript">• Normalizační podmínka ∞ Z ∞ Z fX,Y (x, y)dxdy = 1. −∞ −∞ • Pro všechna x, y ∈R a všechny A, B ∈ B (Borelovské podmnožiny R): P(X = x ∩Y ∈B) = P(X ∈A ∩Y = y) = P(X = x ∩Y = y) = 0.</span></div>

<div class="facsimile" style="width:36.850em" data-crop="82,275,968,1481,1297" data-label-masks=""><img src="assets/sazba/p082-275-968.webp" loading="lazy" width="1206" height="329" alt=""><span class="transcript">d Z b Z • P(a &lt; X ≤b ∩c &lt; Y ≤d) = fX,Y (x, y) dx dy. c a • Pro každou B Borelovskou podmnožinu R2: (tj. každou „ běžnou“ podmnožinu)  = ZZ (X, Y ) ∈B fX,Y (x, y) d (x, y). P B</span></div>

</div>

<p><strong>Spojité</strong> <strong>sdružené</strong> <strong>rozdělení</strong> <strong>–</strong> <strong>vizualizace</strong></p>

<div class="facsimile" style="width:35.689em" data-crop="82,231,1415,1399,1765" data-label-masks=""><img src="assets/sazba/p082-231-1415.webp" loading="lazy" width="1168" height="350" alt=""><span class="transcript">Sdruˇzen´a hustota Sdruˇzen´a distribuˇcn´ı funkce 1 FX,Y fX,Y 0.2 0.5 2 0 2 0 0 0 −2 0 2 −2 −2 0 2 −2 x y x y</span></div>

<div class="facsimile" style="width:34.406em" data-crop="82,388,1807,1514,1956" data-label-masks=""><img src="assets/sazba/p082-388-1807.webp" loading="lazy" width="1126" height="149" alt=""><span class="transcript">fX,Y (x, y) = 1 πe−x2 2 −2y2 y Z x Z 1 πe−u2 2 −2v2 du dv FX,Y (x, y) = −∞ −∞</span></div>

### 4.2.2 Spojité marginální rozdělení {#subsubsection-4-2-2}

<p>Pro určení <em>marginálních</em> rozdělení veličin <em>X</em> a <em>Y</em> ze sdružené hustoty lze použít vztah analo&shy;gický diskrétnímu rozdělení:</p>

<div class="facsimile" style="width:16.775em" data-crop="82,630,2170,1179,2259" data-label-masks=""><img src="assets/sazba/p082-630-2170.webp" loading="lazy" width="549" height="89" alt=""><span class="transcript">X P(X = x ∩Y = yj). P(X = x) = all yj</span></div>

<a class="source-page" id="strana-83" href="assets/BI-PST-Textbook.pdf#page=83">Strana 83</a>

<div class="admonition theorem"><p class="admonition-title">Věta 4.16.</p>

<p><em>Nechť</em> <em>náhodné</em> <em>veličiny</em> <em>X</em> <em>a</em> <em>Y</em> <em>mají</em> <em>sdružené</em> <em>spojité</em> <em>rozdělení</em> <em>s</em> <em>hustotou</em> <em>f</em><sub><em>X,Y</em></sub><sub><em> .</em></sub> <em>Náhodné</em> <em>veličiny</em> <em>X</em> <em>a</em> <em>Y</em> <em>jsou</em> <em>potom</em> <em>také</em> <em>spojité</em> <em>s</em> marginálními hustotami</p>

<div class="facsimile" style="width:25.025em" data-crop="83,495,442,1314,570" data-label-masks=""><img src="assets/sazba/p083-495-442.webp" loading="lazy" width="819" height="128" alt=""><span class="transcript">∞ Z ∞ Z fX(x) = fX,Y (x, y) dy, fY (y) = fX,Y (x, y) dx −∞ −∞</span></div>

</div>

<details class="proof"><summary>Důkaz.</summary>

<div class="facsimile" style="width:40.914em" data-crop="83,235,653,1574,894" data-label-masks=""><img src="assets/sazba/p083-235-653.webp" loading="lazy" width="1339" height="241" alt=""><span class="transcript">∞ Z x Z   FX(x) = P(X ≤x) = P(X ≤x ∩Y ∈R) = du. fX,Y (u, v) dv  −∞ −∞ R x Hustota fX je dle definice jakákoliv nezáporná funkce taková, že FX(x) = −∞fX(u) du. Výraz v závorce je tedy hustota fX. Druhou část tvrzení pro fY dokážeme analogicky.</span></div>

</details>

### 4.2.3 Nezávislost spojitých náhodných veličin {#subsubsection-4-2-3}

<p>Nezávislost spojitých náhodných veličin ověřujeme pomocí hustot.</p>

<div class="admonition theorem"><p class="admonition-title">Věta 4.17.</p>

<div class="facsimile" style="width:40.914em" data-crop="83,235,1075,1574,1394" data-label-masks="8,2,85,35 85,2,102,35 102,2,180,35"><img src="assets/sazba/p083-235-1075.webp" loading="lazy" width="1339" height="319" alt=""><span class="transcript">Spojité náhodné veličiny X a Y jsou nezávislé právě tehdy, když pro všechna x, y ∈R platí rovnost fX,Y (x, y) = fX(x) · fY (y). Náhodné veličiny X1, . . . , Xn jsou nezávislé právě tehdy, když pro každé x ∈Rn platí n Y fX(x) = fXi(xi). i=1</span></div>

</div>

<details class="proof"><summary>Důkaz.</summary>

<div class="facsimile" style="width:40.914em" data-crop="83,235,1418,1574,1647" data-label-masks="8,2,105,35"><img src="assets/sazba/p083-235-1418.webp" loading="lazy" width="1339" height="229" alt=""><span class="transcript">Jsou-li X a Y nezávislé, platí FX,Y (x, y) = FX(x)FY (y). Derivováním obou stran podle x i y získáme rovnost hustot. Opačnou implikaci získáme naopak integrováním obou stran rovnosti pro hustoty.</span></div>

</details>

<p>Při zkoumání nezávislosti spojitých náhodných veličin <em>X</em> a <em>Y</em> můžeme s výhodou použít následujícího zjednodušení:</p>

<p><em>Poznámka</em> 4.18<em>.</em> Jestliže se nám povede <em>rozložit</em> <em>f</em><sub><em>X,Y</em></sub> do tvaru</p>

<div class="facsimile" style="width:40.914em" data-crop="83,235,1846,1574,2255" data-label-masks=""><img src="assets/sazba/p083-235-1846.webp" loading="lazy" width="1339" height="409" alt=""><span class="transcript">fX,Y (x, y) = g(x) · h(y), ∀x, y ∈R, kde g(x) a h(y) jsou nezáporné funkce, pak veličiny X a Y jsou nezávislé. Uvědomme si, že ale funkce g(x) nemusí být přímo hustotou fX(x) a funkce h(y) hustotou fY (y), mohou se od nich lišit multiplikativní konstantou. Tedy v případě, že najdeme rozklad fX,Y (x, y) = g(x) · h(y), pak víme, že náhodné veličiny X a Y jsou nezávislé a jejich hustoty mají tvar fX(x) = k·g(x) a fY (y) = 1 kh(y), kde konstantu k je třeba určit z normalizační podmínky. ✓Důkaz proveďte sami dosazením do vztahu pro výpočet marginálních hustot. Toto tvrzení můžeme formulovat i pro nezávislost více náhodných veličin X1, . . . , Xn.</span></div>

<a class="source-page" id="strana-84" href="assets/BI-PST-Textbook.pdf#page=84">Strana 84</a>

<div class="admonition example"><p class="admonition-title">Příklad – marginální rozdělení a nezávislost</p>

</div>

<div class="admonition example"><p class="admonition-title">Příklad 4.19.</p>

<p>Nechť náhodné veličiny <em>X</em> a <em>Y</em> mají sdruženou hustotu</p>

<div class="facsimile" style="width:26.492em" data-crop="84,471,467,1338,525" data-label-masks=""><img src="assets/sazba/p084-471-467.webp" loading="lazy" width="867" height="58" alt=""><span class="transcript">fX,Y (x, y) = ye−2x pro x ∈[0, ∞) a y ∈[0, 2], 0 jinak.</span></div>

<p><em>Jsou</em> <em>veličiny</em> <em>X</em> <em>a</em> <em>Y</em> <em>nezávislé?</em> Marginální hustoty:</p>

<div class="facsimile" style="width:32.542em" data-crop="84,372,655,1437,918" data-label-masks=""><img src="assets/sazba/p084-372-655.webp" loading="lazy" width="1065" height="263" alt=""><span class="transcript">2 Z 2 Z #2 &quot; y2 4 2 −0  0 ye−2xdy = e−2x 0 ydy = e−2x 0 = e−2x = 2e−2x. fX(x) = 2 ∞ Z ∞ Z #∞ &quot; e−2x = y 0 −1 −2   0 ye−2xdx = y 0 e−2xdx = y 0 = y fY (y) = 2. −2</span></div>

<p>Ověření nezávislosti:</p>

<div class="facsimile" style="width:31.411em" data-crop="84,286,966,1314,1086" data-label-masks=""><img src="assets/sazba/p084-286-966.webp" loading="lazy" width="1028" height="120" alt=""><span class="transcript">ye−2x = fX,Y (x, y) = fX(x) · fY (y) = 2e−2x · y 2 = ye−2x. Ano, jsou nezávislé.</span></div>

</div>

### 4.2.4 Spojité podmíněné rozdělení {#subsubsection-4-2-4}

<p>V případě<em> spojitých</em> náhodných veličin<em> X</em> a<em> Y</em> <em>není</em> <em>možné</em> <em>podmiňovat</em> jevem {<em>Y</em> =<em> y</em>}, protože P(<em>Y</em> =<em> y</em>) = 0. Definici proto zavedeme pomocí zmenšujícího se okolí bodu <em>y</em>. Připomenutí: Hustota náhodné veličiny je derivací její distribuční funkce:</p>

<div class="facsimile" style="width:20.686em" data-crop="84,566,1333,1243,1424" data-label-masks=""><img src="assets/sazba/p084-566-1333.webp" loading="lazy" width="677" height="91" alt=""><span class="transcript">FY (y + ∆y) −FY (y) fY (y) = F ′ Y (y) = lim ∆y→0+ ∆y .</span></div>

<p>Proto pro malé ∆<em>y</em> <em>&gt;</em> 0</p>

<div class="facsimile" style="width:14.972em" data-crop="84,658,1508,1148,1760" data-label-masks=""><img src="assets/sazba/p084-658-1508.webp" loading="lazy" width="490" height="252" alt=""><span class="transcript">fY (y) ≈FY (y + ∆y) −FY (y) ∆y fY (y) ∆y ≈FY (y + ∆y) −FY (y) fY (y) ∆y ≈P(y ≤Y ≤y + ∆y) R y+∆y fY (y) ∆y ≈ y fY (v) dv.</span></div>

<p>Obecně</p>

<div class="facsimile" style="width:11.397em" data-crop="84,718,1830,1091,1902" data-label-masks=""><img src="assets/sazba/p084-718-1830.webp" loading="lazy" width="373" height="72" alt=""><span class="transcript">R y+∆y g(y) ∆y ≈ y g(v) dv,</span></div>

<p>tedy i pro každé <em>u</em>:</p>

<div class="facsimile" style="width:16.469em" data-crop="84,635,1973,1174,2044" data-label-masks=""><img src="assets/sazba/p084-635-1973.webp" loading="lazy" width="539" height="71" alt=""><span class="transcript">R y+∆y fX,Y (u, y) ∆y ≈ y fX,Y (u, v) dv.</span></div>

<p>Použijeme:</p>

<div class="facsimile" style="width:16.469em" data-crop="84,635,2115,1174,2246" data-label-masks=""><img src="assets/sazba/p084-635-2115.webp" loading="lazy" width="539" height="131" alt=""><span class="transcript">R y+∆y fX,Y (u, y) ∆y ≈ y fX,Y (u, v) dv, R y+∆y fY (y) ∆y ≈ y fY (v) dv.</span></div>

<a class="source-page" id="strana-85" href="assets/BI-PST-Textbook.pdf#page=85">Strana 85</a>

<p>Motivace pro podmíněnou hustotu: Když <em>f</em><sub><em>Y</em></sub><sub> (</sub><em>y</em>)<em> &gt;</em> 0, pro malé ∆<em>y</em> <em>&gt;</em> 0 dostaneme</p>

<div class="facsimile" style="width:38.928em" data-crop="85,270,410,1544,738" data-label-masks=""><img src="assets/sazba/p085-270-410.webp" loading="lazy" width="1274" height="328" alt=""><span class="transcript">P(X ≤x|y ≤Y ≤y + ∆y) = P(X ≤x ∩y ≤Y ≤y + ∆y) P(y ≤Y ≤y + ∆y) = R x R y+∆y R x y fX,Y (u, v) dv du R y+∆y −∞fX,Y (u, y) ∆y du −∞ ≈ = fY (y) ∆y = y fY (v) dv x Z fX,Y (u, y) fY (y) du. = −∞</span></div>

<p>Po provedení limity ∆<em>y</em> → 0 intuitivně dostaneme vzorec pro podmíněnou distribuční funkci a tím i pro podmíněnou hustotu</p>

<div class="facsimile" style="width:16.714em" data-crop="85,631,854,1178,982" data-label-masks=""><img src="assets/sazba/p085-631-854.webp" loading="lazy" width="547" height="128" alt=""><span class="transcript">x Z fX,Y (u, y) P(X ≤x|Y = y) = fY (y) du. −∞</span></div>

<p>Jedná se o značení a ne o podmíněnou pravděpodobnost, protože P(<em>Y</em> =<em> y</em>) = 0.</p>

<div class="admonition definition"><p class="admonition-title">Definice 4.20.</p>

<div class="facsimile" style="width:40.914em" data-crop="85,235,1068,1574,1257" data-label-masks="7,3,140,36 140,3,153,36 153,3,230,36"><img src="assets/sazba/p085-235-1068.webp" loading="lazy" width="1339" height="189" alt=""><span class="transcript">Podmíněnou distribuční funkci veličiny X dáno (za podmínky) Y = y zavá- díme vztahem x Z fX,Y (u, y) FX|Y (x|y) = fY (y) du, −∞</span></div>

<p>pro všechna <em>y</em> taková, že <em>f</em><sub><em>Y</em></sub><sub> (</sub><em>y</em>)<em> &gt;</em> 0. Značíme ji též P(<em>X</em> ≤ <em>x</em>|<em>Y</em> =<em> y</em>) =<em> F</em><sub><em>X</em></sub><sub>|</sub><sub><em>Y</em></sub><sub> (</sub><em>x</em>|<em>y</em>).</p>

<p>Připomeneme: Jedná se o značení a ne o podmíněnou pravděpodobnost, protože P(<em>Y</em> = <em>y</em>) = 0.</p>

<p>Pomocí podmíněné distribuční funkce definujeme i podmíněnou hustotu:</p>

</div>

<div class="admonition definition"><p class="admonition-title">Definice 4.21.</p>

<p><em>Podmíněná</em> <em>hustota</em> <em>X</em> dáno (za podmínky) <em>Y</em> =<em> y</em> je určena vztahem</p>

<div class="facsimile" style="width:10.908em" data-crop="85,726,1538,1083,1633" data-label-masks=""><img src="assets/sazba/p085-726-1538.webp" loading="lazy" width="357" height="95" alt=""><span class="transcript">fX|Y (x|y) = fX,Y (x, y) fY (y) ,</span></div>

<p>pro všechna <em>y</em> taková, že <em>f</em><sub><em>Y</em></sub><sub> (</sub><em>y</em>)<em> &gt;</em> 0.</p>

</div>

### 4.2.5 Podmíněná střední hodnota spojité náhodné veličiny {#subsubsection-4-2-5}

<p>Analogicky jako u diskrétních náhodných veličin definujeme <em>podmíněnou</em> <em>střední</em> <em>hodnotu</em> pro spojité náhodné veličiny:</p>

<div class="admonition definition"><p class="admonition-title">Definice 4.22.</p>

<p>Nechť <em>f</em><sub><em>Y</em></sub><sub> (</sub><em>y</em>) <em>&gt;</em> 0. Střední hodnotu náhodné veličiny s hustotou <em>f</em><sub><em>X</em></sub><sub>|</sub><sub><em>Y</em></sub><sub> (</sub><em>x</em>|<em>y</em>) nazýváme <em>podmíněnou</em> <em>střední</em> <em>hodnotou</em> <em>X</em> dáno {<em>Y</em> =<em> y</em>} a značíme E(<em>X</em>|<em>Y</em> =<em> y</em>).</p>

<p>Podmíněnou střední hodnotu pro danou hodnotu <em>y</em> spočítáme jako</p>

<div class="facsimile" style="width:27.836em" data-crop="85,449,2062,1360,2190" data-label-masks=""><img src="assets/sazba/p085-449-2062.webp" loading="lazy" width="911" height="128" alt=""><span class="transcript">∞ Z ∞ Z x fX,Y (x, y) E(X|Y = y) = x fX|Y (x|y) dx = fY (y) dx = g(y), −∞ −∞</span></div>

<p>tedy se jedná o určitou funkci hodnoty <em>y</em>.</p>

<a class="source-page" id="strana-86" href="assets/BI-PST-Textbook.pdf#page=86">Strana 86</a>

</div>

## 4.3 Funkce náhodného vektoru {#subsection-4-3}

<p>Obdobné vztahy jako pro funkci jedné náhodné veličiny platí i pro funkce více náhodných veličin. Mějme</p>

<div class="facsimile" style="width:12.803em" data-crop="86,695,490,1114,539" data-label-masks=""><img src="assets/sazba/p086-695-490.webp" loading="lazy" width="419" height="49" alt=""><span class="transcript">Y = h(X1, . . . , Xn) = h(X).</span></div>

<p>• Když mají veličiny<em> X</em><sub>1</sub><em>, . . . , X</em><sub><em>n</em></sub><sub><em> sdružené diskrétní</em></sub> rozdělení s pravděpodobnostmi hodnot P(<strong><em>X</em></strong> =<strong><em> x</em></strong>), pak pro distribuční funkci <em>Y</em> platí vztah</p>

<div class="facsimile" style="width:33.031em" data-crop="86,405,692,1486,785" data-label-masks=""><img src="assets/sazba/p086-405-692.webp" loading="lazy" width="1081" height="93" alt=""><span class="transcript">X X P(X1 = x1 ∩. . . ∩Xn = xn) = FY (y) = P(Y ≤y) = P(X = x). {x∈Rn: h(x)≤y} h(x1,...,xn)≤y</span></div>

<p>• Když veličiny <em>X</em><sub>1</sub><em>, . . . , X</em><sub><em>n</em></sub> mají <em>sdružené</em> <em>spojité</em> rozdělení s hustotou <em>f</em><sub><strong><em>X</em></strong></sub>(<strong><em>x</em></strong>), pak</p>

<div class="facsimile" style="width:22.947em" data-crop="86,570,903,1321,1018" data-label-masks=""><img src="assets/sazba/p086-570-903.webp" loading="lazy" width="751" height="115" alt=""><span class="transcript">Z · · · Z FY (y) = P(Y ≤y) = fX(x) dx1· · · dxn. {x∈Rn: h(x)≤y}</span></div>

<p>Ve spojitém případě funkce <em>h</em> musí být měřitelná, aby <em>Y</em> byla náhodná veličina.</p>

### 4.3.1 Součet náhodných veličin {#subsubsection-4-3-1}

<p>Speciálním případem funkce více náhodných veličin je jejich součet</p>

<div class="facsimile" style="width:20.319em" data-crop="86,572,1286,1237,1337" data-label-masks=""><img src="assets/sazba/p086-572-1286.webp" loading="lazy" width="665" height="51" alt=""><span class="transcript">Z = h(X) = h(X1, . . . , Xn) = X1 + · · · + Xn.</span></div>

<p>Uvažujme pro jednoduchost součet dvou náhodných veličin:</p>

<p>• Když náhodné veličiny <em>X</em> a <em>Y</em> jsou <em>diskrétní</em> a <em>nezávislé</em>, pak pro <em>Z</em> =<em> X</em> +<em> Y</em> platí</p>

<div class="facsimile" style="width:28.569em" data-crop="86,478,1519,1413,1602" data-label-masks=""><img src="assets/sazba/p086-478-1519.webp" loading="lazy" width="935" height="83" alt=""><span class="transcript">X P(X = x) · P(Y = z −x) (diskrétní konvoluce). P(Z = z) = x</span></div>

<p>Poznámka: P(<em>X</em> =<em> x</em>) · P(<em>Y</em> =<em> z</em> − <em>x</em>)<em> &gt;</em> 0 jen pro konečně či spočetně mnoho <em>x</em>.</p>

<p>• Když jsou náhodné veličiny <em>X</em> a <em>Y</em> <em>spojité</em> a <em>nezávislé</em>, pak pro <em>Z</em> =<em> X</em> +<em> Y</em> platí</p>

<div class="facsimile" style="width:24.353em" data-crop="86,547,1772,1344,1900" data-label-masks=""><img src="assets/sazba/p086-547-1772.webp" loading="lazy" width="797" height="128" alt=""><span class="transcript">∞ Z fX(x)fY (z −x) dx (konvoluce fX a fY ). fZ(z) = −∞</span></div>

<p><strong>Součet</strong> <strong>náhodných</strong> <strong>veličin</strong> <strong>–</strong> <strong>odvození</strong></p>

<p>Vztah pro součet diskrétních nezávislých náhodných veličin <em>X</em> a <em>Y</em> odvodíme snadno:</p>

<div class="facsimile" style="width:29.119em" data-crop="86,428,2064,1381,2246" data-label-masks=""><img src="assets/sazba/p086-428-2064.webp" loading="lazy" width="953" height="182" alt=""><span class="transcript">X P(X = xk ∩Y = yj) P(Z = z) = P(X + Y = z) = {(xk,yj): xk+yj=z} X P(X = xk) P(Y = z −xk). = all xk</span></div>

<a class="source-page" id="strana-87" href="assets/BI-PST-Textbook.pdf#page=87">Strana 87</a>

<p>Odvození vztahu pro součet spojitých nezávislých náhodných veličin <em>X</em> a <em>Y</em> :</p>

<div class="facsimile" style="width:40.914em" data-crop="87,235,390,1574,859" data-label-masks=""><img src="assets/sazba/p087-235-390.webp" loading="lazy" width="1339" height="469" alt=""><span class="transcript">ZZ FZ(z) = P(X + Y ≤z) = fX,Y (x, y) d (x, y) {(x,y): x+y≤z} ∞ Z z−x Z ∞ Z z Z     y=u−x = fX,Y (x, u −x) du dx dx fX,Y (x, y) dy =   −∞ −∞ −∞ −∞ ∞ Z ∞ Z z Z z Z     fX(x)fY (u −x) dx fX,Y (x, u −x) dx du. du = =   −∞ −∞ −∞ −∞ R z Hustota fZ je jakákoliv nezáporná funkce taková, že FZ(z) = −∞fZ(u) du. Výraz v závorce je tedy hustota veličiny Z, čili fZ(z) = R ∞ −∞fX(x)fY (z −x) dx.</span></div>

<p><strong>Součet</strong> <strong>náhodných</strong> <strong>veličin</strong> <strong>–</strong> <strong>normální</strong> <strong>rozdělení</strong></p>

<div class="admonition example"><p class="admonition-title">Příklad 4.23</p>

<p>(– součet normálních rozdělení)<strong>.</strong> Mějme nezávislé náhodné veličiny <em>X</em> a <em>Y</em> , obě s normálním rozdělením N(<em>µ,</em> 1). Hledáme rozdělení veličiny <em>Z</em> =<em> X</em> +<em> Y</em> . Hustoty <em>X</em> a <em>Y</em> odpovídají normálnímu rozdělení s rozptylem <em>σ</em><sup>2</sup> = 1:</p>

<div class="facsimile" style="width:25.819em" data-crop="87,482,1081,1327,1174" data-label-masks=""><img src="assets/sazba/p087-482-1081.webp" loading="lazy" width="845" height="93" alt=""><span class="transcript">fX(x) = 1 √ 2 , fY (y) = 1 √ 2πe−(x−µ)2 2πe−(y−µ)2 2 x, y ∈R.</span></div>

<p>Hustotu součtu získáme z předchozího:</p>

<div class="facsimile" style="width:29.975em" data-crop="87,414,1228,1395,1480" data-label-masks=""><img src="assets/sazba/p087-414-1228.webp" loading="lazy" width="981" height="252" alt=""><span class="transcript">∞ Z ∞ Z 2 1 √ 1 √ 2πe−(x−µ)2 2πe−(z−x−µ)2 fX(x)fY (z −x)dx = 2 dx fZ(z) = −∞ −∞ ∞ Z 1 2πe−1 2((x−µ)2+(z−x−µ)2)dx. = −∞</span></div>

</div>

<p><strong>Součet</strong> <strong>náhodných</strong> <strong>veličin</strong> <strong>–</strong> <strong>normální</strong> <strong>rozdělení</strong></p>

<div class="admonition example"><p class="admonition-title">Příklad 4.23</p>

<p>(– součet normálních rozdělení, pokračování)<strong>.</strong> Výraz v exponentu upravíme na</p>

<div class="facsimile" style="width:30.586em" data-crop="87,404,1609,1405,1748" data-label-masks=""><img src="assets/sazba/p087-404-1609.webp" loading="lazy" width="1001" height="139" alt=""><span class="transcript">(x −µ)2 + (z −x −µ)2 = x2 −2µx + µ2 + z2 + x2 + µ2 −2zx −2µz + 2µx x −z + 1 2 2 (z −2µ)2 .  = 2 2</span></div>

<p>Výraz pod integrálem se tak dá rozdělit na dvě multiplikativní části, z nichž jedna nezávisí na <em>x</em> a druhá se vyintegruje na jedničku:</p>

<div class="facsimile" style="width:20.747em" data-crop="87,565,1834,1244,2160" data-label-masks=""><img src="assets/sazba/p087-565-1834.webp" loading="lazy" width="679" height="326" alt=""><span class="transcript">∞ Z 1 2π e−2(x−z/2)2 2 e−(z−2µ)2 fZ(z) = 2·2 dx −∞ ∞ Z = 1 √ 1 p 2π(1/2) e−(x−z/2)2 2π2e−(z−2µ)2 2·(1/2) dx 2·2 −∞ = 1 √ 2π2e−(z−2µ)2 2·2 .</span></div>

<p>Tedy<em> Z</em> =<em> X</em> +<em>Y</em> má normální rozdělení N(2<em>µ,</em> 2). Obecně lze ukázat, že součet<em> n</em> nezávislých náhodných veličin N(<em>µ, σ</em><sup>2</sup>) má normální rozdělení N(<em>nµ, nσ</em><sup>2</sup>).</p>

<a class="source-page" id="strana-88" href="assets/BI-PST-Textbook.pdf#page=88">Strana 88</a>

</div>

<div class="admonition example"><p class="admonition-title">Příklad 4.24.</p>

<p>Mějme nezávislé náhodné veličiny <em>X</em> a <em>Y</em> s Poissonovým rozdělením s para&shy;metry <em>λ</em> a <em>µ</em>. Najděte rozdělení veličiny <em>Z</em> =<em> X</em> +<em> Y</em> .</p>

<div class="facsimile" style="width:25.147em" data-crop="88,490,437,1313,533" data-label-masks=""><img src="assets/sazba/p088-490-437.webp" loading="lazy" width="823" height="96" alt=""><span class="transcript">P(X = j) = e−λ λj j! , P(Y = l) = e−µ µl l! , j, l = 0, 1, . . .</span></div>

<p>Z předchozího víme, že pro <em>k</em> = 0<em>,</em> 1<em>, . . .</em> :</p>

<div class="facsimile" style="width:36.514em" data-crop="88,286,643,1481,1051" data-label-masks=""><img src="assets/sazba/p088-286-643.webp" loading="lazy" width="1195" height="408" alt=""><span class="transcript">k X X P(X = j) P(Y = k −j) P(Z = k) = 0: j+l=k} P(X = j) P(Y = l) = j=0 {(j,l)∈N2 k X k X j! e−µ µk−j e−λ λj k! j!(k −j)!λjµk−j (k −j)! = e−(λ+µ) 1 = k! j=0 j=0 = (λ + µ)k k! e−(λ+µ) . . . Poissonovo rozdělení s parametrem λ + µ. ✓Snadněji lze odvodit pomocí vytvořujících funkcí náhodných veličin.</span></div>

</div>

### 4.3.2 Součet náhodných veličin – momentová vytvořující funkce {#subsubsection-4-3-2}

<p>Připomeňme dříve zavedenou momentovou vytvořující funkci, kterou lze využít k výpočtu momentů náhodné veličiny. <em>Sčítání</em> <em>nezávislých</em> <em>náhodných</em> <em>veličin</em> <em>odpovídá</em> <em>násobení</em> <em>jejich</em> <em>vytvořujících</em> <em>funkcí</em>. Pro <em>Z</em> =<em> X</em> +<em> Y</em> máme:</p>

<div class="facsimile" style="width:19.617em" data-crop="88,551,1288,1193,1419" data-label-masks=""><img src="assets/sazba/p088-551-1288.webp" loading="lazy" width="642" height="131" alt=""><span class="transcript">MZ(s) = E(esZ) = E(es(X+Y )) = E(esXesY ) = E(esX) E(esY ) = MX(s)MY (s).</span></div>

<p>Využili jsme toho, že pro nezávislé náhodné veličiny je střední hodnota součinu rovna součinu středních hodnot, což bude dokázáno později. Obecně pro nezávislý soubor náhodných veličin <em>X</em><sub>1</sub><em>, . . . , X</em><sub><em>n</em></sub> platí:</p>

<div class="facsimile" style="width:24.108em" data-crop="88,510,1574,1299,1625" data-label-masks=""><img src="assets/sazba/p088-510-1574.webp" loading="lazy" width="789" height="51" alt=""><span class="transcript">Z = X1 + · · · + Xn =⇒MZ(s) = MX1(s) · · · MXn(s).</span></div>

<div class="admonition example"><p class="admonition-title">Příklad 4.25.</p>

<div class="facsimile" style="width:40.914em" data-crop="88,235,1667,1574,1933" data-label-masks="8,3,129,35 129,3,142,35 142,3,219,35"><img src="assets/sazba/p088-235-1667.webp" loading="lazy" width="1339" height="266" alt=""><span class="transcript">Nechť X1, . . . , Xn jsou nezávislé Bernoulliho náhodné veličiny s parametrem p. Pak MXi(s) = (1 −p)e0s + pe1s = 1 −p + pes, i = 1, . . . , n. Náhodná veličina Z = X1 + · · · + Xn má binomické rozdělení s parametry n a p. Její vytvořující funkce je 1 −p + pesn. MZ(s) =</span></div>

</div>

<div class="admonition example"><p class="admonition-title">Příklad 4.26.</p>

<p>Nechť <em>X</em> a <em>Y</em> jsou nezávislé náhodné veličiny s<em> Poissonovým</em> rozdělením s pa&shy;rametry <em>λ</em> a <em>µ</em> a nechť <em>Z</em> =<em> X</em> +<em> Y</em> . <em>M</em><sub><em>X</em></sub>(<em>s</em>) pro Poissonovo rozdělení jsme spočetli dříve.</p>

<div class="facsimile" style="width:31.411em" data-crop="88,286,2028,1314,2119" data-label-masks=""><img src="assets/sazba/p088-286-2028.webp" loading="lazy" width="1028" height="91" alt=""><span class="transcript">Pak MZ(s) = MX(s)MY (s) = eλ(es−1)eµ(es−1) = e(λ+µ)(es−1).</span></div>

<p>Toto je momentová vytvořující funkce Poissonova rozdělení s parametrem <em>λ</em> +<em> µ</em>. Momen&shy;tová vytvořující funkce jednoznačně určuje pravděpodobnosti hodnot (nebo hustotu u spojité veličiny).</p>

<a class="source-page" id="strana-89" href="assets/BI-PST-Textbook.pdf#page=89">Strana 89</a>

<p><em>Z</em> <em>je</em> <em>proto</em> <em>náhodná</em> <em>veličina</em> <em>s</em> <em>Poissonovým</em> <em>rozdělením</em> <em>s</em> <em>parametrem</em> <em>λ</em> +<em> µ</em>:</p>

<div class="facsimile" style="width:13.292em" data-crop="89,687,404,1122,499" data-label-masks=""><img src="assets/sazba/p089-687-404.webp" loading="lazy" width="435" height="95" alt=""><span class="transcript">P(Z = k) = (λ + µ)k k! e−(λ+µ).</span></div>

<p><em>Porovnejte</em> <em>s</em> <em>obtížností</em> <em>přímého</em> <em>výpočtu.</em></p>

</div>

### 4.3.3 Střední hodnota funkce náhodných veličin {#subsubsection-4-3-3}

<p>Střední hodnotu E<em> h</em>(<em>X, Y</em> ) reálné funkce <em>h</em> náhodných veličin <em>X</em> a <em>Y</em> můžeme podobně jako u funkce jedné náhodné veličiny spočíst bez určování rozdělení veličiny <em>h</em>(<em>X, Y</em> ).</p>

<p>• Pro diskrétní náhodné veličiny <em>X</em> a <em>Y</em> platí</p>

<div class="facsimile" style="width:20.503em" data-crop="89,610,816,1281,901" data-label-masks=""><img src="assets/sazba/p089-610-816.webp" loading="lazy" width="671" height="85" alt=""><span class="transcript">X h(xi, yj) P(X = xi ∩Y = yj), E h(X, Y ) = i,j</span></div>

<p>pokud řada absolutně konverguje.</p>

<p>• Pro spojité náhodné veličiny <em>X</em> a <em>Y</em> platí</p>

<div class="facsimile" style="width:19.464em" data-crop="89,627,1039,1264,1168" data-label-masks=""><img src="assets/sazba/p089-627-1039.webp" loading="lazy" width="637" height="129" alt=""><span class="transcript">∞ Z ∞ Z E h(X, Y ) = h(x, y) fX,Y (x, y) dx dy, −∞ −∞</span></div>

<p>pokud integrál absolutně konverguje.</p>

### 4.3.4 Střední hodnota součtu náhodných veličin {#subsubsection-4-3-4}

<p>Nyní můžeme dokázat linearitu střední hodnoty:</p>

<div class="admonition theorem"><p class="admonition-title">Věta 4.27</p>

<div class="facsimile" style="width:40.700em" data-crop="89,235,1422,1567,1550" data-label-masks="7,7,85,40 85,7,101,40 101,7,168,40"><img src="assets/sazba/p089-235-1422.webp" loading="lazy" width="1332" height="128" alt=""><span class="transcript">(– linearita střední hodnoty). Pro všechny a, b ∈R a náhodné veličiny X a Y platí E(aX + bY ) = a E X + b E Y.</span></div>

<p>Důsledek:</p>

<p>• E(<em>aX</em> +<em> b</em>) =<em> a</em> E<em> X</em> +<em> b</em>, což jsme dokázali samostatně již dříve.</p>

<p><em>Tato</em> <em>vlastnost</em> <em>často</em> <em>výrazně</em> <em>zjednodušuje</em> <em>výpočty.</em></p>

</div>

<details class="proof"><summary>Důkaz.</summary>

<div class="facsimile" style="width:40.944em" data-crop="89,235,1794,1575,2243" data-label-masks="7,2,105,35"><img src="assets/sazba/p089-235-1794.webp" loading="lazy" width="1340" height="449" alt=""><span class="transcript">Rozepsáním střední hodnoty funkce a výpočtem marginálních rozdělení plyne pro diskrétní X a Y : X (axi + byj) P(X = xi ∩Y = yj) E(aX + bY ) = i,j X X axi P(X = xi ∩Y = yj) + byj P(X = xi ∩Y = yj) = i,j i,j X X X X P(X = xi ∩Y = yj) + b P(X = xi ∩Y = yj) = a xi yj i j j i X X = a xi P(X = xi) + b yj P(Y = yj) = a E X + b E Y. i j</span></div>

<a class="source-page" id="strana-90" href="assets/BI-PST-Textbook.pdf#page=90">Strana 90</a>

<p>Pro spojité <em>X</em> a <em>Y</em> je důkaz analogický:</p>

<div class="facsimile" style="width:40.822em" data-crop="90,237,445,1573,877" data-label-masks=""><img src="assets/sazba/p090-237-445.webp" loading="lazy" width="1336" height="432" alt=""><span class="transcript">∞ Z ∞ Z ∞ Z ∞ Z E(aX + bY ) = (ax + by)fX,Y (x, y) dx dy = axfX,Y (x, y) dx dy+ −∞ −∞ −∞ −∞ ∞ Z ∞ Z ∞ Z ∞ Z ∞ Z ∞ Z     dy bfX,Y (x, y) dx dx + b y fX,Y (x, y) dy byfX,Y (x, y) dx dy = a x +   −∞ −∞ −∞ −∞ −∞ −∞ ∞ Z ∞ Z = a xfX(x) dx + b yfY (y) dy = a E X + b E Y. −∞ −∞</span></div>

</details>

## 4.4 Kovariance a korelace {#subsection-4-4}

<p>Míru <em>vzájemné</em> <em>lineární</em> <em>závislosti</em> náhodných veličin <em>X</em> a <em>Y</em> můžeme popsat pomocí korelač&shy;ního koeficientu. Obecnou nelineární závislost pak popíšeme pomocí entropie v magisterském studiu.</p>

<div class="admonition definition"><p class="admonition-title">Definice 4.28.</p>

<p>Nechť <em>X</em> a <em>Y</em> jsou náhodné veličiny s konečnými druhými momenty. Pak definujeme <em>kovarianci</em> náhodných veličin <em>X</em> a <em>Y</em> vztahem</p>

<div class="facsimile" style="width:16.775em" data-crop="90,630,1265,1179,1311" data-label-masks=""><img src="assets/sazba/p090-630-1265.webp" loading="lazy" width="549" height="46" alt=""><span class="transcript">cov(X, Y ) = E[(X −E X)(Y −E Y )].</span></div>

<p>Pokud mají <em>X</em> a <em>Y</em> kladné rozptyly, definujeme <em>korelační</em> <em>koeficient</em> jako</p>

<div class="facsimile" style="width:36.025em" data-crop="90,275,1409,1454,1597" data-label-masks=""><img src="assets/sazba/p090-275-1409.webp" loading="lazy" width="1179" height="188" alt=""><span class="transcript">= cov(X, Y ) √ ρ(X, Y ) = cov(X, Y ) √ . σX σY var X var Y • ρ(X, Y ) je kovariance standardizovaných veličin: ρ(X, Y ) = E h i X−E X Y −E Y . σX σY</span></div>

</div>

<div class="admonition definition"><p class="admonition-title">Definice 4.29.</p>

<p>Náhodné veličiny <em>X</em> a <em>Y</em> nazýváme <em>nekorelované</em>, pokud cov(<em>X, Y</em> ) = 0.</p>

</div>

<p><strong>Kovariance</strong> <strong>&amp;</strong> <strong>korelace</strong> <strong>–</strong> <strong>vlastnosti</strong></p>

<div class="admonition theorem"><p class="admonition-title">Věta 4.30.</p>

<p><em>Kovariance</em> <em>a</em> <em>korelační</em> <em>koeficient</em> <em>mají</em> <em>následující</em> <em>vlastnosti:</em></p>

<p><em>i)</em> cov(<em>X, Y</em> ) = E[<em>XY</em> ] − E<em> X</em> E<em> Y</em><em> .</em></p>

<p><em>ii)</em> <em>X</em> <em>a</em> <em>Y</em> <em>jsou</em> <em>nekorelované,</em> <em>právě</em> <em>když</em> E[<em>XY</em> ] = E<em> X</em> E<em> Y</em><em> .</em></p>

<p><em>iii)</em> −1 ≤ <em>ρ</em>(<em>X, Y</em> ) ≤ 1<em>.</em></p>

<div class="facsimile" style="width:33.428em" data-crop="90,245,2062,1339,2189" data-label-masks=""><img src="assets/sazba/p090-245-2062.webp" loading="lazy" width="1094" height="127" alt=""><span class="transcript">iv) ρ(aX + b, cY + d) = ρ(X, Y ) pro všechny a, c &gt; 0 a b, d ∈R. v) ρ(X, Y ) = ±1, právě když existují a, b ∈R, a &gt; 0 tak, že Y = ±aX + b.</span></div>

</div>

<details class="proof"><summary>Důkaz.</summary>

<a class="source-page" id="strana-91" href="assets/BI-PST-Textbook.pdf#page=91">Strana 91</a>

<p>i) cov(<em>X, Y</em> ) = E ((<em>X</em> − E<em> X</em>)(<em>Y</em> − E<em> Y</em> )) = E (<em>XY</em> − <em>X</em> E<em> Y</em> − <em>Y</em> E<em> X</em> + E<em> X</em> E<em> Y</em> )</p>

<div class="facsimile" style="width:21.175em" data-crop="91,450,386,1143,532" data-label-masks=""><img src="assets/sazba/p091-450-386.webp" loading="lazy" width="693" height="146" alt=""><span class="transcript">= E XY −E(X E Y ) −E(Y E X) + E(E X E Y ) = E XY −E X E Y −E Y E X + E X E Y = E XY −E X E Y</span></div>

<p>ii) Důsledek předchozího bodu. Pokud jsou <em>X</em> a <em>Y</em> nekorelované, je cov(<em>X, Y</em> ) = 0. To</p>

<p>znamená podle předchozího bodu, že E<em> XY</em> − E<em> X</em> E<em> Y</em> = 0, po úpravě pak E<em> XY</em> = E<em> X</em> E<em> Y</em> . Opačně, je-li E<em> XY</em> = E<em> X</em> E<em> Y</em> , pak E<em> XY</em> − E<em> X</em> E<em> Y</em> = cov(<em>X, Y</em> ) = 0, tedy jsou nekorelované.</p>

<p>iii) Ze Schwarzovy nerovnosti, viz literatura.</p>

<p>iv) Přímý výpočet z definice. Nejprve si spočteme cov(<em>aX</em>+<em>b, cY</em> +<em>d</em>), var(<em>aX</em>+<em>b</em>) a var(<em>cY</em> +</p>

<div class="facsimile" style="width:1.375em" data-crop="91,300,854,345,900" data-label-masks=""><img src="assets/sazba/p091-300-854.webp" loading="lazy" width="45" height="46" alt=""><span class="transcript">d)</span></div>

<p>cov(<em>aX</em> +<em> b, cY</em> +<em> d</em>) = E[(<em>aX</em> +<em> b</em> − E(<em>aX</em> +<em> b</em>))(<em>cY</em> +<em> d</em> − E(<em>cY</em> +<em> d</em>))]</p>

<div class="facsimile" style="width:31.381em" data-crop="91,481,978,1508,1130" data-label-masks=""><img src="assets/sazba/p091-481-978.webp" loading="lazy" width="1027" height="152" alt=""><span class="transcript">= E[a(X −E X)c(Y −E Y )] = ac cov(X, Y ) var(aX + b) = E(aX + b −E(aX + b))2 = E(a(X −E x))2 = a2 var(X) var(cY + d) = c2 var(Y )</span></div>

<p>Dosazením do definičního vztahu</p>

<div class="facsimile" style="width:38.561em" data-crop="91,306,1220,1568,1313" data-label-masks=""><img src="assets/sazba/p091-306-1220.webp" loading="lazy" width="1262" height="93" alt=""><span class="transcript">var(cY + d) = ac cov(X, Y ) p ρ(aX + b, cY + d) = cov(aX + b, cY + d) p c2 var(Y ) = ρ(X, Y ). a2 var(X) p p var(aX + b)</span></div>

<p>v) Z důkazu Schwarzovy nerovnosti, viz literatura.</p>

<div class="facsimile" style="width:1.192em" data-crop="91,1534,1431,1573,1463" data-label-masks=""><img src="assets/sazba/p091-1534-1431.webp" loading="lazy" width="39" height="32" alt="Obrázek, strana 91"><span class="transcript"></span></div>

</details>

### 4.4.1 Nekorelované náhodné veličiny {#subsubsection-4-4-1}

<p>Zabývejme se nyní <em>střední</em> <em>hodnotou</em> <em>součinu</em> <em>XY</em> náhodných veličin <em>X</em> a <em>Y</em> :</p>

<div class="admonition definition"><p class="admonition-title">Definice 4.31</p>

<p>(– alternativně uváděná v literatuře)<strong>.</strong> Náhodné veličiny <em>X</em> a <em>Y</em> se nazývají nekorelované, pokud platí E<em> XY</em> = E<em> X</em> E<em> Y</em> .</p>

</div>

<div class="admonition theorem"><p class="admonition-title">Věta 4.32.</p>

<p><em>Jestliže</em> <em>jsou</em> <em>X</em> <em>a</em> <em>Y</em> <em>nezávislé,</em> <em>pak</em> <em>jsou</em> <em>i</em> <em>nekorelované.</em></p>

</div>

<details class="proof"><summary>Důkaz.</summary>

<div class="facsimile" style="width:40.914em" data-crop="91,235,1830,1574,2248" data-label-masks="8,3,105,35"><img src="assets/sazba/p091-235-1830.webp" loading="lazy" width="1339" height="418" alt=""><span class="transcript">Dokážeme pro spojité X a Y . Nezávislost znamená fX,Y (x, y) = fX(x) fY (y). Do- staneme tak ∞ Z ∞ Z ∞ Z ∞ Z E XY = xy fX,Y (x, y) dx dy = xy fX(x) fY (y) dx dy = −∞ −∞ −∞ −∞ ∞ Z ∞ Z     x fX(x) dx y fY (y) dy = E X E Y. =    −∞ −∞ Pro diskrétní náhodné veličiny obdobně.</span></div>

</details>

<a class="source-page" id="strana-92" href="assets/BI-PST-Textbook.pdf#page=92">Strana 92</a>

### 4.4.2 Rozptyl součtu náhodných veličin {#subsubsection-4-4-2}

<p>Rozptyl součtu náhodných veličin lze vyjádřit jako součet rozptylů, ale ne vždy.</p>

<div class="admonition theorem"><p class="admonition-title">Věta 4.33.</p>

<p><em>Rozptyl</em> <em>splňuje</em> <em>následující</em> <em>vlastnosti:</em></p>

<p><em>i)</em> cov(<em>X, X</em>) = var<em> X.</em></p>

<p><em>ii)</em> <em>Pro</em> <em>X</em> <em>a</em> <em>Y</em> <em>s</em> <em>konečnými</em> <em>druhými</em> <em>momenty</em> <em>platí</em></p>

<div class="facsimile" style="width:19.372em" data-crop="92,620,656,1254,702" data-label-masks=""><img src="assets/sazba/p092-620-656.webp" loading="lazy" width="634" height="46" alt=""><span class="transcript">var(X ± Y ) = var X + var Y ± 2 cov(X, Y ).</span></div>

<p><em>iii)</em> <em>Pro</em> <em>nekorelované</em> <em>(a</em> <em>tedy</em> <em>i</em> <em>pro</em> <em>nezávislé)</em> <em>náhodné</em> <em>veličiny</em> <em>platí</em></p>

<div class="facsimile" style="width:32.878em" data-crop="92,245,784,1321,959" data-label-masks=""><img src="assets/sazba/p092-245-784.webp" loading="lazy" width="1076" height="175" alt=""><span class="transcript">var(X ± Y ) = var X + var Y. iv) Pro a, b ∈R platí var(aX + bY ) = a2 var X + b2 var Y + 2ab cov(X, Y ).</span></div>

</div>

<p><strong>Vlastnosti</strong> <strong>rozptylu</strong></p>

<details class="proof"><summary>Důkaz.</summary>

<p>i) cov(<em>X, X</em>) = E[<em>X</em> ·<em> X</em>] − E<em> X</em> · E<em> X</em> = E[<em>X</em><sup>2</sup>] − (E<em> X</em>)<sup>2</sup> = var<em> X.</em></p>

<p>ii) Pro obecné <em>X</em> a <em>Y</em> :</p>

<p>var(<em>X</em> ±<em> Y</em> ) = E(<em>X</em> ±<em> Y</em> )<sup>2</sup> − (E(<em>X</em> ±<em> Y</em> ))<sup>2</sup> = E(<em>X</em><sup>2</sup> ± 2<em>XY</em> +<em> Y</em> <sup>2</sup>) − (E<em> X</em> ± E<em> Y</em> )<sup>2</sup></p>

<div class="facsimile" style="width:32.053em" data-crop="92,500,1270,1549,1379" data-label-masks=""><img src="assets/sazba/p092-500-1270.webp" loading="lazy" width="1049" height="109" alt=""><span class="transcript">= E X2 ± 2 E XY + E Y 2 −(E X)2 ∓2 E X E Y −(E Y )2 = var X + var Y ± (2 E XY −2 E X E Y ) = var X + var Y ± 2 cov(X, Y ).</span></div>

<p>iii) Nekorelované (nebo nezávislé) náhodné veličiny mají v předchozím výsledku kovarianci</p>

<p>rovnou nule.</p>

<p>iv) Obdobně jako ii).</p>

<div class="facsimile" style="width:1.192em" data-crop="92,1534,1570,1573,1602" data-label-masks=""><img src="assets/sazba/p092-1534-1570.webp" loading="lazy" width="39" height="32" alt="Obrázek, strana 92"><span class="transcript"></span></div>

</details>

<p><strong>Korelace</strong> <strong>–</strong> <strong>1000</strong> <strong>simulovaných</strong> <strong>hodnot</strong></p>

<div class="facsimile" style="width:25.269em" data-crop="92,496,1712,1323,2262" data-label-masks=""><img src="assets/sazba/p092-496-1712.webp" loading="lazy" width="827" height="550" alt=""><span class="transcript">10 Y ρ = 0 5 X −4 −3 −2 −1 1 2 3 4 −5 −10</span></div>

<a class="source-page" id="strana-93" href="assets/BI-PST-Textbook.pdf#page=93">Strana 93</a>

<p><strong>Korelace</strong> <strong>–</strong> <strong>1000</strong> <strong>simulovaných</strong> <strong>hodnot</strong></p>

<div class="facsimile" style="width:25.269em" data-crop="93,496,398,1323,947" data-label-masks=""><img src="assets/sazba/p093-496-398.webp" loading="lazy" width="827" height="549" alt=""><span class="transcript">10 Y ρ = 0.7 5 X −4 −3 −2 −1 1 2 3 4 −5 −10</span></div>

<div class="admonition example"><p class="admonition-title">Příklad – Alice, Bob a sázka na hod kostkou</p>

</div>

<div class="admonition example"><p class="admonition-title">Příklad 4.34</p>

<p>(– kovariance)<strong>.</strong> Alice a Bob sází na výsledek hodu kostkou. Alice sází na sudé (2,4,6), Bob sází na vysoké hodnoty (4,5,6). Padne-li vsazená hodnota, příslušná osoba získá jednu korunu z banku, jinak jednu korunu prohraje. Nechť <em>X</em> je náhodná veličina, značící zisk či ztrátu Alice po jednom kole hry a <em>Y</em> totéž pro Boba. <em>Najděte</em> <em>kovarianci</em> <em>a</em> <em>korelační</em> <em>koeficient</em> <em>X</em> <em>a</em> <em>Y</em><em> .</em> Sdružené a marginální rozdělení jsme spočítali minule:</p>

<div class="facsimile" style="width:20.319em" data-crop="93,572,1244,1237,1465" data-label-masks=""><img src="assets/sazba/p093-572-1244.webp" loading="lazy" width="665" height="221" alt=""><span class="transcript">y P(X = x ∩Y = y) −1 1 P(X = x) x −1 2/6 1/6 1/2 1 1/6 2/6 1/2 P(Y = y) 1/2 1/2</span></div>

<p>Kovarianci lze spočítat jako</p>

<div class="facsimile" style="width:14.025em" data-crop="93,675,1524,1134,1571" data-label-masks=""><img src="assets/sazba/p093-675-1524.webp" loading="lazy" width="459" height="47" alt=""><span class="transcript">cov(X, Y ) = E[XY ] −E X E Y,</span></div>

<p>potřebujeme tedy získat příslušné střední hodnoty.</p>

</div>

<div class="admonition example"><p class="admonition-title">Příklad 4.34</p>

<p>(– kovariance, pokračování)<strong>.</strong> Střední hodnoty <em>X</em> a <em>Y</em> zvlášť spočítáme z marginálních rozdělení:</p>

<div class="facsimile" style="width:32.969em" data-crop="93,365,1735,1444,1817" data-label-masks=""><img src="assets/sazba/p093-365-1735.webp" loading="lazy" width="1079" height="82" alt=""><span class="transcript">X x P(X = x) = −1 · P(X = −1) + 1 · P(X = 1) = −1 · 1/2 + 1 · 1/2 = 0. E X = x</span></div>

<p>Stejně tak E<em> Y</em> = 0. Pro Alici i Boba se tedy jedná o spravedlivou hru. Jejím opakovaným hraním nebude ani jeden systematicky bohatnout či chudnout.</p>

<p>Střední hodnotu součinu rozepíšeme na jednotlivé případy:</p>

<div class="facsimile" style="width:28.997em" data-crop="93,430,1944,1379,2162" data-label-masks=""><img src="assets/sazba/p093-430-1944.webp" loading="lazy" width="949" height="218" alt=""><span class="transcript">X X x · y · P(X = x ∩Y = y) E[XY ] = x y =(−1)(−1) P(X = −1 ∩Y = −1) + (−1)(1) P(X = −1 ∩Y = 1) + (1)(−1) P(X = 1 ∩Y = −1) + (1)(1) P(X = 1 ∩Y = 1) =1 · 1/3 −1 · 1/6 −1 · 1/6 + 1 · 1/3 = 1/3</span></div>

<p>Tedy</p>

<div class="facsimile" style="width:20.869em" data-crop="93,563,2209,1246,2252" data-label-masks=""><img src="assets/sazba/p093-563-2209.webp" loading="lazy" width="683" height="43" alt=""><span class="transcript">cov(X, Y ) = E[XY ] −E X E Y = 1/3 −0 · 0 = 1/3.</span></div>

<a class="source-page" id="strana-94" href="assets/BI-PST-Textbook.pdf#page=94">Strana 94</a>

</div>

<div class="admonition example"><p class="admonition-title">Příklad 4.34</p>

<p>(– kovariance, pokračování)<strong>.</strong> Protože</p>

<div class="facsimile" style="width:33.336em" data-crop="94,359,390,1450,486" data-label-masks=""><img src="assets/sazba/p094-359-390.webp" loading="lazy" width="1091" height="96" alt=""><span class="transcript">2 + 1 · 1 2 = 1 x2 P(X = x) = (−1)2 · P(X = −1) + 12 · P(X = 1) = 1 · 1 X E[X2] = x</span></div>

<p>a stejně pro E[<em>Y</em> <sup>2</sup>], získáme jednotkové rozptyly</p>

<div class="facsimile" style="width:15.247em" data-crop="94,655,544,1154,599" data-label-masks=""><img src="assets/sazba/p094-655-544.webp" loading="lazy" width="499" height="55" alt=""><span class="transcript">var X = E[X2] −(E X)2 = 1 = var Y.</span></div>

<p>Korelační koeficient tak bude roven</p>

<div class="facsimile" style="width:17.631em" data-crop="94,616,661,1193,749" data-label-masks=""><img src="assets/sazba/p094-616-661.webp" loading="lazy" width="577" height="88" alt=""><span class="transcript">= 1/3 √ ρ(X, Y ) = cov(X, Y ) √ √ 1 √ 1 = 1/3. var X var Y</span></div>

<p>Mezi výhrami Alice a Boba je tedy pozitivní korelace. Vidíme-li Alici, kterak vyhrála či prohrála, je větší šance, že Bob je na tom stejně, než že je na tom opačně.</p>

</div>

<p><strong>Shrnutí</strong></p>

<div class="facsimile" style="width:26.583em" data-crop="94,468,927,1338,2074" data-label-masks=""><img src="assets/sazba/p094-468-927.webp" loading="lazy" width="870" height="1147" alt=""><span class="transcript">Diskrétní náhodná veličina X Spojitá náhodná veličina X Pravděpodobnosti hodnot X: Hustota X: P(X = x) fX(x) Distribuční funkce: x Z X P(X = u) F(x) = fX(u) du F(x) = all u≤x −∞ Pravděpodobnost X ∈A: Z X P(X ∈A) = P(X = x) P(X ∈A) = fX(x) dx all x∈A A Střední hodnota X: ∞ Z X E X = x P(X = x) E X = x fX(x) dx all x −∞ Střední hodnota g(X): ∞ Z X E g(X) = g(x) P(X = x) E g(X) = g(x) fX(x) dx all x −∞ Diskrétní náhodná veličina X Spojitá náhodná veličina X Rozptyl X: var(X) = E(X −E X)2 var(X) = E(X −E X)2 ∞ Z (x −E X)2 fX(x) dx (x −E X)2 P(X = x) = X = all x −∞</span></div>

<p>Výpočetní vzorec pro rozptyl:</p>

<div class="facsimile" style="width:19.036em" data-crop="94,593,2171,1216,2231" data-label-masks=""><img src="assets/sazba/p094-593-2171.webp" loading="lazy" width="623" height="60" alt=""><span class="transcript">var(X) = E(X −E X)2 = E[X2] −(E X)2.</span></div>

<a class="source-page" id="strana-95" href="assets/BI-PST-Textbook.pdf#page=95">Strana 95</a>

<div class="facsimile" style="width:30.708em" data-crop="95,402,331,1407,1317" data-label-masks=""><img src="assets/sazba/p095-402-331.webp" loading="lazy" width="1005" height="986" alt=""><span class="transcript">Sdružená distribuční funkce náhodného vektoru (X, Y ): FX,Y (x, y) = P(X ≤x ∩Y ≤y). Diskrétní náhodné veličiny X a Y Spojité náhodné veličiny X a Y Sdružené pravděpodobnosti hodnot: Sdružená hustota: P(X = x ∩Y = y) fX,Y (x, y) Marginální rozdělení: ∞ Z X P(X = x ∩Y = y) fX(x) = P(X = x) = fX,Y (x, y) dy all y −∞ ∞ Z X P(X = x ∩Y = y) fY (y) = P(Y = y) = fX,Y (x, y) dx all x −∞ Nezávislost X a Y : P(X = x ∩Y = y) = P(X = x) P(Y = y) fX,Y (x, y) = fX(x) fY (y) Kovariance X a Y : cov(X, Y ) = E[(X −E X)(Y −E Y )] = E[XY ] −E X E Y X a Y jsou nekorelované právě tehdy, když cov(X, Y ) = 0. Když jsou X a Y nezávislé, pak jsou i nekorelované. Diskrétní náhodné veličiny X a Y Spojité náhodné veličiny X a Y Podmíněné pravděpodobnosti / podmíněná hustota X za podmínky Y = y: P(X = x|Y = y) = P(X = x ∩Y = y) P(Y = y) fX|Y (x|y) = fX,Y (x, y) fY (y)</span></div>

<p>Normalizace podmíněné hustoty:</p>

<div class="facsimile" style="width:30.342em" data-crop="95,407,1367,1400,1673" data-label-masks=""><img src="assets/sazba/p095-407-1367.webp" loading="lazy" width="993" height="306" alt=""><span class="transcript">∞ Z X P(X = x|Y = y) = 1 fX|Y (x|y) dx = 1 all x −∞ Podmíněná střední hodnota X za podmínky Y = y: ∞ Z X E(X|Y = y) = x P(X = x|Y = y) E(X|Y = y) = x fX|Y (x|y) dx all x −∞</span></div>
