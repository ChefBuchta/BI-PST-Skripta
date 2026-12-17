<a class="source-page" id="strana-6" href="assets/BI-PST-Textbook.pdf#page=6">Strana 6</a>

# 1 Základní pojmy pravděpodobnosti {#section-1}

## 1.1 Motivace {#subsection-1-1}

<h3 class="topic-heading"><strong>Pravděpodobnost a statistika</strong></h3>

<p>Cíl: Porozumět fungování světa v situacích, kde hraje roli <em>náhoda</em>.</p>

<p>Co považujeme za náhodný děj? V běžném životě se často setkáváme s procesy (experimenty, testy, přírodními jevy,...), u kterých<em> nejsme schopni předem s jistotou určit</em>, jaký z možných výsledků nastane.</p>

<p>Přesná predikce není často možná, protože je studovaný jev buďto příliš komplexní, nebo nemáme k dispozici všechny potřebné informace.</p>

<p>Říkáme potom, že výsledek je nepředvídatelný a určuje ho <em>náhoda</em>.</p>

<h3 class="topic-heading"><strong>Teorie pravěpodobnosti vs. matematická statistika</strong></h3>

<p><em>Teorie pravděpodobnosti</em> se snaží kvantifikovat náhodu matematicky.</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span>Výsledkům pokusu přiřazujeme jejich <em>pravděpodobnost</em>, udávající ideální podíl pří&shy;padů, kdy daný výsledek nastane.</li>
<li><span class="item-marker" aria-hidden="true">•</span>Na základě jednoduchých modelů dokážeme řešit složité problémy.</li>
<li><span class="item-marker" aria-hidden="true">•</span>Např. pokud máme k dispozici vyváženou minci, můžeme spočítat, jaká je šance, že nám z 1000 hodů padne 100 orlů.</li>
</ul>

<p><em>Matematická statistika</em> odhaduje náhodnost pomocí experimentálních dat.</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span>Na základě výsledků opakovaného pokusu navrhujeme a ověřujeme pravděpodob&shy;nostní modely.</li>
<li><span class="item-marker" aria-hidden="true">•</span>Např. z 1000 hodů mincí můžeme zkusit odhadnout, jak často padá hlava nebo orel.</li>
<li><span class="item-marker" aria-hidden="true">•</span>Pokud nám padne orel jen 100 krát, znamená to, že mince není vyvážená?</li>
</ul>

### 1.1.1 Klasická definice pravděpodobnosti {#subsubsection-1-1-1}

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span>Konečný počet <em>n vzájemně různých</em> výsledků nějakého pokusu (např. hod kostkou).</li>
<li><span class="item-marker" aria-hidden="true">•</span>Předpokládáme, že všechny výsledky jsou <em>stejně pravděpodobné</em>.</li>
<li><span class="item-marker" aria-hidden="true">•</span>Jestliže právě <em>m</em> z těchto výsledků odpovídá realizaci jevu <em>A</em> (např. padlo sudé číslo), potom definujeme <em>pravděpodobnost jevu A</em> jako</li>
</ul>

<div class="facsimile" style="width:20.319em" data-crop="6,613,2172,1278,2263" data-label-masks=""><img src="assets/sazba/p006-613-2172.webp" loading="lazy" width="665" height="91" alt=""><span class="transcript">P(A) = m n = počet příznivých výsledků počet všech možných výsledků.</span></div>

<a class="source-page" id="strana-7" href="assets/BI-PST-Textbook.pdf#page=7">Strana 7</a>

<p>Nedokonalost této definice:</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span>Myšlenkový experiment. Často hod mincí či kostkou, výběr kuličky z krabičky, atp.</li>
<li><span class="item-marker" aria-hidden="true">•</span>Co když je kostka nevyvážená?</li>
<li><span class="item-marker" aria-hidden="true">•</span>Co když máme nekonečně nebo dokonce nespočetně mnoho možností?</li>
</ul>

<div class="admonition example"><p class="admonition-title">Příklad 1.1 <span class="statement-name">(– Hod dvěma vyváženými mincemi)<strong>.</strong></span></p>

<p><em>Jaká je pravděpodobnost, že padne alespoň jednou hlava (heads)?</em></p>

<div class="facsimile" style="width:34.344em" data-crop="7,286,704,1410,870" data-label-masks=""><img src="assets/sazba/p007-286-704.webp" loading="lazy" width="1124" height="166" alt=""><span class="transcript">Počet dvojic, ve kterých je alespoň jedna hlava, je 3. Celkově jsou 4 možnosti (HH,HO,OH,OO). Tedy: P(alespoň jedna H) = 3 4.</span></div>

</div>

<div class="admonition example"><p class="admonition-title">Příklad 1.2 <span class="statement-name">(– Hod vyváženou šestistěnnou kostkou)<strong>.</strong></span></p>

<p><em>Jaká je pravděpodobnost, že padne sudé číslo?</em></p>

<p>Sudá čísla jsou 3 (2,4,6). Celkově je 6 možností. Tedy:</p>

<div class="facsimile" style="width:23.039em" data-crop="7,286,1032,1040,1204" data-label-masks=""><img src="assets/sazba/p007-286-1032.webp" loading="lazy" width="754" height="172" alt=""><span class="transcript">6 = 1 2. P(sudé) = 3 ✓Zopakujte si základy kombinatoriky.</span></div>

</div>

### 1.1.2 Geometrická definice pravděpodobnosti {#subsubsection-1-1-2}

<p>Pokud</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span>výsledky nastávají v nějakém geometrickém objektu či množině Ω <em>konečné „velikosti“</em> (délky, plochy, objemu)</li>
<li><span class="item-marker" aria-hidden="true">•</span>a každý výsledek (např. bod) je<em> stejně pravděpodobný</em> (anebo každá oblast stejné „velikosti“ je stejně pravděpodobná),</li>
</ul>

<p>pak <em>pravděpodobnost jevu A</em> definujeme jako „relativní velikost“ množiny <em>A</em></p>

<div class="facsimile" style="width:30.892em" data-crop="7,399,1696,1410,1786" data-label-masks=""><img src="assets/sazba/p007-399-1696.webp" loading="lazy" width="1011" height="90" alt=""><span class="transcript">P(A) = „velikost“ množiny příznivých výsledků „velikost“ množiny všech možných výsledků = „velikost“ A „velikost“ Ω.</span></div>

<p>Mluvíme pak o <em>rovnoměrném rozložení (rozdělení)</em> výsledků experimentu.</p>

<p>Nedokonalost této definice:</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span>Jak zavést nerovnoměrnost?</li>
<li><span class="item-marker" aria-hidden="true">•</span>Co s nekonečně velkými objekty?</li>
</ul>

<div class="admonition example"><p class="admonition-title">Příklad 1.3 <span class="statement-name">(– Romeo a Julie)<strong>.</strong></span></p>

<p>Romeo a Julie se mají setkat na tajném místě mezi polednem a 1 hod. po poledni. Každý dorazí v náhodném okamžiku, rovnoměrně zvoleném v tomto rozmezí, ale počká jen 15 minut. Pokud ten druhý nedorazí, odejde.<em> Jaká je pravděpodobnost, že se setkají?</em></p>

<a class="source-page" id="strana-8" href="assets/BI-PST-Textbook.pdf#page=8">Strana 8</a>

<div class="facsimile" style="width:9.778em" data-crop="8,750,330,1070,630" data-label-masks=""><img src="assets/sazba/p008-750-330.webp" loading="lazy" width="320" height="300" alt=""><span class="transcript">1 Romeo B 1/4 0 1/4 Julie 1</span></div>

<p>Celková plocha je 1. Vybarvená oblast odpovídá situacím kdy se setkají.</p>

<div class="facsimile" style="width:14.147em" data-crop="8,673,737,1136,828" data-label-masks=""><img src="assets/sazba/p008-673-737.webp" loading="lazy" width="463" height="91" alt=""><span class="transcript">P(B) = 1 −(3/4) · (3/4) 1 = 7 16.</span></div>

</div>

<a class="source-page" id="strana-9" href="assets/BI-PST-Textbook.pdf#page=9">Strana 9</a>

## 1.2 Experiment, pravděpodobnostní prostor {#subsection-1-2}

<p>Abychom se mohli zabývat obecnou definicí pravděpodobnosti, musíme si nejdříve korektně zavést <em>jevy</em> – množiny, jimž budeme přiřazovat pravděpodobnost. Proto formálně definujeme tzv. <em>experiment</em>, neboli <em>pravděpodobnostní prostor</em> jako trojici</p>

<div class="facsimile" style="width:40.914em" data-crop="9,235,551,1574,710" data-label-masks=""><img src="assets/sazba/p009-235-551.webp" loading="lazy" width="1339" height="159" alt=""><span class="transcript">E = (Ω, F, P), kde Ω zahrnuje všechny výsledky experimentu a F je kolekce všech jevů, kterým umíme (nebo smíme) přiřadit či spočítat pravděpodobnost P.</span></div>

<div class="admonition definition"><p class="admonition-title">Definice 1.4.</p>

<p>Množinu všech možných výsledků daného experimentu značíme Ω a nazýváme ji <em>prostor elementárních jevů</em> nebo také <em>výběrový prostor</em> (sample space).</p>

<p>Libovolný možný výsledek <em>ω</em> ∈ Ω nazýváme <em>elementární jev</em> (outcome).</p>

<p>Elementární jevy v Ω, tedy výsledky experimentu, musí být <em>vzájemně exkluzivní</em> a <em>v sou&shy;hrnu vyčerpávající</em>.</p>

</div>

### 1.2.1 Prostor elementárních jevů {#subsubsection-1-2-1}

<p>První krok tedy vždy je:</p>

<p><em>analýza možných výsledků vedoucí k volbě prostoru elementárních jevů</em> Ω<em>.</em></p>

<p>Elementární jevy v Ω by měly být</p>

<p><em>vzájemně exkluzivní</em> a <em>ve svém souhrnu vyčerpávající.</em></p>

<p><em>Vzájemně exkluzivní:</em> elementární jevy: na kostce padlo<em> 1 nebo 2</em>,<em> 1 nebo 3</em>,. . . ? Když padne 1, nebylo by jasné, o který z nich jde.</p>

<p><em>Ve svém souhrnu vyčerpávající:</em> každý výsledek experimentu je možno interpretovat jako některý elementární jev.</p>

<p>Při házení mincí bychom mohli mít Ω = {<em>H, O, X</em>}, kde <em>X</em> označuje výsledek, při kterém mince zůstala na hraně.</p>

<p>Prostor elementárních jevů by měl být dostatečně detailní, aby rozlišil výsledky, které vnímáme jako různé, měl by však pominout nepodstatné detaily.</p>

<div class="admonition example"><p class="admonition-title">Příklady 1.5.</p>

<div class="facsimile" style="width:20.136em" data-crop="9,235,1669,894,1712" data-label-masks="7,3,149,36 149,3,161,36 161,3,220,36"><img src="assets/sazba/p009-235-1669.webp" loading="lazy" width="659" height="43" alt=""><span class="transcript">• Hod mincí: Ω = {H, O}</span></div>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span>Hod kostkou: Ω = {1<em>,</em> 2<em>,</em> 3<em>,</em> 4<em>,</em> 5<em>,</em> 6}</li>
<li><span class="item-marker" aria-hidden="true">•</span>Hod dvěma mincemi: Ω = {H<em>,</em> O} × {H<em>,</em> O} ≡ {(H<em>,</em> H)<em>,</em> (H<em>,</em> O)<em>,</em> (O<em>,</em> H)<em>,</em> (O<em>,</em> O)}</li>
<li><span class="item-marker" aria-hidden="true">•</span>Výška rakety nad povrchem země: Ω = [0<em>,</em> ∞)</li>
<li><span class="item-marker" aria-hidden="true">•</span>Náhodný text emailu v kódování UTF-32 (constant length) o maximální velikosti 1MB. Maximální počet znaků ve zprávě je</li>
</ul>

<div class="facsimile" style="width:29.333em" data-crop="9,317,2030,1277,2208" data-label-masks=""><img src="assets/sazba/p009-317-2030.webp" loading="lazy" width="960" height="178" alt=""><span class="transcript">1 MB 32 bits = 220 bytes 4 bytes = 218 = 262144. Tudíž: Ω = {(x1, x2, . . . , x218)|xi ∈N, 0 ≤xi &lt; 232, pro všechna i}</span></div>

</div>

<a class="source-page" id="strana-10" href="assets/BI-PST-Textbook.pdf#page=10">Strana 10</a>

<div class="admonition example"><p class="admonition-title">Příklady 1.6.</p>

<div class="facsimile" style="width:28.539em" data-crop="10,235,334,1169,383" data-label-masks="8,9,149,42 149,9,161,42 161,9,220,42"><img src="assets/sazba/p010-235-334.webp" loading="lazy" width="934" height="49" alt=""><span class="transcript">• Série n hodů kostkou: Ω = {1, 2, 3, 4, 5, 6}n</span></div>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span>Série <em>n</em> hodů kostkou, při které nás zajímá jen to kolikrát padne která strana:</li>
</ul>

<div class="facsimile" style="width:39.692em" data-crop="10,275,434,1574,646" data-label-masks=""><img src="assets/sazba/p010-275-434.webp" loading="lazy" width="1299" height="212" alt=""><span class="transcript">6 X ) ( (k1, k2, k3, k4, k5, k6) ∈Z6 ki = n + : Ω = i=1 • Hod šipkou do terče T ⊂R2: Ω = T ∪{∗}, kde {∗} je jednobodová množina reprezentující výsledek „ šipka netrefila terč “</span></div>

<p>Pokud je terč rozdělen na 5 pásem a jde nám jen o to do kterého pásma se šipka zabodla, je Ω = {1<em>,</em> 2<em>,</em> 3<em>,</em> 4<em>,</em> 5<em>,</em> ∗}</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span>Házení mincí dokud nepadne první orel: spočetný prostor Ω = {<em>ω</em><sub>1</sub><em>, ω</em><sub>2</sub><em>, ω</em><sub>3</sub><em>, . . .</em> },</li>
</ul>

<p><em>ω</em><sub><em>i</em></sub>: výsledek kdy prvních <em>i</em> − 1 hodů padla hlava a <em>i</em>-tý hod je orel</p>

<div class="facsimile" style="width:31.900em" data-crop="10,275,860,1319,915" data-label-masks=""><img src="assets/sazba/p010-275-860.webp" loading="lazy" width="1044" height="55" alt=""><span class="transcript">• Házení mincí nekonečně mnohokrát: nekonečný prostor Ω = {H, O}N</span></div>

</div>

<h4 class="topic-heading"><strong>Znázornění elementárních jevů pro sérii experimentů</strong></h4>

<p>Pro dva hody kostkou:</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span>souřadnicový popis</li>
<li><span class="item-marker" aria-hidden="true">•</span>stromový diagram.</li>
</ul>

<p>Každá posloupnost výsledků jednotlivých hodů odpovídá jednomu listu a je jednoznačně určena cestou od kořene stromu k tomuto listu (na obr. jsou explicitně označeny jen 3 listy).</p>

<div class="facsimile" style="width:21.939em" data-crop="10,543,1350,1261,1650" data-label-masks=""><img src="assets/sazba/p010-543-1350.webp" loading="lazy" width="718" height="300" alt=""><span class="transcript">1,5 1 6 2 5 druhý hod 3 4 4 3 2 5 5,4 první hod 1 2 3 4 5 6 1 6 6,6</span></div>

### 1.2.2 Náhodné jevy {#subsubsection-1-2-2}

<p><em>Náhodným jevem A</em> budeme rozumět množinu elementárních jevů – tj. podmnožinu <em>A</em> ⊂ Ω, které potřebujeme přiřadit pravděpodobnost.</p>

<div class="admonition example"><p class="admonition-title">Příklad 1.7 <span class="statement-name">(– Hod dvěma mincemi)<strong>.</strong></span></p>

<p><em>Vyjádřete množinově jev „padne alespoň jednou hlava“.</em></p>

<p>Prostor elementárních jevů je Ω = {(H<em>,</em> H)<em>,</em> (H<em>,</em> O)<em>,</em> (O<em>,</em> H)<em>,</em> (O<em>,</em> O)}. Jev <em>A</em> označující „padla alespoň jedna hlava“ bude tedy:</p>

<div class="facsimile" style="width:15.003em" data-crop="10,659,2047,1150,2093" data-label-masks=""><img src="assets/sazba/p010-659-2047.webp" loading="lazy" width="491" height="46" alt=""><span class="transcript">A = {(H, H), (H, O), (O, H)} ⊂Ω.</span></div>

</div>

<div class="admonition example"><p class="admonition-title">Příklad 1.8 <span class="statement-name">(– Hod šestistěnnou kostkou)<strong>.</strong></span></p>

<p><em>Vyjádřete množinově jev „padlo sudé číslo“.</em></p>

<p>Sudá čísla jsou 2, 4 a 6. Jev <em>A</em> označující „padlo sudé číslo“ bude tedy</p>

<div class="facsimile" style="width:8.281em" data-crop="10,769,2206,1040,2253" data-label-masks=""><img src="assets/sazba/p010-769-2206.webp" loading="lazy" width="271" height="47" alt=""><span class="transcript">A = {2, 4, 6} ⊂Ω.</span></div>

</div>

<a class="source-page" id="strana-11" href="assets/BI-PST-Textbook.pdf#page=11">Strana 11</a>

<h4 class="topic-heading"><strong>Operace s náhodnými jevy</strong></h4>

<p>S náhodnými jevy provádíme všechny klasické množinové operace. V teorii pravděpodob&shy;nosti se však pro tyto operace používá speciální terminologie:</p>

<div class="facsimile" style="width:25.239em" data-crop="11,275,470,1101,970" data-label-masks=""><img src="assets/sazba/p011-275-470.webp" loading="lazy" width="826" height="500" alt=""><span class="transcript">• Ac doplněk jevu A – opačný jev • A ∩B průnik jevů A a B – nastává současně A a B • A ∪B sjednocení A a B – buď A nebo B (nebo oba) • A \ B rozdíl A a B – A, ale ne B • A ⊂B podmnožina – když A, tak B • ∅ prázdná množina – nemožný jev • Ω výběrový prostor – jistý jev • ω prvek Ω – elementární jev</span></div>

<p>Naším cílem je umět přiřadit pravděpodobnosti i výsledkům těchto operací.</p>

<h4 class="topic-heading"><strong>Struktura množiny náhodných jevů</strong></h4>

<p>Někdy je <em>nepotřebné</em>, nebo i <em>nemožné</em> přiřadit pravděpodobnosti <em>všem</em> možným podmno&shy;žinám Ω (tj. ne všechny možné podmnožiny Ω nazýváme jevy).</p>

<p>Pravděpodobnosti však potřebujeme umět přiřadit i výsledkům všech předchozích mno&shy;žinových operací, a to i při jejich spočetném opakování.</p>

<div class="facsimile" style="width:33.214em" data-crop="11,286,1299,1373,1345" data-label-masks=""><img src="assets/sazba/p011-286-1299.webp" loading="lazy" width="1087" height="46" alt=""><span class="transcript">Ukazuje se, že stačí uvažovat náhodné jevy jako prvky nějaké σ-algebry F:</span></div>

<div class="admonition definition"><p class="admonition-title">Definice 1.9.</p>

<div class="facsimile" style="width:40.914em" data-crop="11,235,1361,1574,1839" data-label-masks="8,3,140,35 140,3,159,35 159,3,217,35"><img src="assets/sazba/p011-235-1361.webp" loading="lazy" width="1339" height="478" alt=""><span class="transcript">Systém F podmnožin prostoru Ω nazýváme σ-algebrou (angl. též σ-field) jestliže jsou splněny následující podmínky: i) ∅ ∈ F – obsahuje nemožný jev ii) když A ∈ F, tak Ac ∈ F – obsahuje opačný jev iii) když A1, A2, . . . ∈ F, tak S∞ i=1 Ai ∈ F – obsahuje spočetné sjednocení. Poznámka: F obsahuje i jistý jev Ω. Při specifikaci pravděpodobnostního modelu tedy vždy uvažujeme dvojici (Ω, F), kterou nazýváme měřitelný prostor. Zadání F nám říká, jaké jevy můžeme „ pozorovat “ a také měřit jejich pravděpodobnost.</span></div>

</div>

<div class="admonition example"><p class="admonition-title">Příklady 1.10.</p>

<p>Možné <em>σ</em>-algebry</p>

<div class="facsimile" style="width:24.017em" data-crop="11,275,1910,1061,2084" data-label-masks=""><img src="assets/sazba/p011-275-1910.webp" loading="lazy" width="786" height="174" alt=""><span class="transcript">• F = {∅, Ω} je σ-algebra • pro libovolné A ⊂Ω je F = {∅, A, Ac, Ω} σ-algebra • F = 2Ω– všechny podmnožiny tvoří σ-algebru.</span></div>

<p><em>Nejpřímočařejší volba pro konečnou nebo spočetnou</em> Ω<em>.</em></p>

<div class="facsimile" style="width:38.164em" data-crop="11,275,2154,1524,2259" data-label-masks=""><img src="assets/sazba/p011-275-2154.webp" loading="lazy" width="1249" height="105" alt=""><span class="transcript">• Borelovská σ-algebra B – nejmenší σ algebra obsahující všechny otevřené intervaly. Nejpřímočařejší volba pro nespočetnou Ω⊂Rd.</span></div>

</div>

<a class="source-page" id="strana-12" href="assets/BI-PST-Textbook.pdf#page=12">Strana 12</a>

### 1.2.3 Pravděpodobnostní míra {#subsubsection-1-2-3}

<div class="admonition definition"><p class="admonition-title">Definice 1.11.</p>

<div class="facsimile" style="width:36.086em" data-crop="12,235,404,1416,531" data-label-masks="8,7,140,40 140,7,152,40 152,7,230,40"><img src="assets/sazba/p012-235-404.webp" loading="lazy" width="1181" height="127" alt=""><span class="transcript">Pravděpodobnostní míra na (Ω, F) je funkce P : F →R splňující: i) nezápornost: pro každé A ∈ F platí P(A) ≥0</span></div>

<ol class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">ii)</span><em>normalizace:</em> P(Ω) = 1,</li>
</ol>

<div class="facsimile" style="width:40.669em" data-crop="12,243,646,1574,698" data-label-masks=""><img src="assets/sazba/p012-243-646.webp" loading="lazy" width="1331" height="52" alt=""><span class="transcript">iii) σ−aditivita: když jsou A1, A2, . . . ∈ F vzájemně disjunktní jevy (Ai ∩Aj = ∅pro ∀i, j :</span></div>

<p><em>i</em≯ =<em> j</em>), tak</p>

<div class="facsimile" style="width:36.789em" data-crop="12,235,730,1439,925" data-label-masks=""><img src="assets/sazba/p012-235-730.webp" loading="lazy" width="1204" height="195" alt=""><span class="transcript">∞ [ ∞ X ! Ai P(Ai). P = i=1 i=1 Trojici E = (Ω, F, P) potom nazýváme experiment nebo pravděpodobnostní prostor.</span></div>

<div class="facsimile" style="width:39.356em" data-crop="12,286,984,1574,1030" data-label-masks=""><img src="assets/sazba/p012-286-984.webp" loading="lazy" width="1288" height="46" alt=""><span class="transcript">Z definice plyne, že pro každé A ∈ F platí 0 ≤P(A) ≤1. Pravděpodobnost se také uvádí</span></div>

<p>v procentech, tedy 0% až 100%. Volba P určuje, co si v daném případě představujeme pod pojmem <em>„náhodný“</em>. Vágní zadání však může vést k paradoxům.</p>

</div>

<h4 class="topic-heading"><strong>Bertrandův paradox</strong></h4>

<div class="admonition example"><p class="admonition-title">Příklad 1.12</p>

<div class="facsimile" style="width:40.914em" data-crop="12,235,1283,1574,1762" data-label-masks="8,2,129,35 129,2,142,35 142,2,209,35"><img src="assets/sazba/p012-235-1283.webp" loading="lazy" width="1339" height="479" alt=""><span class="transcript">(– Bertrandův paradox (Joseph Bertrand, 1889)). Náhodná tětiva na jednot- kové kružnici. Jaká je pravděpodobnost, že náhodně umístěná tětiva χ v jed- notkové kružnici bude delší, než strana ℓ(libovolného) vepsaného rovnostranného trojúhelníku? Tedy P(A), kde A = {|χ| &gt; ℓ}. To záleží na tom, co přesně míníme slovem „náhodná“: Možnost 1: Vybereme rovnoměrně náhodně střed χ: Ω1 = {x ∈R2 : |x| &lt; 1}, A1 = {x ∈Ω1 : |x| &lt; 1/2}, P1(A1) = π(1/2)2 π12 = 1 4.</span></div>

</div>

<h4 class="topic-heading"><strong>Bertrandův paradox</strong></h4>

<div class="admonition example"><p class="admonition-title">Příklad 1.12 <span class="statement-name">(– Bertrandův paradox– pokračování)<strong>.</strong></span></p>

<p><em>Náhodná tětiva</em> na jednotkové kružnici</p>

<div class="facsimile" style="width:39.233em" data-crop="12,286,1930,1570,2262" data-label-masks=""><img src="assets/sazba/p012-286-1930.webp" loading="lazy" width="1284" height="332" alt=""><span class="transcript">Možnost 2: Vybereme rovnoměrně náhodně úhel a směr (irele- vantní díky symetrii) tětivy χ: Ω2 = (0◦, 180◦], A2 = (120◦, 180◦], P2(A2) = 60◦ 180◦= 1 3. Možnost 3: Vybereme rovnoměrně náhodně vzdálenost tětivy χ od středu a (opět irelevantní) směr: Ω3 = [0, 1), A3 = [0, 1/2), P3(A3) = 1 2.</span></div>

</div>

<a class="source-page" id="strana-13" href="assets/BI-PST-Textbook.pdf#page=13">Strana 13</a>

<div class="admonition definition"><p class="admonition-title">Definice rovnoměrné pravděpodobnosti</p>

<p>Definice pravděpodobnosti pro rovnoměrné rozdělení konečného počtu možností:</p>

<p>Pokud Ω je konečná a realizace jsou stejně pravděpodobné:</p>

<div class="facsimile" style="width:19.036em" data-crop="13,593,493,1216,584" data-label-masks=""><img src="assets/sazba/p013-593-493.webp" loading="lazy" width="623" height="91" alt=""><span class="transcript">P(A) = #A #Ω= počet příznivých výsledků počet všech výsledků .</span></div>

<p>Geometrická definice rovnoměrné pravděpodobnosti:</p>

<p>Buď Ω libovolný prostor s konečnou mírou <em>µ</em>, tj. umíme měřit velikosti (délku, plochu, objem, hmotnost, čas, apod.). Pro náhodný jev <em>A</em> ⊂ Ω definujeme:</p>

<div class="facsimile" style="width:12.558em" data-crop="13,699,766,1110,857" data-label-masks=""><img src="assets/sazba/p013-699-766.webp" loading="lazy" width="411" height="91" alt=""><span class="transcript">P(A) = µ(A) µ(Ω) = velikost A velikost Ω.</span></div>

<p>Snadno ověříme, že vyhovují definici pravděpodobnostní míry.</p>

</div>

## 1.3 Vlastnosti pravděpodobnosti {#subsection-1-3}

<div class="admonition theorem"><p class="admonition-title">Věta 1.13.</p>

<p><em>Nechť A a B jsou náhodné jevy na pravděpodobnostním prostoru s mírou</em> P<em>. Potom platí:</em></p>

<div class="facsimile" style="width:5.500em" data-crop="13,260,1160,440,1206" data-label-masks=""><img src="assets/sazba/p013-260-1160.webp" loading="lazy" width="180" height="46" alt=""><span class="transcript">i) P(∅) = 0</span></div>

<ol class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">ii)</span><em>jestliže A a B jsou vzájemně disjunktní, pak</em> P(<em>A</em> ∪ <em>B</em>) = P(<em>A</em>) + P(<em>B</em>)</li>
<li><span class="item-marker" aria-hidden="true">iii)</span>P(<em>A</em><sup><em>c</em></sup>) = 1 − P(<em>A</em>)</li>
</ol>

<div class="facsimile" style="width:18.669em" data-crop="13,245,1383,856,1430" data-label-masks=""><img src="assets/sazba/p013-245-1383.webp" loading="lazy" width="611" height="47" alt=""><span class="transcript">iv) P(A ∪B) = P(A) + P(B) −P(A ∩B)</span></div>

<ol class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">v)</span><em>pokud A</em> ⊂ <em>B, tak</em> P(<em>A</em>) ≤ P(<em>B</em>) <em>-</em> monotonie</li>
</ol>

<p>Důsledky:</p>

<div class="facsimile" style="width:16.042em" data-crop="13,275,1628,800,1749" data-label-masks=""><img src="assets/sazba/p013-275-1628.webp" loading="lazy" width="525" height="121" alt=""><span class="transcript">• P(A) ≤1 – z v) • P(A ∪B) ≤P(A) + P(B) – z iv)</span></div>

<p>Geometrická definice pravděpodobnosti jevu <em>A</em>:</p>

<div class="facsimile" style="width:35.292em" data-crop="13,286,1813,1441,2242" data-label-masks=""><img src="assets/sazba/p013-286-1813.webp" loading="lazy" width="1155" height="429" alt=""><span class="transcript">P(A) = plocha(A) pokud výsledky experimentu jsou rozloženy v rovnoměrně Vennův diagram: plocha(Ω) A ⌦ P(A) = plocha(A) plocha(Ω)</span></div>

<a class="source-page" id="strana-14" href="assets/BI-PST-Textbook.pdf#page=14">Strana 14</a>

<p>Pravděpodobnost <em>doplňku</em> jevu:</p>

<div class="facsimile" style="width:30.556em" data-crop="14,286,380,1286,956" data-label-masks=""><img src="assets/sazba/p014-286-380.webp" loading="lazy" width="1000" height="576" alt=""><span class="transcript">⌦ _ A A P(Ac) = 1 −P(A) Heuristika: plocha(Ac) = plocha(Ω) −plocha(A) plocha(Ac) plocha(Ω) −plocha(A) plocha(Ω) = plocha(Ω) plocha(Ω) P(Ac) = 1 −P(A)</span></div>

<p>Pravděpodobnost <em>sjednocení disjunktních</em> jevů:</p>

<div class="facsimile" style="width:29.639em" data-crop="14,424,1028,1394,1269" data-label-masks=""><img src="assets/sazba/p014-424-1028.webp" loading="lazy" width="970" height="241" alt=""><span class="transcript">⌦ B A P(A ∪B) = P(A) + P(B)</span></div>

<p>Pravděpodobnost <em>sjednocení</em> jevů:</p>

<div class="facsimile" style="width:34.894em" data-crop="14,427,1314,1569,1607" data-label-masks=""><img src="assets/sazba/p014-427-1314.webp" loading="lazy" width="1142" height="293" alt=""><span class="transcript">B A ⌦ P(A ∪B) = P(A) + P(B) −P(A ∩B)</span></div>

<p>Heuristika pomocí sčítání ploch:</p>

<div class="facsimile" style="width:38.042em" data-crop="14,278,1647,1523,2049" data-label-masks=""><img src="assets/sazba/p014-278-1647.webp" loading="lazy" width="1245" height="402" alt=""><span class="transcript">⌦ B A ⌦ B A ⌦ B A + = ⌦ B A Průnik jsme přičetli dvakrát. Musíme jej tedy odečíst.</span></div>

</div>

<details class="proof"><summary>Důkaz.</summary>

<div class="facsimile" style="width:40.914em" data-crop="14,235,2061,1574,2264" data-label-masks="8,7,105,40"><img src="assets/sazba/p014-235-2061.webp" loading="lazy" width="1339" height="203" alt=""><span class="transcript">i) Vytvoříme posloupnost disjunktních jevů: Ai = ∅pro všechna i ∈N z iii) vlast- nosti definice pravděpodobnosti dostáváme  ∞ [ ∞ X ! P(∅) = P ∅ P(∅) , = i=1 i=1</span></div>

<a class="source-page" id="strana-15" href="assets/BI-PST-Textbook.pdf#page=15">Strana 15</a>

<p>což může být splněno jen pro P(∅) = 0.</p>

<div class="facsimile" style="width:40.394em" data-crop="15,252,411,1574,635" data-label-masks=""><img src="assets/sazba/p015-252-411.webp" loading="lazy" width="1322" height="224" alt=""><span class="transcript">ii) Vytvoříme posloupnost disjunktních jevů: A1 = A, A2 = B a Ai = ∅pro i &gt; 2. Z bodu i) a iii) vlastnosti definice pravděpodobnosti dostáváme  ∞ [ ∞ X ! P(A ∪B) = P Ai P(Ai) = P(A) + P(B). = i=1 i=1</span></div>

<ol class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">iii)</span>1 = P(Ω) = P(<em>A</em> ∪ <em>A</em><sup><em>c</em></sup>) = P(<em>A</em>) + P(<em>A</em><sup><em>c</em></sup>)</li>
</ol>

<div class="facsimile" style="width:1.192em" data-crop="15,1534,722,1573,753" data-label-masks=""><img src="assets/sazba/p015-1534-722.webp" loading="lazy" width="39" height="31" alt="Obrázek, strana 15"><span class="transcript"></span></div>

</details>

<details class="proof"><summary>Důkaz.</summary>

<div class="facsimile" style="width:10.297em" data-crop="15,235,804,572,846" data-label-masks="8,3,105,35"><img src="assets/sazba/p015-235-804.webp" loading="lazy" width="337" height="42" alt=""><span class="transcript">(pokračování)</span></div>

<ol class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">iv)</span>Množinu <em>A</em> ∪ <em>B</em> můžeme napsat jako disjunktní sjednocení <em>A</em> ∪ (<em>B</em> \<em> A</em>).</li>
</ol>

<div class="facsimile" style="width:23.192em" data-crop="15,317,915,1076,1173" data-label-masks=""><img src="assets/sazba/p015-317-915.webp" loading="lazy" width="759" height="258" alt=""><span class="transcript">Z bodu ii) plyne P(A ∪B) = P(A) + P(B \ A). Protože, P(B) = P(B \ A) + P(A ∩B), dostáváme finálně: A B P(A ∪B) = P(A) + P(B) −P(A ∩B).</span></div>

<ol class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">v)</span>Pokud <em>A</em> ⊂ <em>B</em>, tak <em>A</em> ∩ <em>B</em> =<em> A</em>.</li>
</ol>

<div class="facsimile" style="width:32.144em" data-crop="15,521,1280,1573,1322" data-label-masks=""><img src="assets/sazba/p015-521-1280.webp" loading="lazy" width="1052" height="42" alt=""><span class="transcript">P(B) = P(B \ A) + P(A ∩B) = P(B \ A) + P(A) ≥P(A).</span></div>

</details>

<div class="admonition theorem"><p class="admonition-title">Věta 1.14.</p>

<p><em>Nechť A</em><sub>1</sub><em>, A</em><sub>2</sub><em>, . . . jsou náhodné jevy na pravděpodobnostním prostoru s mírou</em> P<em>. Potom platí:</em></p>

<div class="facsimile" style="width:32.175em" data-crop="15,250,1482,1303,1753" data-label-masks=""><img src="assets/sazba/p015-250-1482.webp" loading="lazy" width="1053" height="271" alt=""><span class="transcript">∞ [ ∞ X ! i) σ−subaditivita: P ≤ Ai P(Ai) i=1 i=1  n [ !  \ ! (−1)|J|−1 P X Ai Ai ii) princip inkluze-exkluze: P = i=1 i∈J J⊂{1,2,...,n} J̸=∅</span></div>

<p><em>Pro 3 jevy:</em> P(<em>A</em> ∪ <em>B</em> ∪ <em>C</em>) = P(<em>A</em>) + P(<em>B</em>) + P(<em>C</em>) − P(<em>A</em> ∩ <em>B</em>) − P(<em>A</em> ∩ <em>C</em>) − P(<em>B</em> ∩ <em>C</em>) + P(<em>A</em> ∩ <em>B</em> ∩ <em>C</em>)</p>

</div>

<h3 class="topic-heading"><strong>Vlastnosti pravděpodobnosti – důkaz</strong></h3>

<div class="facsimile" style="width:30.586em" data-crop="15,573,1977,1574,2008" data-label-masks=""><img src="assets/sazba/p015-573-1977.webp" loading="lazy" width="1001" height="31" alt=""><span class="transcript">∞ ∞ i−1   !</span></div>

<details class="proof"><summary>Důkaz.</summary>

<div class="facsimile" style="width:40.119em" data-crop="15,235,2007,1548,2264" data-label-masks="7,8,105,41"><img src="assets/sazba/p015-235-2007.webp" loading="lazy" width="1313" height="257" alt=""><span class="transcript">[ [ [ Ai \ Ak Ai můžeme zapsat jako disjunktní sjednocení  i) Množinu i=1 i=1 k=1 Z iii) vlastnosti definice pravděpodobnosti dostáváme  ∞ [  ∞ [ i−1 [ ∞ X i−1 [ ∞ X !   !!   ! Ai \ Ai \ ≤ Ai Ak Ak P(Ai). P = P = P i=1 i=1 i=1 i=1 k=1 k=1</span></div>

<a class="source-page" id="strana-16" href="assets/BI-PST-Textbook.pdf#page=16">Strana 16</a>

<ol class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">ii)</span>Dokážeme tvrzení pro tři jevy <em>A</em>, <em>B</em>, <em>C</em>: Množinu <em>A</em> ∪ <em>B</em> ∪ <em>C</em> můžeme napsat jako dis&shy;junktní sjednocení <em>A</em> ∪ ((<em>B</em> ∪ <em>C</em>) \<em> A</em>). Z bodu <em>ii)</em> předchozí věty plyne P(<em>A</em> ∪ <em>B</em> ∪ <em>C</em>) = P(<em>A</em>) + P((<em>B</em> ∪ <em>C</em>) \<em> A</em>). Protože P(<em>B</em> ∪ <em>C</em>) = P((<em>B</em> ∪ <em>C</em>) \<em> A</em>) + P(<em>A</em> ∩ (<em>B</em> ∪ <em>C</em>)), dostáváme: P(<em>A</em> ∪ <em>B</em> ∪ <em>C</em>) = P(<em>A</em>) + P(<em>B</em> ∪ <em>C</em>) − P((<em>A</em> ∩ <em>B</em>) ∪ (<em>A</em> ∩ <em>C</em>)). a znovu aplikujeme bod <em>ii)</em> předchozí věty na: P(<em>B</em> ∪ <em>C</em>) a P((<em>A</em> ∩ <em>B</em>) ∪ (<em>A</em> ∩ <em>C</em>)) P(<em>B</em> ∪ <em>C</em>) = P(<em>B</em>) + P(<em>C</em>) − P(<em>B</em> ∩ <em>C</em>) P((<em>A</em> ∩ <em>B</em>) ∪ (<em>A</em> ∩ <em>C</em>)) = P(<em>A</em> ∩ <em>B</em>) + P(<em>A</em> ∩ <em>C</em>) − P(<em>A</em> ∩ <em>B</em> ∩ <em>A</em> ∩ <em>C</em>)</li>
</ol>

<div class="facsimile" style="width:5.744em" data-crop="16,299,745,487,920" data-label-masks=""><img src="assets/sazba/p016-299-745.webp" loading="lazy" width="188" height="175" alt=""><span class="transcript">A B C</span></div>

<p>finálně dostáváme: P(<em>A</em> ∪ <em>B</em> ∪ <em>C</em>) = P(<em>A</em>) + P(<em>B</em>) + P(<em>C</em>) − P(<em>A</em> ∩ <em>B</em>) − P(<em>A</em> ∩ <em>C</em>) − P(<em>B</em> ∩ <em>C</em>) + P(<em>A</em> ∩ <em>B</em> ∩ <em>C</em>)</p>

<div class="facsimile" style="width:1.192em" data-crop="16,1534,1020,1573,1051" data-label-masks=""><img src="assets/sazba/p016-1534-1020.webp" loading="lazy" width="39" height="31" alt="Obrázek, strana 16"><span class="transcript"></span></div>

</details>

### 1.3.1 Spojitost pravděpodobnosti {#subsubsection-1-3-1}

<div class="admonition theorem"><p class="admonition-title">Věta 1.15.</p>

<p><em>Nechť A</em><sub>1</sub><em>, A</em><sub>2</sub><em>, . . . je posloupnost náhodných jevů</em> rostoucí <em>ve smyslu inkluze, tj. A</em><sub>1</sub> ⊂ <em>A</em><sub>2</sub> ⊂ <em>A</em><sub>3</sub> ⊂ <em>. . . . Označme</em></p>

<div class="facsimile" style="width:23.131em" data-crop="16,235,1259,992,1443" data-label-masks=""><img src="assets/sazba/p016-235-1259.webp" loading="lazy" width="757" height="184" alt=""><span class="transcript">∞ [ A = Ai. i=1 Potom P(A) = lim i→∞P(Ai).</span></div>

<p><em>Obdobně nechť B</em><sub>1</sub><em>, B</em><sub>2</sub><em>, . . . je posloupnost náhodných jevů</em> klesající <em>ve smyslu inkluze, tj. B</em><sub>1</sub> ⊃ <em>B</em><sub>2</sub> ⊃ <em>B</em><sub>3</sub> ⊃ <em>. . . . Označme</em></p>

<div class="facsimile" style="width:23.161em" data-crop="16,235,1538,993,1722" data-label-masks=""><img src="assets/sazba/p016-235-1538.webp" loading="lazy" width="758" height="184" alt=""><span class="transcript">∞ \ B = Bi. i=1 Potom P(B) = lim i→∞P(Bi).</span></div>

</div>

<details class="proof"><summary>Důkaz.</summary>

<div class="facsimile" style="width:40.914em" data-crop="16,235,1740,1574,2054" data-label-masks="8,2,105,35"><img src="assets/sazba/p016-235-1740.webp" loading="lazy" width="1339" height="314" alt=""><span class="transcript">Dokážeme první část tvrzení: Označme A0 = ∅. Potom můžeme A zapsat jako dis- ∞ [ (An \ An−1). Proto platí: junktní sjednocení A = n=1  ∞ [ ∞ X N X ! (An \ An−1) P(An \ An−1) = lim P(An \ An−1) P(A) = P = N→∞ n=1 n=1 n=1 N→∞P(AN) = lim</span></div>

<p>Druhou část dokážeme pomocí De Morganových zákonů a první části:</p>

<div class="facsimile" style="width:26.675em" data-crop="16,468,2140,1341,2258" data-label-masks=""><img src="assets/sazba/p016-468-2140.webp" loading="lazy" width="873" height="118" alt=""><span class="transcript"> !C  ∞ \  ∞ [  ∞ [ ! ! BC BC = 1 −P P(B) = P Bn = P n n  n=1 n=1 n=1</span></div>

<a class="source-page" id="strana-17" href="assets/BI-PST-Textbook.pdf#page=17">Strana 17</a>

<div class="facsimile" style="width:40.547em" data-crop="17,246,330,1573,476" data-label-masks=""><img src="assets/sazba/p017-246-330.webp" loading="lazy" width="1327" height="146" alt=""><span class="transcript">Množiny BC n splňují předpoklady z první části a tedy:   N→∞P(BC 1 −P(BC N) P(B) = 1 −lim N→∞P(BN) = lim N) = lim N→∞</span></div>

</details>

<h4 class="topic-heading"><strong>Úloha o rozdělení sázky – Chevalier de Méré, 1654</strong></h4>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span>Dva hráči, A a B, hrají opakovaně spravedlivou hru (kde oba mají stejnou šanci na výhru), dokud jeden hráč nedosáhne 6 vítězství.</li>
<li><span class="item-marker" aria-hidden="true">•</span>Oba hráči vsadili stejnou částku, vítěz bere vše.</li>
<li><span class="item-marker" aria-hidden="true">•</span>Série her je předčasně přerušena, přičemž zatím:<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">–</span>A vyhrál 5x,</li>
<li><span class="item-marker" aria-hidden="true">–</span>B vyhrál 3x.</li>
</ul></li>
<li><span class="item-marker" aria-hidden="true">•</span>Jak by si měli rozdělit vloženou sázku?</li>
</ul>

<h4 class="topic-heading"><strong>Úloha o rozdělení sázky – řešení</strong></h4>

<p>Blaise Pascal a Pierre de Fermat:</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span>Pokud by se ve hře pokračovalo, jak by hráč B mohl vyhrát 6x?<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">–</span>Hráči A stačí vyhrát pouze jednou.</li>
<li><span class="item-marker" aria-hidden="true">–</span>Takže hráč B musí vyhrát všechny 3 následující hry</li>
<li><span class="item-marker" aria-hidden="true">–</span>V následujících třech hrách je osm stejně pravděpodobných výsledků:</li>
</ul></li>
</ul>

<div class="facsimile" style="width:34.069em" data-crop="17,354,1399,1469,1525" data-label-masks=""><img src="assets/sazba/p017-354-1399.webp" loading="lazy" width="1115" height="126" alt=""><span class="transcript">{(AAA), (AAB), (ABA), (ABB), (BAA), (BAB), (BBA), (BBB)}. – P(B vyhraje 1. a 2. a 3. příští hru) = P(BBB) = 1/8</span></div>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span>Pro výhru hráče A pak máme:</li>
</ul>

<div class="facsimile" style="width:27.286em" data-crop="17,499,1620,1392,1864" data-label-masks=""><img src="assets/sazba/p017-499-1620.webp" loading="lazy" width="893" height="244" alt=""><span class="transcript">P(A vyhraje 1. nebo 2. nebo 3. příští hru) = P(A vyhraje 1. hru) + P(A prohraje 1. a vyhraje 2. hru) + P(A prohraje 1. a 2. a vyhraje 3. hru) = P(A • •) + P(BA•) + P(BBA) = 4/8 + 2/8 + 1/8 = 7/8.</span></div>

<p>Tedy sázku by si měli rozdělit v poměru sedm dílů pro A a jeden díl pro B.</p>
