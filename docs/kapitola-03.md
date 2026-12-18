<a class="source-page" id="strana-28" href="assets/BI-PST-Textbook.pdf#page=28">Strana 28</a>

# 3 Náhodné veličiny {#section-3}

## 3.1 Definice náhodné veličiny, distribuční funkce {#subsection-3-1}

<p>Abychom mohli náhodné experimenty matematicky zpracovávat, je vhodné každému výsledku <em>ω</em> ∈ Ω přiřadit číslo. Vhodným přiřazením vybereme tu část informace, která je z našeho pohledu zajímavá.</p>

<div class="facsimile" style="width:40.914em" data-crop="28,235,595,1574,986" data-label-masks=""><img src="assets/sazba/p028-235-595.webp" loading="lazy" width="1339" height="391" alt=""><span class="transcript">Takové přiřazení lze provést mnoha způsoby. Budeme jej nazývat náhodnou veličinou a značit X, Y apod. ω1 ω2 X Prostor elemen- ω4 tárních jevů Ω R ω3</span></div>

<div class="admonition example"><p class="admonition-title">Příklady 3.2.</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> Počítání (indikátor) hlav při hodech mincí: <em>X</em>(hlava) = 1<em>, X</em>(orel) = 0.</li>
<li><span class="item-marker" aria-hidden="true">•</span> Moje výhra při hře s mincí: <em>X</em>(hlava) = 1<em>, X</em>(orel) = −1.</li>
<li><span class="item-marker" aria-hidden="true">•</span> Pro hráče na pokerovém turnaji je zajímavé kolik vyhrál v dané hře.</li>
<li><span class="item-marker" aria-hidden="true">•</span> Můžeme sledovat maximální hodnotu, která padla v <em>n</em> hodech kostkou.</li>
<li><span class="item-marker" aria-hidden="true">•</span> Můžeme měřit výšku náhodně vybraného člověka.</li>
</ul>

</div>

<div class="admonition example"><p class="admonition-title">Příklad 3.3 <span class="statement-name">(– minimum ze dvou hodů čtyřstranné kostky)<strong>.</strong></span></p>

<p>Dva hody čtyřstrannou kostkou (pravidelný čtyřstěn). Ω = {1<em>,</em> 2<em>,</em> 3<em>,</em> 4}<sup>2</sup><em>,</em><strong><em> ω</em></strong> = (<em>ω</em><sub>1</sub><em>, ω</em><sub>2</sub>).</p>

<p>Uvažujeme náhodnou veličinu <em>X</em>(<strong><em>ω</em></strong>) = min{<em>ω</em><sub>1</sub><em>, ω</em><sub>2</sub>}<em>.</em></p>

<div class="facsimile" style="width:29.517em" data-crop="28,286,1515,1252,2269" data-label-masks=""><img src="assets/sazba/p028-286-1515.webp" loading="lazy" width="966" height="754" alt=""><span class="transcript">X • • • • 4 • • • • 3 • • • • R • • • • 1 2 3 4 2 • • • • 1 2 3 4 1 P(X = 1) = P({ω ∈Ω: X(ω) = 1}) = = P({(1, 1), (1, 2), (1, 3), (1, 4), (2, 1), (3, 1), (4, 1)}) = 7 16. Podobně: P(X = 2) = P({(2, 2), (2, 3), (2, 4), (3, 2), (4, 2)}) = 5 16, P(X = 3) = P({(3, 3), (3, 4), (4, 3)}) = 3 16, P(X = 4) = P({(4, 4)}) = 1 16.</span></div>

</div>

<a class="source-page" id="strana-29" href="assets/BI-PST-Textbook.pdf#page=29">Strana 29</a>

<h3 class="topic-heading"><strong>Náhodná veličina a její rozdělení</strong></h3>

<div class="admonition definition"><p class="admonition-title">Definice 3.4.</p>

<div class="facsimile" style="width:40.914em" data-crop="29,235,411,1574,584" data-label-masks="8,3,140,36 140,3,158,36 158,3,216,36"><img src="assets/sazba/p029-235-411.webp" loading="lazy" width="1339" height="173" alt=""><span class="transcript">Náhodná veličina X na pravděpodobnostním prostoru (Ω, F, P) je funkce, která každému výsledku experimentu ω ∈Ω přiřadí hodnotu X(ω) ∈R a pro kterou platí podmínka měřitelnosti: {X ≤x} ∈ F, ∀x ∈R.</span></div>

<p>Poznámky:</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> Podrobněji pomocí vzoru množiny <em>X</em><sup>−</sup><sup>1</sup>(·) můžeme psát {<em>X</em> ≤ <em>x</em>} = {<em>X</em> ∈ (−∞<em>, x</em>]} = <em>X</em><sup>−</sup><sup>1</sup>((−∞<em>, x</em>]) = {<em>ω</em> ∈ Ω:<em> X</em>(<em>ω</em>) ∈ (−∞<em>, x</em>]} = {<em>ω</em> ∈ Ω:<em> X</em>(<em>ω</em>) ≤ <em>x</em>}.</li>
<li><span class="item-marker" aria-hidden="true">•</span> Podmínka měřitelnosti říká, že {<em>X</em> ≤ <em>x</em>} je náhodný jev, a proto jsme schopni počítat pravděpodobnosti P(<em>X</em> ≤ <em>x</em>), P(<em>X</em> =<em> x</em>), P(<em>X</em> ∈ (<em>a, b</em>)), atp.</li>
<li><span class="item-marker" aria-hidden="true">•</span> Bez této podmínky se neobejdeme, avšak v praxi ji obvykle nepotřebujeme ověřovat. Je potřebná především pro důkazy (a definice).</li>
</ul>

</div>

<div class="admonition definition"><p class="admonition-title">Definice 3.5.</p>

<p><em>Distribuční funkce</em> náhodné veličiny <em>X</em> je definovaná vztahem</p>

<div class="facsimile" style="width:9.075em" data-crop="29,756,1099,1053,1148" data-label-masks=""><img src="assets/sazba/p029-756-1099.webp" loading="lazy" width="297" height="49" alt=""><span class="transcript">FX(x) = P(X ≤x).</span></div>

<p>Distribuční funkce jednoznačně určuje <em>pravděpodobnostní rozdělení</em> náhodné veličiny.</p>

</div>

<h3 class="topic-heading"><strong>Distribuční funkce náhodné veličiny</strong></h3>

<p>Rozlišujeme mezi různými typy náhodných veličin.</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> Některé mohou nabývat jen izolovaných hodnot (např. 0 nebo 1 pro hlavu a orla při hodu mincí, hodnoty 1,...,6 při hodu kostkou).</li>
<li><span class="item-marker" aria-hidden="true">•</span> Některé mohou nabývat hodnot na spojité škále (např. váha novorozence, doba čekání na autobus,...).</li>
</ul>

<p>Takto dělíme náhodné veličiny na <em>diskrétní</em> a <em>spojité</em>. U diskrétních náhodných veličin nás zajímají pravděpodobnosti jednotlivých hodnot, u spojitých se zajímáme o pravděpodobnosti podintervalů. Nehledě na typ, distribuční funkce nám dá úplný popis chování náhodné veličiny. Pro jakékoliv číslo<em> x</em> umíme zjistit, s jakou pravděpodobností bude náhodná veličina<em> X</em> menší nebo rovna tomuto číslu. To nám umožňuje zodpovědět libovolné otázky o rovnostech či nerovnostech.</p>

<h3 class="topic-heading"><strong>Vlastnosti distribuční funkce</strong></h3>

<div class="admonition theorem"><p class="admonition-title">Věta 3.6.</p>

<p><em>Distribuční funkce F náhodné veličiny X má následující vlastnosti:</em></p>

<div class="facsimile" style="width:34.406em" data-crop="29,240,2043,1366,2261" data-label-masks=""><img src="assets/sazba/p029-240-2043.webp" loading="lazy" width="1126" height="218" alt=""><span class="transcript">i) F je neklesající: když x &lt; y, pak F(x) ≤F(y) ii) F “začíná v 0 a končí v 1”: lim x→−∞F(x) = 0 a lim x→∞F(x) = 1 iii) F je spojitá zprava: lim y→x+ F(y) = F(x).</span></div>

<a class="source-page" id="strana-30" href="assets/BI-PST-Textbook.pdf#page=30">Strana 30</a>

<div class="facsimile" style="width:24.781em" data-crop="30,499,329,1310,711" data-label-masks=""><img src="assets/sazba/p030-499-329.webp" loading="lazy" width="811" height="382" alt=""><span class="transcript">Graf obecné distribuční funkce 1 Hodnota FX je v horn´ı ˇc´asti skoku (spojitost zprava) -4 0 1 4 0</span></div>

</div>

<details class="proof"><summary>Důkaz.</summary>

<div class="facsimile" style="width:40.914em" data-crop="30,235,754,1574,879" data-label-masks="8,3,105,35"><img src="assets/sazba/p030-235-754.webp" loading="lazy" width="1339" height="125" alt=""><span class="transcript">i) Připomeňme si značení {X ≤x} = {ω ∈Ω: X(ω) ≤x}. Použijeme disjunktní rozklad {X ≤y} = {X ≤x} ∪ {x &lt; X ≤y},</span></div>

<p>proto</p>

<div class="facsimile" style="width:32.450em" data-crop="30,406,971,1468,1017" data-label-masks=""><img src="assets/sazba/p030-406-971.webp" loading="lazy" width="1062" height="46" alt=""><span class="transcript">F(y) = P(X ≤y) = P(X ≤x) + P(x &lt; X ≤y) ≥ P(X ≤x) = F(x).</span></div>

<ol class="reading-list" role="list">
<li><span class="item-marker">ii)</span> Pro jednoduchost uvedeme pouze náznak důkazu pomocí posloupnosti jevů <em>B</em><sub><em>n</em></sub> = {<em>X</em> ≤ −<em>n</em>}. Ta je pro <em>n</em> → ∞ klesající ve smyslu inkluze s průnikem rovným ∅, t.j. <em>B</em><sub><em>n</em></sub> ↘ ∅. Takže dle věty o spojitosti pravděpodobnosti dostáváme P(<em>B</em><sub><em>n</em></sub>) → P(∅) = 0. Pro důkaz druhého tvrzení stačí vzít posloupnost <em>A</em><sub><em>n</em></sub> = {<em>X</em> ≤ <em>n</em>} ↗ Ω a dle stejné věty získat P(<em>A</em><sub><em>n</em></sub>) → P(Ω) = 1.</li>
<li><span class="item-marker">iii)</span> Důkaz provedeme podobně jako v <em>ii)</em> (viz doporučená literatura).</li>
</ol>

<div class="facsimile" style="width:1.192em" data-crop="30,1534,1338,1573,1369" data-label-masks=""><img src="assets/sazba/p030-1534-1338.webp" loading="lazy" width="39" height="31" alt="Obrázek, strana 30"><span class="transcript"></span></div>

</details>

<div class="admonition note"><p class="admonition-title">Poznámky:</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> <em>F</em> je spojitá zprava, protože v její definici jsme povolili rovnost: <em>F</em>(<em>x</em>) = P(<em>X</em> ≤ <em>x</em>).</li>
<li><span class="item-marker" aria-hidden="true">•</span> Některé knihy používají P(<em>X &lt; x</em>) a jejich distribuční funkce je pak spojitá zleva.</li>
</ul>

</div>

<h3 class="topic-heading"><strong>Použití distribuční funkce</strong></h3>

<div class="admonition theorem"><p class="admonition-title">Lemma 3.7.</p>

<p><em>Pomocí distribuční funkce F náhodné veličiny X můžeme vyjádřit:</em></p>

<div class="facsimile" style="width:22.642em" data-crop="30,240,1788,981,2075" data-label-masks=""><img src="assets/sazba/p030-240-1788.webp" loading="lazy" width="741" height="287" alt=""><span class="transcript">i) P(X &gt; x) = 1 −F(x), ii) P(X ∈(x, y]) = P(x &lt; X ≤y) = F(y) −F(x), iii) P(X &lt; x) = lim y→x−F(y), iv) P(X = x) = F(x) −lim y→x−F(y).</span></div>

</div>

<details class="proof"><summary>Důkaz.</summary>

<div class="facsimile" style="width:40.914em" data-crop="30,235,2099,1574,2182" data-label-masks="8,3,105,36"><img src="assets/sazba/p030-235-2099.webp" loading="lazy" width="1339" height="83" alt=""><span class="transcript">i) Pro každé x lze sestavit disjunktní rozklad Ω = {X &gt; x} ∪ {X ≤x}, čili {X &gt; x} = {X ≤x}C.</span></div>

<ol class="reading-list" role="list">
<li><span class="item-marker">ii)</span> Viz důkaz bodu <em>i)</em> předchozí věty.</li>
</ol>

<a class="source-page" id="strana-31" href="assets/BI-PST-Textbook.pdf#page=31">Strana 31</a>

<ol class="reading-list" role="list">
<li><span class="item-marker">iii)</span> Viz literatura. Idea důkazu pomocí neklesající posloupnosti a věty o spojitosti pravdě&shy;podobnosti:</li>
</ol>

<div class="facsimile" style="width:37.522em" data-crop="31,323,449,1551,495" data-label-masks=""><img src="assets/sazba/p031-323-449.webp" loading="lazy" width="1228" height="46" alt=""><span class="transcript">{X ≤x −1/n} ↗ {X &lt; x} ⇒ F(x −1/n) = P(X ≤x −1/n) →P(X &lt; x).</span></div>

<ol class="reading-list" role="list">
<li><span class="item-marker">iv)</span> {<em>X</em> ≤<em>x</em>}={<em>X &lt;x</em>} ∪ {<em>X</em> =<em>x</em>} je disjunktní rozklad. Proto P(<em>X</em> =<em>x</em>) = P(<em>X</em> ≤<em>x</em>) − P(<em>X &lt;</em></li>
</ol>

<div class="facsimile" style="width:38.897em" data-crop="31,300,575,1573,649" data-label-masks=""><img src="assets/sazba/p031-300-575.webp" loading="lazy" width="1273" height="74" alt=""><span class="transcript">x).</span></div>

</details>

<h3 class="topic-heading"><strong>Typy náhodných veličin a jejich distribuční funkce</strong></h3>

<div class="facsimile" style="width:40.547em" data-crop="31,247,798,1574,1468" data-label-masks=""><img src="assets/sazba/p031-247-798.webp" loading="lazy" width="1327" height="670" alt=""><span class="transcript">Spojit´a n´ahodn´a veliˇcina Diskr´etn´ı n´ahodn´a veliˇcina 1 1 FX(x) FX(x) 0 0 x x Sm´ıˇsen´a n´ahodn´a veliˇcina 1 FX(x) 0 x</span></div>

## 3.2 Diskrétní náhodné veličiny {#subsection-3-2}

<div class="admonition definition"><p class="admonition-title">Definice 3.8.</p>

<p>Náhodná veličina<em> X</em> se nazývá<em> diskrétní</em>, jestliže nabývá pouze hodnot z nějaké nejvýše spočetné množiny {<em>x</em><sub>1</sub><em>, x</em><sub>2</sub><em>, . . .</em> }. <em>Pravděpodobnosti možných hodnot</em> náhodné veličiny <em>X</em> jsou</p>

<div class="facsimile" style="width:12.558em" data-crop="31,699,1734,1110,1783" data-label-masks=""><img src="assets/sazba/p031-699-1734.webp" loading="lazy" width="411" height="49" alt=""><span class="transcript">P(X = xk), k = 1, 2, ....</span></div>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> Nenulovou pravděpodobnost mají pouze hodnoty <em>x</em><sub><em>k</em></sub>, kterých náh. vel. <em>X</em> nabývá.</li>
<li><span class="item-marker" aria-hidden="true">•</span> Pravděpodobnost P(<em>X</em> = <em>x</em>) lze chápat jako funkci <em>x</em>, kterou pak nazýváme <em>pravděpo&shy;dobnostní funkcí</em> nebo <em>diskrétní hustotou</em> náhodné veličiny <em>X</em>.</li>
</ul>

<p><em>Distribuční funkce diskrétní</em> náhodné veličiny <em>X</em> má tvar</p>

<div class="facsimile" style="width:17.997em" data-crop="31,610,2058,1199,2147" data-label-masks=""><img src="assets/sazba/p031-610-2058.webp" loading="lazy" width="589" height="89" alt=""><span class="transcript">X FX(x) = P(X ≤x) = P(X = xk). k: xk≤x</span></div>

<p><em>F</em><sub><em>X</em></sub>(<em>x</em>) má“stoupající” skoky v bodech<em> x</em><sub><em>k</em></sub> a mezi nimi je konstantní. V<em> x</em><sub><em>k</em></sub> má<em> F</em><sub><em>X</em></sub> hodnotu již“na vyšší části skoku” (spojitost zprava). Velikost skoku v bodě <em>x</em><sub><em>k</em></sub> je P(<em>X</em> =<em> x</em><sub><em>k</em></sub>).</p>

</div>

<a class="source-page" id="strana-32" href="assets/BI-PST-Textbook.pdf#page=32">Strana 32</a>

<div class="admonition example"><p class="admonition-title">Příklad 3.9 <span class="statement-name">(– hod dvěma mincemi)<strong>.</strong></span></p>

<p>Prostor elementárních jevů je</p>

<p>Ω = {(H<em>,</em> H)<em>,</em> (H<em>,</em> O)<em>,</em> (O<em>,</em> H)<em>,</em> (O<em>,</em> O)}. Nechť náhodná veličina <em>X</em> určuje počet hlav ve dvou hodech. Distribuční funkce <em>F</em><sub><em>X</em></sub>(<em>x</em>) = P(<em>X</em> ≤ <em>x</em>):</p>

<div class="facsimile" style="width:20.869em" data-crop="32,565,475,1248,738" data-label-masks=""><img src="assets/sazba/p032-565-475.webp" loading="lazy" width="683" height="263" alt=""><span class="transcript">FX • H • • • 3/4 1 • O • H • O 1/4 0 1 2 x</span></div>

<p>Distribuční funkce <em>F</em><sub><em>X</em></sub> = P(<em>X</em> ≤ <em>x</em>) má tvar</p>

<div class="facsimile" style="width:31.319em" data-crop="32,396,825,1421,1409" data-label-masks=""><img src="assets/sazba/p032-396-825.webp" loading="lazy" width="1025" height="584" alt=""><span class="transcript">     0 pro x &lt; 0 P(∅) 1/4 pro 0 ≤x &lt; 1 P({(O, O)}) 3/4 pro 1 ≤x &lt; 2 P({(O, O), (H, O), (O, H)}) 1 pro 2 ≤x P(Ω). FX(x) =     Graf pravděpodobností P(X = xk) a distribuční funkce FX(x) P(X = x) FX • • 1 3/4 1 • • • 1/4 1/2 • 1/4 0 1 2 x 0 1 2 x</span></div>

</div>

<h3 class="topic-heading"><strong>Vztah pravděpodobností a distribuční funkce</strong></h3>

<div class="facsimile" style="width:40.914em" data-crop="32,235,1494,1574,1802" data-label-masks=""><img src="assets/sazba/p032-235-1494.webp" loading="lazy" width="1339" height="308" alt=""><span class="transcript">Platí tzv. normalizační podmínka, kterou musíme ověřit při přiřazování pravděpodobností hodnotám xk: X P(X = xk) = 1. all xk Obecně k výpočtu P(X ∈B), B ⊂R stačí znát pravděpodobnosti hodnot: X P({X ∈B}) = P(X = xk). xk∈B</span></div>

<p>Pro řady s nezápornými členy nezáleží na pořadí sčítanců. Proto výše uvedené řady mů&shy;žeme sčítat přes všechny možné hodnoty veličiny <em>X</em> bez předepsaného pořadí. Všimněte si navíc, že P(<em>X</em> =<em> x</em>)<em> &gt;</em> 0 platí pouze pro konečně či spočetně mnoho <em>x</em>. <em>Rozdělení X</em> je ekvivalentně určeno pomocí <em>F</em><sub><em>X</em></sub> či P(<em>X</em> =<em> x</em><sub><em>k</em></sub>)<em>, k</em> = 1<em>,</em> 2<em>, ...</em>:</p>

<p>Předpokládejme rostoucí řazení hodnot <em>x</em><sub>1</sub> <em>&lt; x</em><sub>2</sub> <em>&lt; x</em><sub>3</sub> <em>&lt; . . .</em> veličiny <em>X</em>. Potom</p>

<div class="facsimile" style="width:15.431em" data-crop="32,652,2026,1157,2076" data-label-masks=""><img src="assets/sazba/p032-652-2026.webp" loading="lazy" width="505" height="50" alt=""><span class="transcript">P(X = xk) = FX(xk) −FX(xk−1).</span></div>

<p>Výpočet pravděpodobností P(<em>X</em> =<em> x</em><sub><em>k</em></sub>): Shromáždíme všechny <em>ω</em> pro které <em>X</em>(<em>ω</em>) =<em> x</em><sub><em>k</em></sub> a sečteme jejich pravděpodobnosti. Výpočet distribuční funkce <em>F</em><sub><em>X</em></sub>(<em>x</em>) = P(<em>X</em> ≤ <em>x</em>): Shromáždíme všechny <em>ω</em> pro které <em>X</em>(<em>ω</em>) ≤ <em>x</em> a sečteme jejich pravděpodobnosti.</p>

<a class="source-page" id="strana-33" href="assets/BI-PST-Textbook.pdf#page=33">Strana 33</a>

<h3 class="topic-heading">Příklady diskrétních náhodných veličin</h3>

<div class="admonition note"><p class="admonition-title">Poznámka 3.10.</p>

<p>Náhodná veličina <em>X</em> může být diskrétní, i když samotný prostor elementár&shy;ních jevů diskrétní není.</p>

</div>

<div class="admonition example"><p class="admonition-title">Příklad 3.11.</p>

<div class="facsimile" style="width:20.594em" data-crop="33,235,517,909,572" data-label-masks="8,9,129,41 129,9,141,41 141,9,219,41"><img src="assets/sazba/p033-235-517.webp" loading="lazy" width="674" height="55" alt=""><span class="transcript">Házení šipek do terče T ⊂R2:</span></div>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> Terč může být rozdělen na různé části. Obvykle soustředná mezikruží, označená</li>
</ul>

<p>např. <em>T</em><sub>1</sub><em>, T</em><sub>2</sub><em>, T</em><sub>3</sub><em>, T</em><sub>4</sub><em>, T</em><sub>5</sub>.</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> Pak můžeme uvažovat diskrétní náhodnou veličinu <em>X</em>, která určuje počet bodů za pří&shy;slušnou trefu.</li>
<li><span class="item-marker" aria-hidden="true">•</span> Např. <em>X</em>(<em>ω</em>) = 10 pro <em>ω</em> ∈ <em>T</em><sub>5</sub>, <em>X</em>(<em>ω</em>) = 5 pro <em>ω</em> ∈ <em>T</em><sub>4</sub> a <em>X</em>(<em>ω</em>) =<em> i</em> pro <em>ω</em> ∈ <em>T</em><sub><em>i</em></sub>, <em>i</em> = 3<em>,</em> 2<em>,</em> 1.</li>
</ul>

</div>

<div class="admonition example"><p class="admonition-title">Příklad 3.12 <span class="statement-name">(– minimum ze dvou hodů čtyřstranné kostky, pokračování)<strong>.</strong></span></p>

<p><em>X</em> = min{první hod<em>,</em> druhý hod} :</p>

<div class="facsimile" style="width:32.786em" data-crop="33,286,1056,1359,2246" data-label-masks=""><img src="assets/sazba/p033-286-1056.webp" loading="lazy" width="1073" height="1190" alt=""><span class="transcript">X • • • • 4 • • • • 3 • • • • R • • • • 1 2 3 4 2 • • • • 1 2 3 4 1 Pravděpodobosti hodnot: pX 7/16 • • • • 4 5/16 • • • • 3 3/16 • • • • 2 1/16 • • • • 1 2 3 4 1 x 1 2 3 4 FX Distribuční funkce: 1 15 16 12 16 • • • • 4 • • • • 3 7 16 • • • • 2 • • • • 1 2 3 4 1 x 1 2 3 4</span></div>

</div>

<a class="source-page" id="strana-34" href="assets/BI-PST-Textbook.pdf#page=34">Strana 34</a>

<h3 class="topic-heading">Příklady diskrétních náhodných veličin</h3>

<div class="admonition example"><p class="admonition-title">Příklad 3.13.</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> <em>Bernoulliho</em> (Alternativní) rozdělení s parametrem <em>p</em>, 0 ≤ <em>p</em> ≤ 1, <em>X</em> ∼ Be(<em>p</em>) nebo <em>X</em> ∼ Alt(<em>p</em>): (Jeden hod nevyváženou mincí.)</li>
</ul>

<div class="facsimile" style="width:13.597em" data-crop="34,723,535,1168,576" data-label-masks=""><img src="assets/sazba/p034-723-535.webp" loading="lazy" width="445" height="41" alt=""><span class="transcript">P(X = 1) = p, P(X = 0) = 1 −p.</span></div>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> <em>Binomické</em> rozdělení s parametrem <em>p</em>, 0 ≤ <em>p</em> ≤ 1, <em>X</em> ∼ Binom(<em>n, p</em>): (Počet hlav v <em>n</em> hodech nevyváženou mincí.)</li>
</ul>

<div class="facsimile" style="width:12.039em" data-crop="34,748,673,1142,753" data-label-masks=""><img src="assets/sazba/p034-748-673.webp" loading="lazy" width="394" height="80" alt=""><span class="transcript">  n k pk(1 −p)n−k. P(X = k) =</span></div>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> <em>Geometrické</em> rozdělení s parametrem <em>p</em> ∈ (0<em>,</em> 1), <em>X</em> ∼ Geom(<em>p</em>): (Počet hodů nevyváženou mincí než padne první hlava.)</li>
</ul>

<div class="facsimile" style="width:14.239em" data-crop="34,710,848,1176,894" data-label-masks=""><img src="assets/sazba/p034-710-848.webp" loading="lazy" width="466" height="46" alt=""><span class="transcript">P(X = k) = (1 −p)k−1p, k = 1, 2, . . .</span></div>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> <em>Poissonovo</em> rozdělení s parametrem <em>λ &gt;</em> 0, <em>X</em> ∼ Poisson(<em>λ</em>): (V jistém smyslu limita binomického pro <em>n</em> → ∞.)</li>
</ul>

<div class="facsimile" style="width:13.261em" data-crop="34,726,990,1160,1070" data-label-masks=""><img src="assets/sazba/p034-726-990.webp" loading="lazy" width="434" height="80" alt=""><span class="transcript">P(X = k) = λk k! e−λ, k = 0, 1, 2, . . .</span></div>

<p>Podrobně prostudujeme později.</p>

</div>

## 3.3 Spojité náhodné veličiny, hustota {#subsection-3-3}

<h3 class="topic-heading"><strong>Spojité náhodné veličiny – motivace</strong></h3>

<p>V některých případech nabývá náhodná veličina<em> nespočetně mnoha</em> možných hodnot. Tato situace nastává při práci se <em>spojitými modely</em> – měření času, vzdálenosti, souřadnic apod. Ne&shy;můžeme přiřadit kladnou pravděpodobnost P(<em>X</em> = <em>x</em>) každé hodnotě, protože by se nespo&shy;četné množství takových pravděpodobností nasčítalo na nekonečno. Proto přisuzujeme každé izolované hodnotě <em>nulovou pravděpodobnost</em> (intuitivně je např. nekonečně málo pravděpo&shy;dobné, že budeme čekat na autobus přesně 3 : 00 : 00<em>...</em> minut). Místo toho potřebujeme způsob, jak měřit pravděpodobnosti <em>intervalů</em>. Vzpomeňme si na případ Romea a Julie, kde každý z nich přijde v náhodný čas, rovnoměrně zvolený z jednohodinového intervalu. Často potřebujeme i nerovnoměrná rozdělení hodnot.</p>

<div class="admonition definition"><p class="admonition-title">Definice 3.14.</p>

<div class="facsimile" style="width:40.914em" data-crop="34,235,1652,1574,1871" data-label-masks="8,2,140,35 140,2,157,35 157,2,234,35"><img src="assets/sazba/p034-235-1652.webp" loading="lazy" width="1339" height="219" alt=""><span class="transcript">Náhodná veličina X se nazývá (absolutně) spojitá, jestliže existuje nezá- porná funkce fX taková, že pro každé x ∈R můžeme distribuční funkci FX vyjádřit jako x Z FX(x) = fX(t) dt. −∞</span></div>

<p>Funkci <em>f</em><sub><em>X</em></sub> v takovém případě nazýváme <em>hustotou pravděpodobnosti</em> náhodné veličiny <em>X</em>.</p>

<div class="facsimile" style="width:21.328em" data-crop="34,550,1937,1248,2206" data-label-masks=""><img src="assets/sazba/p034-550-1937.webp" loading="lazy" width="698" height="269" alt=""><span class="transcript">FX(x) = P(X x) Hustota fX(x) x</span></div>

<p><em>Distribuční funkce</em> spojité náhodné veličiny je <em>spojitá</em>.</p>

</div>

<a class="source-page" id="strana-35" href="assets/BI-PST-Textbook.pdf#page=35">Strana 35</a>

<h3 class="topic-heading"><strong>Vlastnosti spojitých náhodných veličin</strong></h3>

<div class="admonition theorem"><p class="admonition-title">Věta 3.15.</p>

<p><em>Pro hustotu f</em><sub><em>X</em></sub> <em>spojité náhodné veličiny X platí:</em></p>

<div class="facsimile" style="width:40.761em" data-crop="35,240,495,1574,1147" data-label-masks=""><img src="assets/sazba/p035-240-495.webp" loading="lazy" width="1334" height="652" alt=""><span class="transcript">+∞ Z fX(x)dx = 1 (normalizační podmínka), i) −∞ ii) P(X = x) = 0 pro všechna x ∈R, iii) fX(x) = dFX dx (x) v bodech, kde FX má derivaci, b Z iv) P(a &lt; X ≤b) = fX(x) dx = FX(b) −FX(a), a Z fX(x)dx pro všechny B v Borelovské σ-algebře na R, (tzn. množiny v) P(X ∈B) = B {X ∈B} jsou měřitelné), tj. pro všechny „ běžné “ množiny.</span></div>

<p>Důsledky:</p>

<div class="facsimile" style="width:14.606em" data-crop="35,275,1262,753,1308" data-label-masks=""><img src="assets/sazba/p035-275-1262.webp" loading="lazy" width="478" height="46" alt=""><span class="transcript">• P(X ≤x) = P(X &lt; x) – z ii)</span></div>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> <em>f</em><sub><em>X</em></sub>(<em>x</em>)d<em>x</em> ≈ P(<em>x &lt; X &lt; x</em> + d<em>x</em>) pro d<em>x &lt;&lt;</em> 1 – z <em>iv)</em></li>
</ul>

<div class="facsimile" style="width:1.864em" data-crop="35,431,1419,492,1447" data-label-masks=""><img src="assets/sazba/p035-431-1419.webp" loading="lazy" width="61" height="28" alt=""><span class="transcript">+∞</span></div>

</div>

<details class="proof"><summary>Důkaz.</summary>

<div class="facsimile" style="width:20.472em" data-crop="35,235,1446,905,1548" data-label-masks="8,20,105,52"><img src="assets/sazba/p035-235-1446.webp" loading="lazy" width="670" height="102" alt=""><span class="transcript">Z fX(x)dx = lim x→+∞FX(x) = 1.  i) −∞</span></div>

<ol class="reading-list" role="list">
<li><span class="item-marker">ii)</span> Ze spojitosti distribuční funkce spojitého rozdělení a z předchozí věty: P(<em>X</em> = <em>x</em>) =</li>
</ol>

<div class="facsimile" style="width:10.419em" data-crop="35,300,1617,641,1681" data-label-masks=""><img src="assets/sazba/p035-300-1617.webp" loading="lazy" width="341" height="64" alt=""><span class="transcript">F(x) −lim y→x−F(y) = 0.</span></div>

<ol class="reading-list" role="list">
<li><span class="item-marker">iii)</span> Plyne z vlastností derivace a integrálu (základní věta integrálního počtu).</li>
</ol>

<div class="facsimile" style="width:34.283em" data-crop="35,244,1790,1366,1919" data-label-masks=""><img src="assets/sazba/p035-244-1790.webp" loading="lazy" width="1122" height="129" alt=""><span class="transcript">b Z a Z b Z iv) P(a &lt; X ≤b) = F(b) −F(a) = fX(x)dx − fX(x)dx = fX(x)dx. a −∞ −∞</span></div>

<ol class="reading-list" role="list">
<li><span class="item-marker">v)</span> Z vlastností Lebesgueova integrálu – pokročilé, viz doporučená literatura.</li>
</ol>

<div class="facsimile" style="width:1.192em" data-crop="35,1534,1995,1573,2026" data-label-masks=""><img src="assets/sazba/p035-1534-1995.webp" loading="lazy" width="39" height="31" alt="Obrázek, strana 35"><span class="transcript"></span></div>

</details>

<ol class="reading-list" role="list">
<li><span class="item-marker">iii)</span> (První) základní věta integrálního počtu (first fundamental theorem of calculus).</li>
<li><span class="item-marker">iv)</span> (Druhá) základní věta integrálního počtu, Newtonův vzorec, Newton-Leibnizův vzorec (second fundamental theorem of calculus).</li>
</ol>

<a class="source-page" id="strana-36" href="assets/BI-PST-Textbook.pdf#page=36">Strana 36</a>

<h3 class="topic-heading"><strong>Vztah hustoty a pravděpodobnosti</strong></h3>

<p>Zopakujme a ilustrujme důležitou vlastnost hustoty (spojité náhodné veličiny):</p>

<div class="facsimile" style="width:21.328em" data-crop="36,550,413,1248,847" data-label-masks=""><img src="assets/sazba/p036-550-413.webp" loading="lazy" width="698" height="434" alt=""><span class="transcript">Hustota fX(x) P(a &lt; X b) b a b Z P(a &lt; X ≤b) = fX(t) dt = F(b) −F(a) a</span></div>

<p>Všimněme si, že u <em>spojitých</em> náhodných veličin nezáleží, jestli jsou nerovnosti ostré, nebo neostré:</p>

<div class="facsimile" style="width:28.753em" data-crop="36,434,929,1375,976" data-label-masks=""><img src="assets/sazba/p036-434-929.webp" loading="lazy" width="941" height="47" alt=""><span class="transcript">P(a &lt; X ≤b) = P(a ≤X ≤b) = P(a ≤X &lt; b) = P(a &lt; X &lt; b).</span></div>

<h3 class="topic-heading"><strong>Romeo, Julie a rovnoměrné rozdělení</strong></h3>

<div class="admonition example"><p class="admonition-title">Příklad 3.16 <span class="statement-name">(– rozdělení příchodu na sraz)<strong>.</strong></span></p>

<p>Označme dobu, kdy přijde Romeo na místo srazu, jako náhodnou veličinu<em> X</em>. Předpokládejme, že je<em> X rovnoměrně rozdělená</em> na intervalu [0<em>,</em> 1], tedy že její hustota je na tomto intervalu konstatní a jinde nulová.</p>

<div class="facsimile" style="width:40.914em" data-crop="36,235,1226,1574,1599" data-label-masks=""><img src="assets/sazba/p036-235-1226.webp" loading="lazy" width="1339" height="373" alt=""><span class="transcript">( c pro x ∈[0, 1] 0 jinak. fX(x) = Čemu se musí rovnat konstanta c, aby se skutečně jednalo o hustotu? Z normalizační pod- mínky víme, že plocha pod grafem hustoty musí být jednotková, resp. hustota se musí nain- tegrovat na jedničku: ∞ Z 1 Z 0 c · dx = [c · x]1 fX(x)dx = 0 = c = 1, −∞</span></div>

<p>tedy konstanta <em>c</em> musí být rovna jedné.</p>

</div>

<div class="admonition example"><p class="admonition-title">Příklad 3.16 <span class="statement-name">(– rozdělení příchodu na sraz, pokračování)<strong>.</strong></span></p>

<p>Hustota rovnoměrného rozdělení na intervalu [0<em>,</em> 1]:</p>

<div class="facsimile" style="width:21.358em" data-crop="36,550,1764,1249,2215" data-label-masks=""><img src="assets/sazba/p036-550-1764.webp" loading="lazy" width="699" height="451" alt=""><span class="transcript">0.0 0.2 0.4 0.6 0.8 1.0 1.2 0.0 0.2 0.4 0.6 0.8 1.0</span></div>

</div>

<a class="source-page" id="strana-37" href="assets/BI-PST-Textbook.pdf#page=37">Strana 37</a>

<div class="admonition example"><p class="admonition-title">Příklad 3.16 <span class="statement-name">(– rozdělení příchodu na sraz, pokračování)<strong>.</strong></span></p>

<p>Jaká je pravděpodobnost, že Ro&shy;meo přijde mezi 12:15 a 12:45? Pravděpodobnosti týkající se intervalů získáme jako příslušnou plochu pod grafem hustoty:</p>

<div class="facsimile" style="width:15.950em" data-crop="37,640,505,1162,640" data-label-masks=""><img src="assets/sazba/p037-640-505.webp" loading="lazy" width="522" height="135" alt=""><span class="transcript">3/4 Z 1/4 1dx = [x]3/4 1/4 = 3/4 −1/4 = 1/2.</span></div>

<div class="facsimile" style="width:16.164em" data-crop="37,635,700,1164,1042" data-label-masks=""><img src="assets/sazba/p037-635-700.webp" loading="lazy" width="529" height="342" alt=""><span class="transcript">0.0 0.2 0.4 0.6 0.8 1.0 1.2 0.0 0.2 0.4 0.6 0.8 1.0</span></div>

</div>

<h3 class="topic-heading"><strong>Romeo, Julie a nerovnoměrné rozdělení</strong></h3>

<div class="admonition example"><p class="admonition-title">Příklad 3.17 <span class="statement-name">(– rozdělení příchodu na sraz, pokračování)<strong>.</strong></span></p>

<p>Co když se příchody Julie na sraz řídí rozdělením s hustotou</p>

<div class="facsimile" style="width:16.164em" data-crop="37,635,1358,1164,1896" data-label-masks=""><img src="assets/sazba/p037-635-1358.webp" loading="lazy" width="529" height="538" alt=""><span class="transcript">    4y pro y ∈[0, 1/2] 4 −4y pro y ∈[1/2, 1] 0 jinak. fY (y) =    0.0 0.5 1.0 1.5 2.0 0.0 0.2 0.4 0.6 0.8 1.0</span></div>

<p>Jaká je pravděpodobnost, že Julie přijde mezi 12:15 a 12:45?</p>

</div>

<div class="admonition example"><p class="admonition-title">Příklad 3.17 <span class="statement-name">(– rozdělení příchodu na sraz, pokračování)<strong>.</strong></span></p>

<p>Jaká je pravděpodobnost, že Julie přijde mezi 12:15 a 12:45? Pravděpodobnosti týkající se intervalů získáme jako příslušnou plochu pod grafem hustoty:</p>

<div class="facsimile" style="width:10.817em" data-crop="37,724,2122,1078,2258" data-label-masks=""><img src="assets/sazba/p037-724-2122.webp" loading="lazy" width="354" height="136" alt=""><span class="transcript">3/4 Z 1/4 fY (y)dy = ... = 3/4.</span></div>

<a class="source-page" id="strana-38" href="assets/BI-PST-Textbook.pdf#page=38">Strana 38</a>

<div class="facsimile" style="width:16.164em" data-crop="38,635,327,1164,668" data-label-masks=""><img src="assets/sazba/p038-635-327.webp" loading="lazy" width="529" height="341" alt=""><span class="transcript">0.0 0.5 1.0 1.5 2.0 0.0 0.2 0.4 0.6 0.8 1.0</span></div>

<p>Pozor, při nerovnoměrném rozdělení příchodů už pravděpodobnost, že se potkají, nelze najít geometricky.</p>

</div>

## 3.4 Funkce náhodné veličiny {#subsection-3-4}

<p>Pro náhodnou veličinu<em> X</em>, jejíž<em> rozdělení známe</em>, se často zajímáme o<em> rozdělení</em> hodnot nějakým způsobem <em>vypočtených</em> z hodnot veličiny <em>X</em>, tedy <em>Y</em> =<em> g</em>(<em>X</em>).</p>

<div class="admonition example"><p class="admonition-title">Příklad 3.18 <span class="statement-name">(– lineární transformace)<strong>.</strong></span></p>

<p>Je-li<em> X</em> náhodně změřená teplota ve stupních Celsia (<sup>◦</sup>C), pak</p>

<div class="facsimile" style="width:7.181em" data-crop="38,787,1055,1022,1101" data-label-masks=""><img src="assets/sazba/p038-787-1055.webp" loading="lazy" width="235" height="46" alt=""><span class="transcript">Y = 1.8 X + 32</span></div>

<p>je odpovídající náhodná teplota ve stupních Fahrenheita (<sup>◦</sup>F).</p>

<p>Formálně (detailně) píšeme <em>Y</em> (<em>ω</em>) = 1<em>.</em>8<em> X</em>(<em>ω</em>) + 32<em>,</em> kde <em>ω</em> ∈ Ω je výsledek experimentu.</p>

<p>V případě <em>diskrétní</em> náhodné veličiny <em>X</em> je situace relativně jednoduchá:</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> <em>Y</em> =<em> g</em>(<em>X</em>) je vždy náhodná veličina.</li>
<li><span class="item-marker" aria-hidden="true">•</span> Rozdělení náhodné veličiny <em>Y</em> =<em> g</em>(<em>X</em>) je vždy diskrétní.</li>
</ul>

<p>Pokud <em>X</em> je <em>spojitá</em> náhodná veličina, nastávají následující komplikace:</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> Může se stát, že <em>Y</em> = <em>g</em>(<em>X</em>) vůbec není náhodná veličina. Proto je třeba předpokládat <em>měřitelnost g</em>.</li>
<li><span class="item-marker" aria-hidden="true">•</span> Navíc rozdělení náhodné veličiny <em>Y</em> =<em> g</em>(<em>X</em>) může být diskrétní, spojité či smíšené.</li>
</ul>

</div>

<h3 class="topic-heading"><strong>Funkce diskrétní náhodné veličiny</strong></h3>

<div class="admonition theorem"><p class="admonition-title">Lemma 3.19</p>

<div class="facsimile" style="width:40.914em" data-crop="38,235,1785,1574,1948" data-label-masks="8,7,128,40 128,7,143,40 143,7,210,40"><img src="assets/sazba/p038-235-1785.webp" loading="lazy" width="1339" height="163" alt=""><span class="transcript">(– funkce diskrétní náhodné veličiny.). Mějme funkci g : R →R a diskrétní náhodnou veličinu X. Funkci náhodné veličiny Y = g(X) definujeme vztahem Y (ω) = g(X)(ω) = g(X(ω)),</span></div>

<p><em>pro každý výsledek experimentu ω</em> ∈ Ω<em>.</em></p>

<p><em>Pak Y</em> =<em> g</em>(<em>X</em>) <em>je také</em> <strong><em>diskrétní</em> <em>náhodná</em> <em>veličina</em></strong> <em>s pravděpodobnostmi hodnot</em></p>

<div class="facsimile" style="width:21.358em" data-crop="38,555,2090,1254,2181" data-label-masks=""><img src="assets/sazba/p038-555-2090.webp" loading="lazy" width="699" height="91" alt=""><span class="transcript">X P(X = xk) P(Y = y) = P(g(X) = y) = k: g(xk)=y</span></div>

<p>V minulém příkladě <em>Y</em> (<em>ω</em>) =<em> g</em>(<em>X</em>)(<em>ω</em>) = (1<em>.</em>8<em> X</em> + 32)(<em>ω</em>) = 1<em>.</em>8<em> X</em>(<em>ω</em>) + 32<em>.</em></p>

</div>

<a class="source-page" id="strana-39" href="assets/BI-PST-Textbook.pdf#page=39">Strana 39</a>

<details class="proof"><summary>Důkaz.</summary>

<div class="facsimile" style="width:40.883em" data-crop="39,235,341,1573,486" data-label-masks="8,2,105,35"><img src="assets/sazba/p039-235-341.webp" loading="lazy" width="1338" height="145" alt=""><span class="transcript">Rozdělení g(X) získáme ze (spočetného) disjunktního rozkladu [ {g(X) = y} = {X = xk}. k: g(xk)=y</span></div>

</details>

<div class="admonition example"><p class="admonition-title">Příklad 3.20.</p>

<p>Uvažujme náhodnou veličinu <em>X</em> s rozdělením v tabulce níže. Najděte rozdělení <em>Y</em> = <em>X</em><sup>2</sup>.</p>

<div class="facsimile" style="width:17.875em" data-crop="39,612,592,1197,680" data-label-masks=""><img src="assets/sazba/p039-612-592.webp" loading="lazy" width="585" height="88" alt=""><span class="transcript">x -3 -1 0 1 3 P(X = x) 0.2 0.2 0.45 0.05 0.1</span></div>

<p>Upravíme si původní tabulku:</p>

<div class="facsimile" style="width:17.875em" data-crop="39,612,751,1197,889" data-label-masks=""><img src="assets/sazba/p039-612-751.webp" loading="lazy" width="585" height="138" alt=""><span class="transcript">x -3 -1 0 1 3 P(X = x) 0.2 0.2 0.45 0.05 0.1 x2 9 1 0 1 9</span></div>

<p>Vidíme, že <em>Y</em> =<em> X</em><sup>2</sup> nabývá hodnot 0, 1 a 9. Snadno spočteme</p>

<div class="facsimile" style="width:30.953em" data-crop="39,398,957,1411,1213" data-label-masks=""><img src="assets/sazba/p039-398-957.webp" loading="lazy" width="1013" height="256" alt=""><span class="transcript">P(Y = 0) = P(X2 = 0) = X P(X = x) = P(X = 0) = 0.45 x: x2=0 P(Y = 1) = P(X2 = 1) = X P(X = x) = P(X = −1) + P(X = 1) = 0.25 x: x2=1 P(Y = 9) = P(X2 = 9) = X P(X = x) = P(X = −3) + P(X = 3) = 0.3. x: x2=9</span></div>

</div>

<h3 class="topic-heading"><strong>Funkce obecné náhodné veličiny</strong></h3>

<div class="admonition theorem"><p class="admonition-title">Lemma 3.21</p>

<div class="facsimile" style="width:40.914em" data-crop="39,235,1306,1574,1434" data-label-masks="8,7,128,40 128,7,143,40 143,7,210,40"><img src="assets/sazba/p039-235-1306.webp" loading="lazy" width="1339" height="128" alt=""><span class="transcript">(– funkce obecné náhodné veličiny.). Mějme funkci g : R →R a libovolnou náhodnou veličinu X na (Ω, F, P). Pokud funkce g je měřitelná, pak Y = g(X) je také náhodná veličina na (Ω, F, P).</span></div>

</div>

<div class="admonition note"><p class="admonition-title">Poznámka:</p>

<div class="facsimile" style="width:40.914em" data-crop="39,235,1451,1574,1545" data-label-masks="8,7,164,40"><img src="assets/sazba/p039-235-1451.webp" loading="lazy" width="1339" height="94" alt=""><span class="transcript">Funkce g je měřitelná, pokud množina {x ∈R : g(x) ≤y} patří do Borelovské σ-algebry B na R pro každé y ∈R.</span></div>

</div>

<details class="proof"><summary>Důkaz.</summary>

<div class="facsimile" style="width:40.914em" data-crop="39,235,1563,1574,1860" data-label-masks="8,3,105,35"><img src="assets/sazba/p039-235-1563.webp" loading="lazy" width="1339" height="297" alt=""><span class="transcript">Důkaz, že Y = g(X) je náhodná veličina, spočívá v ověření, že {Y ≤y} je náhodný jev (čili patří do F) pro všechna y, takže lze najít P(Y ≤y). Toto je měřitelnost Y vzhledem k F – proto v lemmatu zdůrazňujeme pravděpodobnostní prostor (Ω, F, P). Musíme tedy ukázat, že ∀y ∈R platí: {Y ≤y} = {g(X) ≤y} ∈ F. Detailní důkaz viz literatura.</span></div>

</details>

<div class="admonition note"><p class="admonition-title">Poznámka 3.22.</p>

<p>Obecně pro <em>distribuční</em> funkci <em>F</em><sub><em>Y</em></sub><sub> (</sub><em>y</em>) veličiny <em>Y</em> =<em> g</em>(<em>X</em>) platí</p>

<div class="facsimile" style="width:28.447em" data-crop="39,439,1953,1370,2005" data-label-masks=""><img src="assets/sazba/p039-439-1953.webp" loading="lazy" width="931" height="52" alt=""><span class="transcript">{ω ∈Ω: g(X(ω)) ≤y} . FY (y) = P(Y ≤y) = P(g(X) ≤y) = P</span></div>

<p>Pokud náhodná veličina <em>Y</em> je spojitá, pak dostaneme <em>f</em><sub><em>Y</em></sub> derivováním <em>F</em><sub><em>Y</em></sub><sub> (</sub><em>y</em>) podle <em>y</em>.</p>

<p>Možné zjednodušení:</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> Pokud existuje <em>g</em><sup>−</sup><sup>1</sup> a je rostoucí, potom platí</li>
</ul>

<div class="facsimile" style="width:24.750em" data-crop="39,540,2182,1350,2258" data-label-masks=""><img src="assets/sazba/p039-540-2182.webp" loading="lazy" width="810" height="76" alt=""><span class="transcript"> = FX X ≤g−1(y) g−1(y) . FY (y) = P(g(X) ≤y) = P</span></div>

<a class="source-page" id="strana-40" href="assets/BI-PST-Textbook.pdf#page=40">Strana 40</a>

<div class="facsimile" style="width:40.914em" data-crop="40,235,323,1574,559" data-label-masks=""><img src="assets/sazba/p040-235-323.webp" loading="lazy" width="1339" height="236" alt=""><span class="transcript">• Pokud g je na X(Ω) ryze monotónní, pak g−1 je diferencovatelná a Y = g(X) je spojitá s  dg−1(y) g−1(y) dy . fY (y) = fX ✓Důkazy a další informace viz doporučená literatura.</span></div>

</div>

## 3.5 Kvantilová funkce a simulace {#subsection-3-5}

<h3 class="topic-heading"><strong>Kvantilová funkce</strong></h3>

<p>Pomocí distribuční funkce umíme určit pravděpodobnost, že zkoumaná náhodná veličina bude menší nebo rovná libovolné hodnotě <em>x</em>.</p>

<p>Někdy nás zajímá opačný přístup – pro danou pravděpodobnost<em> α</em> najít takovou hodnotu, že P(<em>X</em> ≤ <em>x</em>) =<em> α</em>.</p>

<div class="admonition definition"><p class="admonition-title">Definice 3.23.</p>

<p>Nechť <em>X</em> je náhodná veličina s distribuční funkcí <em>F</em><sub><em>X</em></sub>. Nechť <em>α</em> ∈ (0<em>,</em> 1). Hodnota <em>q</em><sub><em>α</em></sub> se nazývá <em>α-kvantil</em> náhodné veličiny <em>X</em> právě tehdy, když</p>

<div class="facsimile" style="width:35.444em" data-crop="40,235,1055,1395,1193" data-label-masks=""><img src="assets/sazba/p040-235-1055.webp" loading="lazy" width="1160" height="138" alt=""><span class="transcript">qα = inf{x|FX(x) ≥α}. Kvantil uvažovaný jako funkce α se nazývá kvantilová funkce a značí se F −1 X (α).</span></div>

<p>Pro ryze rostoucí a spojitou <em>F</em><sub><em>X</em></sub> je kvantil <em>q</em><sub><em>α</em></sub> takovou hodnotou, pro kterou</p>

<div class="facsimile" style="width:26.492em" data-crop="40,235,1298,1102,1434" data-label-masks=""><img src="assets/sazba/p040-235-1298.webp" loading="lazy" width="867" height="136" alt=""><span class="transcript">FX(qα) = P(X ≤qα) = α, takže značení F −1 X odpovídá skutečné inverzní funkci k FX.</span></div>

</div>

<h3 class="topic-heading"><strong>Kvantilová funkce – generování náhodných čísel</strong></h3>

<div class="admonition theorem"><p class="admonition-title">Věta 3.24.</p>

<p><em>Nechť X má rozdělení s distribuční funkcí F</em><sub><em>X</em></sub><em>. Nechť U má rovnoměrné rozdělení na intervalu</em> [0<em>,</em> 1] <em>s hustotou</em></p>

<div class="facsimile" style="width:27.256em" data-crop="40,235,1686,1127,1884" data-label-masks=""><img src="assets/sazba/p040-235-1686.webp" loading="lazy" width="892" height="198" alt=""><span class="transcript">( 1 pro u ∈(0, 1) 0 jinak. fU(u) = Potom náhodná veličina F −1 X (U) má stejné rozdělení jako X.</span></div>

</div>

<details class="proof"><summary>Důkaz.</summary>

<div class="facsimile" style="width:40.883em" data-crop="40,235,1911,1573,2114" data-label-masks="8,2,105,35"><img src="assets/sazba/p040-235-1911.webp" loading="lazy" width="1338" height="203" alt=""><span class="transcript">Pro spojitou rostoucí FX: FX(x) Z P(F −1 X (U) ≤x) = P(U ≤FX(x)) = 0 1 · du = FX(x).</span></div>

</details>

<p>Tímto způsobem můžeme generovat hodnoty z libovolného rozdělení tak, že vygenerujeme hodnoty z rovnoměrného rozdělení Unif(0<em>,</em> 1) a najdeme příslušné kvantily.</p>

<a class="source-page" id="strana-41" href="assets/BI-PST-Textbook.pdf#page=41">Strana 41</a>

<h3 class="topic-heading"><strong>Generování náhodných čísel</strong></h3>

<p>Skutečně náhodná čísla lze generovat měřením fyzikálních jevů, např. pomocí oscilátorů nebo tepelných zařízení. Počítačové algoritmy mohou generovat<em> pseudo-náhodná čísla</em>, která se snaží být od skutečně náhodných k nerozeznání. Existuje mnoho způsobů, jak pseudonáhodná čísla generovat. <em>Kongruentní generátor</em> (rychlý a snadný na implementaci):</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> Zvolíme velké celočíselné hodnoty <em>a</em>, <em>b</em> a <em>m</em> (vhodné možnosti viz literatura).</li>
<li><span class="item-marker" aria-hidden="true">•</span> Vyberme počáteční hodnotu <em>X</em><sub>0</sub> (seed).</li>
<li><span class="item-marker" aria-hidden="true">•</span> Generujeme posloupnost náhodných čísel jako <em>X</em><sub><em>n</em></sub><sub>+1</sub> = (<em>aX</em><sub><em>n</em></sub><sub> +</sub><em> b</em>) mod <em>m</em>.</li>
<li><span class="item-marker" aria-hidden="true">•</span> Vydělíme všechny výsledky <em>m</em>.</li>
</ul>

<p><em>Sofistikovanější generátory</em> (používané v R, Matlabu, ...):</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> Mersenne Twister</li>
<li><span class="item-marker" aria-hidden="true">•</span> Wichmann-Hill</li>
<li><span class="item-marker" aria-hidden="true">•</span> mnoho dalších.</li>
</ul>

<h3 class="topic-heading"><strong>Generování hodů kostkou</strong></h3>

<div class="facsimile" style="width:39.356em" data-crop="41,286,1167,1574,1842" data-label-masks=""><img src="assets/sazba/p041-286-1167.webp" loading="lazy" width="1288" height="675" alt=""><span class="transcript">Značí-li náhodná veličina hodnotu padlou na šestistěnné kostce, zjistíme snadno, že F −1 X (U) = ⌈6 · U⌉. Simulovali jsme 100 hodů kostkou a počítali jsme podíl každé hodnoty: Podíl hodnot ve 100 simulovaných hodech kostkou 0.00 0.05 0.10 0.15 0.20 0.25 podíl 1 2 3 4 5 6 hodnota</span></div>

<a class="source-page" id="strana-42" href="assets/BI-PST-Textbook.pdf#page=42">Strana 42</a>

## 3.6 Charakteristiky náhodných veličin {#subsection-3-6}

### 3.6.1 Střední hodnota {#subsubsection-3-6-1}

<p>U náhodné veličiny nás zajímají střed, šířka a další podobné charakteristiky jejího rozdělení. Jednou ze základních charakteristik náhodné veličiny je její <em>střední hodnota</em>.</p>

<div class="admonition definition"><p class="admonition-title">Definice 3.25.</p>

<p><em>Střední hodnota</em> (expectation) <em>diskrétní</em> náhodné veličiny <em>X</em>, nabývající hod&shy;not <em>x</em><sub>1</sub><em>, x</em><sub>2</sub><em>, ...</em>, je definována vztahem</p>

<div class="facsimile" style="width:11.458em" data-crop="42,717,711,1092,798" data-label-masks=""><img src="assets/sazba/p042-717-711.webp" loading="lazy" width="375" height="87" alt=""><span class="transcript">X E X = xk P(X = xk). k</span></div>

<p><em>Střední hodnota spojité</em> náhodné veličiny <em>X</em> s hustotou <em>f</em> je určena vztahem</p>

<div class="facsimile" style="width:9.197em" data-crop="42,754,899,1055,1028" data-label-masks=""><img src="assets/sazba/p042-754-899.webp" loading="lazy" width="301" height="129" alt=""><span class="transcript">∞ Z E X = xf(x) dx. −∞</span></div>

<p>Nutnou podmínkou je, že uvedená suma resp. integrál absolutně konverguje. Jinak říkáme, že střední hodnota náhodné veličiny <em>X</em> neexistuje (nebo je ±∞).</p>

<div class="facsimile" style="width:40.944em" data-crop="42,235,1181,1575,1501" data-label-masks=""><img src="assets/sazba/p042-235-1181.webp" loading="lazy" width="1340" height="320" alt=""><span class="transcript">Poznámka k sumačnímu zápisu v definici střední hodnoty diskrétní náhodné veličiny. Díky absolutní konvergenci nezáleží na pořadí sčítanců v obou řadách. (Obecně u nekonečné řady na pořadí sčítanců záleží!) V první řadě proto sčítáme přes všechny možné hodnoty xk veličiny X bez předepsaného pořadí. Je to často názornější než sčítat přes všechny indexy k hodnot xk seřazených do nějaké určité sekvence. Podobně v zápisu druhé řady místo X xk P(X = xk) k X x P(X = x). Víme totiž, že P(X = x)) &gt; 0 platí pro konečně či spočetně píšeme x:P(X=x)&gt;0</span></div>

<p>mnoho <em>x</em> a že na pořadí sčítanců opět nezáleží.</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> Analogie: Nahradíme sumu <em>x</em> P(<em>X</em> =<em> x</em>) integrálem <em>xf</em>(<em>x</em>) přes všechny možné hodnoty <em>x</em>.</li>
<li><span class="item-marker" aria-hidden="true">•</span> V obou případech se jedná o vážený průměr možných hodnot náhodné veličiny <em>X</em>.</li>
</ul>

</div>

<h4 class="topic-heading"><strong>Interpretace střední hodnoty</strong></h4>

<div class="facsimile" style="width:39.356em" data-crop="42,286,1887,1574,1933" data-label-masks=""><img src="assets/sazba/p042-286-1887.webp" loading="lazy" width="1288" height="46" alt=""><span class="transcript">Střední hodnota E X: (Expected value, Expectation)</span></div>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> je vážený průměr všech možných hodnot</li>
<li><span class="item-marker" aria-hidden="true">•</span> je rovnovážný bod pravděpodobností či hustoty (na ose <em>x</em>)</li>
<li><span class="item-marker" aria-hidden="true">•</span> popisuje“střed” rozdělení</li>
<li><span class="item-marker" aria-hidden="true">•</span> hodnotu z přístího pokusu očekáváme (expect) poblíž E<em> X</em></li>
</ul>

<a class="source-page" id="strana-43" href="assets/BI-PST-Textbook.pdf#page=43">Strana 43</a>

<div class="facsimile" style="width:34.192em" data-crop="43,359,329,1478,679" data-label-masks=""><img src="assets/sazba/p043-359-329.webp" loading="lazy" width="1119" height="350" alt=""><span class="transcript">1 2 P(X = x) f(x) ... hustota 1 4 1 8 EX 0 1 3 7 ↑E X je rovnov´aˇzn´y bod  je rovnovážný bod</span></div>

<h4 class="topic-heading">Příklad výpočtu střední hodnoty</h4>

<div class="admonition example"><p class="admonition-title">Příklad 3.26 <span class="statement-name">(– hod dvěma mincemi)<strong>.</strong></span></p>

<p>Hodíme dvěma férovými mincemi. Nechť <em>X</em> značí počet padlých hlav. Najděme střední hodnotu<em> X</em>. Máme čtyři stejně pravděpodobné výsledky, Ω = {<em>OO, HO, OH, HH</em>}. Hlav tedy může padnout 0, 1 nebo 2, a to s pravděpodobnostmi 1/4, 1/2 a 1/4.</p>

<div class="facsimile" style="width:17.447em" data-crop="43,614,1009,1185,1250" data-label-masks=""><img src="assets/sazba/p043-614-1009.webp" loading="lazy" width="571" height="241" alt=""><span class="transcript">0.0 0.2 0.4 0.6 P(X=1)=1/2 P(X=0)=1/4 P(X=2)=1/4 0.0 0.5 1.0 1.5 2.0 2.5</span></div>

<p>Střední hodnotu spočítáme jako pravděpodobnostmi vážený průměr možných hodnot:</p>

<div class="facsimile" style="width:26.736em" data-crop="43,467,1331,1342,1434" data-label-masks=""><img src="assets/sazba/p043-467-1331.webp" loading="lazy" width="875" height="103" alt=""><span class="transcript">4 + 1 · 1 2 + 2 · 1 4 = 1 2 + 2 4 = 1. xk P(X = xk) = 0 · 1 X E X = k</span></div>

</div>

<h4 class="topic-heading"><strong>Diskrétní rovnoměrné rozdělení</strong></h4>

<div class="admonition example"><p class="admonition-title">Příklad 3.27 <span class="statement-name">(– házení šestistěnnou kostkou)<strong>.</strong></span></p>

<p>Uvažujme hod jednou vyváženou šestistěnnou kostkou. Nechť <em>X</em> značí počet hozených bodů. Jaká je střední hodnota <em>X</em>?</p>

<div class="facsimile" style="width:20.381em" data-crop="43,571,1679,1238,1767" data-label-masks=""><img src="assets/sazba/p043-571-1679.webp" loading="lazy" width="667" height="88" alt=""><span class="transcript">k 1 2 3 4 5 6 P(X = k) 1/6 1/6 1/6 1/6 1/6 1/6</span></div>

<p>Střední hodnotu spočítáme jako pravděpodobnostmi vážený průměr možných hodnot:</p>

<div class="facsimile" style="width:35.231em" data-crop="43,328,1867,1481,2242" data-label-masks=""><img src="assets/sazba/p043-328-1867.webp" loading="lazy" width="1153" height="375" alt=""><span class="transcript">6 X k · P(X = k) = 1 · 1 6 + 2 · 1 6 + 3 · 1 6 + 4 · 1 6 + 5 · 1 6 + 6 · 1 6 = 21 6 = 3.5. E X = k=1 0.00 0.05 0.10 0.15 0.20 0.25 0 1 2 3 4 5 6 7</span></div>

</div>

<a class="source-page" id="strana-44" href="assets/BI-PST-Textbook.pdf#page=44">Strana 44</a>

<h4 class="topic-heading"><strong>Diskrétní nerovnoměrné rozdělení</strong></h4>

<div class="admonition example"><p class="admonition-title">Příklad 3.28 <span class="statement-name">(– maximum ze dvou hodů)<strong>.</strong></span></p>

<p>Hodíme dvěma vyváženými šestistěnnými kost&shy;kami a necháme si vyšší z výsledků. Nechť <em>X</em> značí počet takto hozených bodů, tedy <em>X</em> = max(hod 1<em>,</em> hod 2). Jaká je střední hodnota <em>X</em>?</p>

<div class="facsimile" style="width:23.558em" data-crop="44,519,539,1290,627" data-label-masks=""><img src="assets/sazba/p044-519-539.webp" loading="lazy" width="771" height="88" alt=""><span class="transcript">k 1 2 3 4 5 6 P(X = k) 1/36 3/36 5/36 7/36 9/36 11/36</span></div>

<p>Střední hodnotu spočítáme jako pravděpodobnostmi vážený průměr možných hodnot:</p>

<div class="facsimile" style="width:32.664em" data-crop="44,370,696,1439,1051" data-label-masks=""><img src="assets/sazba/p044-370-696.webp" loading="lazy" width="1069" height="355" alt=""><span class="transcript">6 X k · P(X = k) = 1 · 1 + 2 · 3 + 3 · 5 + 4 · 7 + 5 · 9 + 6 · 11 36 = 161 36 .= 4.47. E X = k=1 0.0 0.1 0.2 0.3 0.4 0 1 2 3 4 5 6 7</span></div>

</div>

<h4 class="topic-heading"><strong>Střední hodnota funkce náhodné veličiny</strong></h4>

<p>Střední hodnotu <em>funkce</em> náhodné veličiny můžeme spočíst dvěma způsoby:</p>

<ol class="reading-list" role="list">
<li><span class="item-marker">1)</span> Určíme rozdělení náhodné veličiny <em>Y</em> =<em> g</em>(<em>X</em>). Pak spočteme E<em> Y</em> pomocí definice a prav&shy;děpodobností P(<em>Y</em> =<em> y</em>) či hustoty <em>f</em><sub><em>Y</em></sub><sub> .</sub></li>
<li><span class="item-marker">2)</span> Spočteme E<em> g</em>(<em>X</em>) přímo pomocí funkce <em>g</em> a rozdělení veličiny <em>X</em> (čili P(<em>X</em> =<em> x</em>) či <em>f</em><sub><em>X</em></sub>).</li>
</ol>

<div class="admonition theorem"><p class="admonition-title">Věta 3.29.</p>

<p><em>Předpokládejme, že g je funkce a že X a Y</em> =<em> g</em>(<em>X</em>) <em>jsou náhodné veličiny.</em></p>

<ol class="reading-list" role="list">
<li><span class="item-marker">i)</span> <em>Má-li X</em> diskrétní <em>rozdělení, pak</em></li>
</ol>

<div class="facsimile" style="width:30.464em" data-crop="44,250,1499,1247,1736" data-label-masks=""><img src="assets/sazba/p044-250-1499.webp" loading="lazy" width="997" height="237" alt=""><span class="transcript">X E Y = E g(X) = g(xk) P(X = xk). k ∞ Z ii) Má-li X spojité rozdělení, pak E Y = E g(X) = g(x) fX(x)dx. −∞</span></div>

<p><em>Suma resp. integrál musí absolutně konvergovat, jinak</em> E<em> Y neexistuje (nebo je</em> ±∞<em>).</em></p>

<p>Analogie: Nahradíme sumu <em>g</em>(<em>x</em>) P(<em>X</em> =<em> x</em>) integrálem <em>g</em>(<em>x</em>)<em>f</em>(<em>x</em>) přes všechna možná <em>x</em>.</p>

</div>

<details class="proof"><summary>Důkaz.</summary>

<div class="facsimile" style="width:40.914em" data-crop="44,235,1881,1574,2260" data-label-masks="8,3,105,35"><img src="assets/sazba/p044-235-1881.webp" loading="lazy" width="1339" height="379" alt=""><span class="transcript">i) Pokud X je diskrétní náhodná veličina, pak i Y = g(X) je diskrétní náhodná veličina (s hodnotami yj). Pak X X E(g(X)) = E Y = yj P(Y = yj) = yj P(g(X) = yj) all yj all yj X X X X yj P(X = xk) = yj P(X = xk) = all yj all yj xk:g(xk)=yj xk:g(xk)=yj X X X g(xk) P(X = xk) = g(xk) P(X = xk). = all yj all xk xk:g(xk)=yj</span></div>

<a class="source-page" id="strana-45" href="assets/BI-PST-Textbook.pdf#page=45">Strana 45</a>

<ol class="reading-list" role="list">
<li><span class="item-marker">ii)</span> Obecný důkaz pro spojitou veličinu <em>X</em> je složitější. Nejprve si ukážeme důkaz pro <em>nezá&shy;pornou</em> funkci <em>g</em>. Obecnou funkci <em>g</em> pak přepíšeme jako rozdíl dvou nezáporných funkcí <em>g</em> =<em> g</em><sup>+</sup> − <em>g</em><sup>−</sup> (kladná a záporná část).</li>
</ol>

<div class="facsimile" style="width:1.192em" data-crop="45,1534,461,1573,493" data-label-masks=""><img src="assets/sazba/p045-1534-461.webp" loading="lazy" width="39" height="32" alt="Obrázek, strana 45"><span class="transcript"></span></div>

</details>

<div class="admonition theorem"><p class="admonition-title">Lemma 3.30.</p>

<p><em>Pro nezápornou náhodnou veličinu X (diskrétní, spojitou či smíšenou) platí</em></p>

<div class="facsimile" style="width:19.036em" data-crop="45,593,585,1216,715" data-label-masks=""><img src="assets/sazba/p045-593-585.webp" loading="lazy" width="623" height="130" alt=""><span class="transcript">∞ Z ∞ Z 0 [1 −FX(x)] dx = E X = 0 P(X &gt; x) dx.</span></div>

</div>

<details class="proof"><summary>Důkaz věty – pokračování.</summary>

<div class="facsimile" style="width:40.914em" data-crop="45,235,734,1574,1539" data-label-masks="8,2,95,35 95,2,107,35 107,2,164,35 164,2,175,35 175,2,192,35 192,2,204,35 204,2,380,35"><img src="assets/sazba/p045-235-734.webp" loading="lazy" width="1339" height="805" alt=""><span class="transcript">ii) Nechť X je spojitá náhodná veličina a g je nezáporná funkce taková, že Y = g(X) je náhodná veličina (diskrétní, spojitá či smíšená). Protože Y je nezáporná, dle lemmatu můžeme psát ∞ Z ∞ Z E(g(X)) = E Y = 0 P(Y &gt; y) dy = 0 P(g(X) &gt; y) dy   ∞ Z Z ZZ viz (∗) = fX(x) dx  dy = fX(x) d(x, y)   0 {x: g(x)&gt;y} {(x,y): 0&lt;y&lt;g(x)}   g(x) Z Z 0 fX(x) dy  dx (g(x) je nezáporná) =   {x: 0&lt;g(x)}   g(x) Z ∞ Z ∞ Z fX(x) 0 dy  dx = g(x)fX(x) dx. =   −∞ −∞ Z (∗) Použili jsme P(X ∈A) = fX(x) dx pro A = {x: g(x) &gt; y}. A</span></div>

<p>Obecnou funkci <em>g</em> rozložíme na její kladnou a zápornou část, které jsou obě nezáporné. Pak píšeme E<em> g</em>(<em>X</em>) = E<em> Y</em> = E<em> Y</em> <sup>+</sup> − E<em> Y</em> <sup>−</sup> = E<em> g</em><sup>+</sup>(<em>X</em>) − E<em> g</em><sup>−</sup>(<em>X</em>) a použijeme uvedený důkaz.</p>

<div class="facsimile" style="width:1.192em" data-crop="45,1534,1661,1573,1692" data-label-masks=""><img src="assets/sazba/p045-1534-1661.webp" loading="lazy" width="39" height="31" alt="Obrázek, strana 45"><span class="transcript"></span></div>

</details>

<h4 class="topic-heading"><strong>Vlastnosti střední hodnoty</strong></h4>

<p>Pro<em> praktické výpočty</em> jsou důležité následující vlastnosti střední hodnoty. Všimněme si, že pro střední hodnotu diskrétní i spojité náhodné veličiny platí stejné vlastnosti. Zcela obecně, tyto vlastnosti střední hodnoty nejsou závislé na typu náhodné veličiny – diskrétní, spojitá, smíšená.</p>

<div class="admonition theorem"><p class="admonition-title">Věta 3.31.</p>

<p><em>Střední hodnota náhodné veličiny X splňuje následující vlastnosti:</em></p>

<ol class="reading-list" role="list">
<li><span class="item-marker">i)</span> <em>Je-li X</em> ≥ 0<em>, pak</em> E(<em>X</em>) ≥ 0<em>.</em></li>
</ol>

<div class="facsimile" style="width:40.761em" data-crop="45,240,2096,1574,2253" data-label-masks=""><img src="assets/sazba/p045-240-2096.webp" loading="lazy" width="1334" height="157" alt=""><span class="transcript">ii) Je-li a, b ∈R, pak E(aX + b) = a E(X) + b (pokud X má konečnou E X). iii) Konstantní náhodná veličina X = c ∈R má střední hodnotu rovnou příslušné konstantě E(X) = c.</span></div>

<a class="source-page" id="strana-46" href="assets/BI-PST-Textbook.pdf#page=46">Strana 46</a>

<p>Poznámky:</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> Později si ukážeme, že střední hodnota se chová jako lineární operátor (či spíše funkci&shy;onál) na prostoru náhodných veličin. Prozatím ještě neznáme náhodné veličiny vzniklé transformací souboru náhodných veličin, tedy neumíme nakládat s veličinou<em> Z</em> =<em> aX</em> + <em>bY</em></li>
</ul>

<p>Pro diskrétní, spojité či smíšené náhodné veličiny<em> X</em> a <em>Y</em> s konečnými středními hodno&shy;tami platí i</p>

<div class="facsimile" style="width:19.892em" data-crop="46,620,682,1271,738" data-label-masks=""><img src="assets/sazba/p046-620-682.webp" loading="lazy" width="651" height="56" alt=""><span class="transcript">E(aX + bY ) = a E X + b E Y, ∀a, b ∈R.</span></div>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> Důkaz si ukážeme později (pro smíšené n.v. viz doporučená literatura).</li>
</ul>

<p><em>Tyto vlastnosti je dobré znát pro zjednodušení výpočtů.</em></p>

</div>

<details class="proof"><summary>Důkaz.</summary>

<div class="facsimile" style="width:40.914em" data-crop="46,235,943,1574,1142" data-label-masks="7,8,105,41"><img src="assets/sazba/p046-235-943.webp" loading="lazy" width="1339" height="199" alt=""><span class="transcript">X  i) Pro X ≥0 diskrétní platí xk P(X = xk) ≥0, ∀k. Proto E(X) = xk P(X = all xk ∞ Z xk) ≥0 Pro X ≥0 spojitou platí fX(x) = 0 pro x &lt; 0. Proto E(X) = 0 xfX(x) dx ≥0</span></div>

<ol class="reading-list" role="list">
<li><span class="item-marker">ii)</span> Pro <em>X</em> diskrétní náhodnou veličinu platí</li>
</ol>

<div class="facsimile" style="width:23.925em" data-crop="46,545,1243,1328,1467" data-label-masks=""><img src="assets/sazba/p046-545-1243.webp" loading="lazy" width="783" height="224" alt=""><span class="transcript">X E(aX + b) = (axk + b) P(X = xk) all xk X X xk P(X = xk) + b = a P(X = xk) all xk all xk = a E(X) + b.</span></div>

<p>Pro <em>X</em> spojitou náhodnou veličinu se důkaz provede obdobně.</p>

<ol class="reading-list" role="list">
<li><span class="item-marker">iii)</span> Vezměme <em>a</em> = 0 v <em>ii)</em>.</li>
</ol>

<div class="facsimile" style="width:1.192em" data-crop="46,1534,1627,1573,1658" data-label-masks=""><img src="assets/sazba/p046-1534-1627.webp" loading="lazy" width="39" height="31" alt="Obrázek, strana 46"><span class="transcript"></span></div>

</details>

### 3.6.2 Rozptyl {#subsubsection-3-6-2}

<div class="admonition definition"><p class="admonition-title">Definice 3.32.</p>

<p><em>Rozptyl</em> (<em>variance</em>) náhodné veličiny <em>X</em> je definován vztahem</p>

<div class="facsimile" style="width:10.847em" data-crop="46,727,1869,1082,1921" data-label-masks=""><img src="assets/sazba/p046-727-1869.webp" loading="lazy" width="355" height="52" alt=""><span class="transcript">var X = E[(X −E X)2].</span></div>

<p><em>Směrodatná odchylka</em> náhodné veličiny <em>X</em> je definována jako</p>

<div class="facsimile" style="width:7.547em" data-crop="46,781,2009,1028,2084" data-label-masks=""><img src="assets/sazba/p046-781-2009.webp" loading="lazy" width="247" height="75" alt=""><span class="transcript">√ sd X = var X.</span></div>

<p>Rozptyl se také označuje jako<em> σ</em><sup>2</sup> a měří šíři rozdělení: je to průměrná čtvercová vzdálenost od středu. Směrodatná odchylka, též označovaná jako <em>σ</em>, má stejné jednotky jako <em>X</em>.</p>

<p>Následující vlastnosti rozptylu jsou užitečné pro <em>praktické výpočty</em>.</p>

</div>

<a class="source-page" id="strana-47" href="assets/BI-PST-Textbook.pdf#page=47">Strana 47</a>

<h4 class="topic-heading"><strong>Vlastnosti rozptylu</strong></h4>

<div class="admonition theorem"><p class="admonition-title">Věta 3.33.</p>

<p><em>Rozptyl splňuje následující vlastnosti:</em></p>

<div class="facsimile" style="width:26.094em" data-crop="47,260,502,1114,637" data-label-masks=""><img src="assets/sazba/p047-260-502.webp" loading="lazy" width="854" height="135" alt=""><span class="transcript">i) Pro všechna a, b ∈R a náhodnou veličinu X platí var(aX + b) = a2 var X.</span></div>

<div class="facsimile" style="width:40.914em" data-crop="47,235,693,1574,1125" data-label-masks=""><img src="assets/sazba/p047-235-693.webp" loading="lazy" width="1339" height="432" alt=""><span class="transcript">ii) Náhodná veličina konstantně rovná c ∈R má rozptyl var c = 0. xk(xk −E X)2 P(X = xk), resp. integrál Pro výpočet rozptylu je často nevýhodné počítat sumu P R(x −E X)2 fX(x) dx . Pomocí základních vlastností střední hodnoty pišme: R X2 −2X(E X) + (E X)2  var(X) = E((X −E X)2) = E = E(X2) −E(2X(E X)) + E((E X)2) = E(X2) −2(E X)(E X) + (E X)2 = E(X2) −(E X)2.</span></div>

<p>Dostáváme tak vztah, který používá pouze<em> µ</em><sub>1</sub> = E<em> X</em> a <em>µ</em><sub>2</sub> = E(<em>X</em><sup>2</sup>), jež často buď známe, nebo jež můžeme snadněji spočítat:</p>

<div class="facsimile" style="width:20.014em" data-crop="47,577,1302,1232,1355" data-label-masks=""><img src="assets/sazba/p047-577-1302.webp" loading="lazy" width="655" height="53" alt=""><span class="transcript">var(X) = E((X −E X)2) = E(X2) −(E X)2,</span></div>

<p><em>zjednodušeně pak:</em></p>

<div class="facsimile" style="width:17.997em" data-crop="47,610,1420,1199,1480" data-label-masks=""><img src="assets/sazba/p047-610-1420.webp" loading="lazy" width="589" height="60" alt=""><span class="transcript">var X = E(X −E X)2 = E X2 −(E X)2.</span></div>

<p>Všimněme si, že var(<em>X</em>) je vždy nezáporný (je to střední hodnota nezáporné náhodné veličiny (<em>X</em> − E<em> X</em>)<sup>2</sup>). Proto:</p>

<div class="facsimile" style="width:7.853em" data-crop="47,776,1631,1033,1691" data-label-masks=""><img src="assets/sazba/p047-776-1631.webp" loading="lazy" width="257" height="60" alt=""><span class="transcript">(E X)2 ≤E(X2).</span></div>

<p>Protože věta o základních vlastnostech střední hodnoty platí ve stejné podobě pro dis&shy;krétní i spojité náhodné veličiny, můžeme tyto úvahy provádět bez specifikování typu náhodné veličiny.</p>

</div>

<details class="proof"><summary>Důkaz.</summary>

<div class="facsimile" style="width:20.564em" data-crop="47,235,1909,908,1951" data-label-masks="8,3,105,35"><img src="assets/sazba/p047-235-1909.webp" loading="lazy" width="673" height="42" alt=""><span class="transcript">i) Dosadíme do definičního vztahu.</span></div>

<p>var(<em>aX</em> +<em> b</em>) = E(<em>aX</em> +<em> b</em> − E(<em>aX</em> +<em> b</em>))<sup>2</sup> = E(<em>aX</em> +<em> b</em> − <em>a</em> E<em> X</em> − <em>b</em>)<sup>2</sup> =</p>

<div class="facsimile" style="width:30.128em" data-crop="47,558,2039,1544,2098" data-label-masks=""><img src="assets/sazba/p047-558-2039.webp" loading="lazy" width="986" height="59" alt=""><span class="transcript">= E(aX −a E X)2 = E a2(X −E X)2 = a2 E(X −E X)2 = a2 var X.</span></div>

<ol class="reading-list" role="list">
<li><span class="item-marker">ii)</span> var<em> a</em> = E(<em>a</em> − E<em> a</em>)<sup>2</sup> = E(<em>a</em> − <em>a</em>)<sup>2</sup> = E 0 = 0<em>.</em></li>
</ol>

<div class="facsimile" style="width:1.192em" data-crop="47,1534,2209,1573,2241" data-label-masks=""><img src="assets/sazba/p047-1534-2209.webp" loading="lazy" width="39" height="32" alt="Obrázek, strana 47"><span class="transcript"></span></div>

</details>

<a class="source-page" id="strana-48" href="assets/BI-PST-Textbook.pdf#page=48">Strana 48</a>

<h4 class="topic-heading"><strong>Romeo, Julie a střední hodnota a rozptyl</strong></h4>

<div class="admonition example"><p class="admonition-title">Příklad 3.34 <span class="statement-name">(– střední hodnota a rozptyl rovnoměrného rozdělení)<strong>.</strong></span></p>

<p>Označme dobu, kdy přijde Romeo na místo srazu, jako náhodnou veličinu<em> X</em>. Předpokládejme, že je<em> X rovnoměrně rozdělená</em> na intervalu [0<em>,</em> 1], tedy s hustotou:</p>

<div class="facsimile" style="width:14.881em" data-crop="48,656,576,1143,1056" data-label-masks=""><img src="assets/sazba/p048-656-576.webp" loading="lazy" width="487" height="480" alt=""><span class="transcript">( 1 pro x ∈[0, 1] 0 jinak. fX(x) = 0.0 0.2 0.4 0.6 0.8 1.0 1.2 0.0 0.2 0.4 0.6 0.8 1.0</span></div>

<p>Jaká je střední hodnota a rozptyl doby Romeova příchodu?</p>

</div>

<h4 class="topic-heading"><strong>Romeo, Julie a střední hodnota a rozptyl</strong></h4>

<div class="admonition example"><p class="admonition-title">Příklad 3.35 <span class="statement-name">(– střední hodnota a rozptyl rovnoměrného rozdělení)<strong>.</strong></span></p>

<p>Jaká je střední hodnota a rozptyl doby Romeova příchodu? Střední hodnotu spočítáme z definice:</p>

<div class="facsimile" style="width:25.575em" data-crop="48,486,1344,1323,1474" data-label-masks=""><img src="assets/sazba/p048-486-1344.webp" loading="lazy" width="837" height="130" alt=""><span class="transcript">∞ Z 1 Z 2x2 1 0 = 12 2 −02 2 = 1 2. 1 E X = xfX(x)dx = 0 x1dx = −∞</span></div>

<p>Střední hodnotu <em>X</em><sup>2</sup> spočítáme obdobně:</p>

<div class="facsimile" style="width:26.919em" data-crop="48,464,1580,1345,1710" data-label-masks=""><img src="assets/sazba/p048-464-1580.webp" loading="lazy" width="881" height="130" alt=""><span class="transcript">∞ Z 1 Z 3x3 1 0 = 13 3 −03 1 3 = 1 3. E X2 = x2fX(x)dx = 0 x21dx = −∞</span></div>

<p>Rozptyl získáme z výpočetního vzorce:</p>

<div class="facsimile" style="width:27.592em" data-crop="48,453,1802,1356,1862" data-label-masks=""><img src="assets/sazba/p048-453-1802.webp" loading="lazy" width="903" height="60" alt=""><span class="transcript">var X = E X2 −(E X)2 = 1/3 −(1/2)2 = 4/12 −3/12 = 1/12.</span></div>

</div>

<h4 class="topic-heading"><strong>Romeo, Julie a střední hodnota a rozptyl</strong></h4>

<div class="admonition example"><p class="admonition-title">Příklad 3.36 <span class="statement-name">(– střední hodnota a rozptyl nerovnoměrného rozdělení)<strong>.</strong></span></p>

<p>Nechť se příchody Julie na sraz řídí rozdělením s hustotou:</p>

<div class="facsimile" style="width:15.706em" data-crop="48,646,2102,1160,2261" data-label-masks=""><img src="assets/sazba/p048-646-2102.webp" loading="lazy" width="514" height="159" alt=""><span class="transcript">    4y pro y ∈[0, 1/2] 4 −4y pro y ∈[1/2, 1] 0 jinak. fY (y) =   </span></div>

<a class="source-page" id="strana-49" href="assets/BI-PST-Textbook.pdf#page=49">Strana 49</a>

<div class="facsimile" style="width:16.164em" data-crop="49,635,327,1164,668" data-label-masks=""><img src="assets/sazba/p049-635-327.webp" loading="lazy" width="529" height="341" alt=""><span class="transcript">0.0 0.5 1.0 1.5 2.0 0.0 0.2 0.4 0.6 0.8 1.0</span></div>

<p>Jaká je střední hodnota a rozptyl doby příchodu Julie?</p>

</div>

<h4 class="topic-heading"><strong>Romeo, Julie a střední hodnota a rozptyl</strong></h4>

<div class="admonition example"><p class="admonition-title">Příklad 3.37 <span class="statement-name">(– střední hodnota a rozptyl nerovnoměrného rozdělení)<strong>.</strong></span></p>

<p>Jaká je střední hod&shy;nota a rozptyl doby příchodu Julie? Střední hodnotu spočítáme jako součet dvou integrálů, dle funkčního předpisu hustoty:</p>

<div class="facsimile" style="width:33.275em" data-crop="49,359,937,1448,1125" data-label-masks=""><img src="assets/sazba/p049-359-937.webp" loading="lazy" width="1089" height="188" alt=""><span class="transcript">1/2 Z ∞ Z 1 Z 3y3 1/2 2y2 −4 3y3 1 4 4 y(4 −4y)dy = E Y = yfY (y)dy = 0 y(4y)dy + 0 + 1/2 −∞ 1/2 = 1/6 −0/3 + 4/2 −4/3 −1/2 + 1/6 = (1 + 12 −8 −3 + 1)/6 = 1/2.</span></div>

<p>Střední hodnotu <em>Y</em> <sup>2</sup> spočítáme obdobně:</p>

<div class="facsimile" style="width:27.592em" data-crop="49,453,1194,1356,1323" data-label-masks=""><img src="assets/sazba/p049-453-1194.webp" loading="lazy" width="903" height="129" alt=""><span class="transcript">1/2 Z ∞ Z 1 Z E Y 2 = y2fY (y)dy = 0 y2(4y)dy + y2(4 −4y)dy = ... = 7/24 −∞ 1/2</span></div>

<p>Rozptyl získáme z výpočetního vzorce:</p>

<div class="facsimile" style="width:27.775em" data-crop="49,450,1388,1359,1447" data-label-masks=""><img src="assets/sazba/p049-450-1388.webp" loading="lazy" width="909" height="59" alt=""><span class="transcript">var Y = E Y 2 −(E Y )2 = 7/24 −(1/2)2 = 7/24 −6/24 = 1/24.</span></div>

<p>Vidíme, že střední hodnota je stejná v obou případech, ale doba Romeova příchodu má dvoj&shy;násobný rozptyl oproti době příchodu Julie.</p>

</div>

### 3.6.3 Obecné momenty náhodné veličiny {#subsubsection-3-6-3}

<div class="admonition definition"><p class="admonition-title">Definice 3.38.</p>

<div class="facsimile" style="width:40.914em" data-crop="49,235,1653,1574,1915" data-label-masks="8,7,140,40 140,7,151,40 151,7,229,40"><img src="assets/sazba/p049-235-1653.webp" loading="lazy" width="1339" height="262" alt=""><span class="transcript">Pro k ∈N, přirozené číslo, definujeme k-tý moment náhodné veličiny X jako xk       X i P(X = xi) pro X diskrétní, all xi µk = E(Xk) = ∞ Z xkfX(x) dx pro X spojitou.      −∞</span></div>

<p>Podobně, <em>k-tý centrální moment</em> je</p>

<div class="facsimile" style="width:26.919em" data-crop="49,462,1981,1343,2187" data-label-masks=""><img src="assets/sazba/p049-462-1981.webp" loading="lazy" width="881" height="206" alt=""><span class="transcript">(xi −µ1)k P(X = xi) diskrétní       X all xi σk = E(X −E X)k = ∞ Z (x −µ1)kfX(x) dx spojitá.      −∞</span></div>

<p>Značení: obvykle píšeme E<em> X</em><sup><em>k</em></sup> místo E(<em>X</em><sup><em>k</em></sup>) a E(<em>X</em> − <em>µ</em><sub>1</sub>)<sup><em>k</em></sup> místo E((<em>X</em> − <em>µ</em><sub>1</sub>)<sup><em>k</em></sup>).</p>

</div>

<a class="source-page" id="strana-50" href="assets/BI-PST-Textbook.pdf#page=50">Strana 50</a>

<h4 class="topic-heading"><strong>Střední hodnota, rozptyl, směrodatná odchylka</strong></h4>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> Momenty dané náhodné veličiny<em> X</em> nemusí existovat nebo můžou být nekonečné (pokud příslušná suma nebo integrál nekonverguje).</li>
<li><span class="item-marker" aria-hidden="true">•</span> <em>µ</em><sub>1</sub> = E<em> X</em> je <em>střední hodnota</em> veličiny <em>X</em> (často značená jako <em>µ</em> nebo <em>µ</em><sub><em>X</em></sub>).</li>
</ul>

<div class="facsimile" style="width:39.692em" data-crop="50,275,576,1574,797" data-label-masks=""><img src="assets/sazba/p050-275-576.webp" loading="lazy" width="1299" height="221" alt=""><span class="transcript">• σ2 = E(X −E X)2 nazýváme rozptyl (variance) veličiny X a značíme var(X), var X, σ2 nebo σ2 X. • σ = q var(X) nazýváme směrodatnou odchylkou (standardní odchylka) veličiny X (též σX).</span></div>

<div class="admonition note"><p class="admonition-title">Poznámka 3.39.</p>

<p>Rozptyl je kvadratickou mírou disperze, tedy má stejné jednotky jako<em> druhá mocnina X</em>. Směrodatná odchylka jakožto odmocnina z rozptylu má pak stejné jednotky jako <em>X</em>. Toto pozorování bude užitečné později.</p>

</div>

<h4 class="topic-heading"><strong>Šikmost</strong></h4>

<p><em>Charakteristikou sešikmení</em> (skewness) je <em>koeficient šikmosti</em>:</p>

<div class="facsimile" style="width:20.931em" data-crop="50,562,1130,1247,1227" data-label-masks=""><img src="assets/sazba/p050-562-1130.webp" loading="lazy" width="685" height="97" alt=""><span class="transcript">σ3 = E(X −E X)3 (E(X −E X)2)3/2 = E(X −E X)3 γ1 = σ3 (var X)3/2 .</span></div>

<p>Míra asymetrie: koeficient<em> γ</em><sub>1</sub> je kladný nebo záporný podle toho, na kterou stranu se hustota pravděpodobnosti víc odchyluje od střední hodnoty:</p>

<div class="facsimile" style="width:30.647em" data-crop="50,286,1361,1289,1565" data-label-masks=""><img src="assets/sazba/p050-286-1361.webp" loading="lazy" width="1003" height="204" alt=""><span class="transcript">γ1 = 1.26 γ1 = −1.14</span></div>

<a class="source-page" id="strana-51" href="assets/BI-PST-Textbook.pdf#page=51">Strana 51</a>

<h4 class="topic-heading"><strong>Špičatost</strong></h4>

<p><em>Koeficient špičatosti (excess kurtosis)</em>:</p>

<div class="facsimile" style="width:40.914em" data-crop="51,235,444,1574,902" data-label-masks=""><img src="assets/sazba/p051-235-444.webp" loading="lazy" width="1339" height="458" alt=""><span class="transcript">σ4 −3 = E(X −E X)4 γ2 = σ4 (var X)2 −3. Špičatost porovnává tvar hustoty náhodné veličiny s normálním (Gaussovým) rozdělením, které má γ2 = 0: γ2 = 0.5 . . . špičatejší γ2 = 0 . . . stejně špičaté jako Gaussovo rozdělení γ2 = −0.85 . . . méně špičaté.</span></div>

### 3.6.4 Momentová vytvořující funkce {#subsubsection-3-6-4}

<div class="admonition definition"><p class="admonition-title">Definice 3.40.</p>

<div class="facsimile" style="width:40.914em" data-crop="51,235,971,1574,1302" data-label-masks="8,2,140,35 140,2,151,35 151,2,228,35"><img src="assets/sazba/p051-235-971.webp" loading="lazy" width="1339" height="331" alt=""><span class="transcript">Momentová vytvořující (generující) funkce náhodné veličiny X je definovaná vztahem M(s) = MX(s) = E(esX). Pro diskrétní náhodnou veličinu: Pro spojitou náhodnou veličinu: ∞ Z esxk P(X = xk). X M(s) = esxfX(x)dx. M(s) = k −∞</span></div>

<p>Vytvořující funkce jednoznačně určuje hustotu <em>f</em><sub><em>X</em></sub> veličiny <em>X</em> (resp. pravděpodobnosti P(<em>X</em> =<em> x</em>)). Je to její tzv. Laplaceova transformace.</p>

<p>Momentová vytvořující funkce umožňuje snadno vypočítat momenty veličiny <em>X</em>:</p>

</div>

<div class="admonition theorem"><p class="admonition-title">Věta 3.41.</p>

<p><em>Pro náhodnou veličinu X s momentovou vytvořující funkcí M</em>(<em>s</em>) <em>platí:</em></p>

<div class="facsimile" style="width:10.450em" data-crop="51,733,1530,1075,1645" data-label-masks=""><img src="assets/sazba/p051-733-1530.webp" loading="lazy" width="342" height="115" alt=""><span class="transcript">E(Xk) = dk dsk M(s) s=0</span></div>

<p>Tedy můžeme počítat:</p>

<div class="facsimile" style="width:8.097em" data-crop="51,275,1706,540,1824" data-label-masks=""><img src="assets/sazba/p051-275-1706.webp" loading="lazy" width="265" height="118" alt=""><span class="transcript">• E X = M′(0) • E X2 = M′′(0)</span></div>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> var<em> X</em> =<em> M</em><sup>′′</sup>(0) − (<em>M</em><sup>′</sup>(0))<sup>2</sup>.</li>
</ul>

</div>

<h4 class="topic-heading">Příklady vytvořujících funkcí</h4>

<div class="admonition example"><p class="admonition-title">Příklad 3.42.</p>

<p><em>Poissonovská náhodná veličina</em>:</p>

<div class="facsimile" style="width:28.447em" data-crop="51,286,2060,1217,2264" data-label-masks=""><img src="assets/sazba/p051-286-2060.webp" loading="lazy" width="931" height="204" alt=""><span class="transcript">P(X = k) = λke−λ k! , k = 0, 1, . . . ∞ X esk λke−λ k! = eλ(es−1). M(s) = E(esX) = k=0</span></div>

<a class="source-page" id="strana-52" href="assets/BI-PST-Textbook.pdf#page=52">Strana 52</a>

<div class="facsimile" style="width:40.914em" data-crop="52,235,337,1574,609" data-label-masks=""><img src="assets/sazba/p052-235-337.webp" loading="lazy" width="1339" height="272" alt=""><span class="transcript">Dostáváme: d dseλ(es−1) = λ eseλ(es−1) s=0 =⇒ E(X) = λ, d2 (λes)2 + λeseλ(es−1) s=0 =⇒ E(X2) = λ + λ2 ds2 eλ(es−1) = a tedy var(X) = λ.</span></div>

</div>

<div class="admonition example"><p class="admonition-title">Příklad 3.43.</p>

<p><em>Exponenciální náhodná veličina</em>:</p>

<p><em>f</em><sub><em>X</em></sub>(<em>x</em>) =<em> λe</em><sup>−</sup><sup><em>λx</em></sup><em>, x</em> ≥ 0<em>.</em> Pak</p>

<div class="facsimile" style="width:21.542em" data-crop="52,552,787,1257,917" data-label-masks=""><img src="assets/sazba/p052-552-787.webp" loading="lazy" width="705" height="130" alt=""><span class="transcript">∞ Z #∞ &quot; λe(s−λ)x 0 = λ λ −s. 0 esxe−λxdx = M(s) = λ s −λ</span></div>

<p>Všimněte si, že <em>M</em>(<em>s</em>) je definována jen pro <em>s</em> ∈ [0<em>, λ</em>). Pro <em>s</em> ≥ <em>λ</em> integrál diverguje. Odsud</p>

<div class="facsimile" style="width:28.539em" data-crop="52,439,1009,1373,1223" data-label-masks=""><img src="assets/sazba/p052-439-1009.webp" loading="lazy" width="934" height="214" alt=""><span class="transcript">λ λ −s = λ (λ −s)2 d ds s=0 =⇒ E(X) = 1 λ, d2 λ λ −s = 2λ (λ −s)3 s=0 =⇒ E(X2) = 2 λ2 a tedy var(X) = 1 λ2 . ds2</span></div>

</div>

### 3.6.5 Kvantily {#subsubsection-3-6-5}

<p>Mezi důležité charakteristiky rozdělení náhodných veličin patří <em>kvantily</em> a <em>kritické hodnoty</em>. Kvantil je zobecněnou inverzí distribuční funkce.</p>

<div class="admonition definition"><p class="admonition-title">Definice 3.44.</p>

<p>Nechť <em>X</em> je náhodná veličina s distribuční funkcí <em>F</em><sub><em>X</em></sub> a <em>α</em> ∈ (0<em>,</em> 1). Bod <em>q</em><sub><em>α</em></sub> nazýváme <em>α-kvantilem</em> veličiny <em>X</em>, právě když platí</p>

<div class="facsimile" style="width:40.914em" data-crop="52,235,1557,1574,1846" data-label-masks=""><img src="assets/sazba/p052-235-1557.webp" loading="lazy" width="1339" height="289" alt=""><span class="transcript">qα = inf{x: FX(x) ≥α}. Kvantil qα, uvažovaný jako funkce α, nazýváme kvantilovou funkcí a značíme F −1 X (α). (1−α)- kvantil nazýváme α-kritickou hodnotou: cα = q1−α. • Pro spojitou ostře rostoucí FX je kvantilová funkce F −1 X (α) klasickou inverzí distribuční funkce FX.</span></div>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> U některých důležitých rozdělení používáme speciální značení. Např. kvantily Gaussova rozdělení značíme <em>u</em><sub><em>α</em></sub> a kritické hodnoty <em>z</em><sub><em>α</em></sub>.</li>
</ul>

<p>Některé kvantily mají <em>speciální názvy:</em></p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> <em>q</em><sub>0</sub><sub><em>.</em></sub><sub>25</sub> – <em>dolní, či první kvartil</em></li>
<li><span class="item-marker" aria-hidden="true">•</span> <em>q</em><sub>0</sub><sub><em>.</em></sub><sub>5</sub> – <em>medián, či druhý kvartil</em></li>
<li><span class="item-marker" aria-hidden="true">•</span> <em>q</em><sub>0</sub><sub><em>.</em></sub><sub>75</sub> – <em>horní, či třetí kvartil</em></li>
</ul>

</div>

<a class="source-page" id="strana-53" href="assets/BI-PST-Textbook.pdf#page=53">Strana 53</a>

<h4 class="topic-heading"><strong>Kvantily normálního (Gaussova) rozdělení</strong></h4>

<div class="facsimile" style="width:25.269em" data-crop="53,485,399,1312,983" data-label-masks=""><img src="assets/sazba/p053-485-399.webp" loading="lazy" width="827" height="584" alt=""><span class="transcript">P(X ≤q0.5) = 0.5 fX x q0.5 fX P(X ≤q0.75) = 0.75 P(X ≥z0.25) = 0.25 x q0.75 = z0.25</span></div>

<h4 class="topic-heading"><strong>Romeo, Julie a kvantily</strong></h4>

<div class="admonition example"><p class="admonition-title">Příklad 3.45 <span class="statement-name">(– kvantily rovnoměrného rozdělení)<strong>.</strong></span></p>

<p>Předpokládejme, že Romeo dorazí na místo srazu dle rovnoměrného rozdělení na intervalu [0<em>,</em> 1]. Najděme 5% a 95% kvantily doby jeho příchodů. Distribuční funkci můžeme najít jako integrál hustoty. Zkoumáme jen oblast, kde je hustota kladná – interval [0<em>,</em> 1]:</p>

<div class="facsimile" style="width:40.944em" data-crop="53,235,1269,1575,1545" data-label-masks=""><img src="assets/sazba/p053-235-1269.webp" loading="lazy" width="1340" height="276" alt=""><span class="transcript">x Z x Z 0 1dt = [t]x 0 = x FX(x) = fX(t)dt = −∞ Distribuční funkce je zde ryze rostoucí, takže můžeme snadno najít kvantilovou funkci jako její inverzi: FX(qα) = α ⇒ qα = α ⇒ F −1 X (α) = α.</span></div>

<p>Hledané kvantily pak jsou:</p>

<div class="facsimile" style="width:22.336em" data-crop="53,539,1608,1270,1658" data-label-masks=""><img src="assets/sazba/p053-539-1608.webp" loading="lazy" width="731" height="50" alt=""><span class="transcript">q0.05 = 0.05 = 3 min. a q0.95 = 0.95 = 57 min.</span></div>

</div>

<h4 class="topic-heading"><strong>Romeo, Julie a kvantily</strong></h4>

<div class="admonition example"><p class="admonition-title">Příklad 3.46 <span class="statement-name">(– kvantily rovnoměrného rozdělení)<strong>.</strong></span></p>

<p>S pravděpodobností 90% Romeo přijde mezi 3. a 57. minutou.</p>

<div class="facsimile" style="width:16.164em" data-crop="53,635,1837,1164,2212" data-label-masks=""><img src="assets/sazba/p053-635-1837.webp" loading="lazy" width="529" height="375" alt=""><span class="transcript">0.0 0.2 0.4 0.6 0.8 1.0 1.2 0.0 0.2 0.4 0.6 0.8 1.0</span></div>

</div>

<a class="source-page" id="strana-54" href="assets/BI-PST-Textbook.pdf#page=54">Strana 54</a>

<h4 class="topic-heading"><strong>Romeo, Julie a kvantily</strong></h4>

<div class="admonition example"><p class="admonition-title">Příklad 3.47 <span class="statement-name">(– kvantily nerovnoměrného rozdělení)<strong>.</strong></span></p>

<p>Předpokládejme, že Julie dorazí podle rozdělení s trojúhelníkovou hustotou shora. Najděme 5% a 95% kvantily doby jejího příchodu.</p>

<div class="facsimile" style="width:40.944em" data-crop="54,235,483,1575,712" data-label-masks=""><img src="assets/sazba/p054-235-483.webp" loading="lazy" width="1340" height="229" alt=""><span class="transcript">Distribuční funkci získáme jako integrál z hustoty. Pozorovaný interval musíme rozdělit na dvě části, protože má hustota na každé z částí různý funkční předpis. Pro y ∈[0, 1/2]: y Z y Z 4tdt =  2t2y 0 = 2y2. FY (y) = fY (t)dt = −∞ 0</span></div>

<p>Pro <em>y</em> ∈ [1<em>/</em>2<em>,</em> 1]:</p>

<div class="facsimile" style="width:32.114em" data-crop="54,379,774,1430,898" data-label-masks=""><img src="assets/sazba/p054-379-774.webp" loading="lazy" width="1051" height="124" alt=""><span class="transcript">1/2 Z y Z 1/2 = 4y −2y2 −1 = 1 −2(y −1)2. 4t −2t2y (4 −4t)dt = 1/2 +  FY (y) = 4tdt + 0 1/2</span></div>

<p>Kvantilovou funkci najdeme invertováním distribuční funkce:</p>

<div class="facsimile" style="width:26.614em" data-crop="54,469,958,1340,1018" data-label-masks=""><img src="assets/sazba/p054-469-958.webp" loading="lazy" width="871" height="60" alt=""><span class="transcript">0.05/2 .= 0.16 = 9.5 min. 0.05 = 0.05 ⇔q0.05 = p FY (q0.05) = 0.05 ⇔2q2</span></div>

<p>Podobně:</p>

<div class="facsimile" style="width:32.481em" data-crop="54,373,1066,1436,1126" data-label-masks=""><img src="assets/sazba/p054-373-1066.webp" loading="lazy" width="1063" height="60" alt=""><span class="transcript">0.05/2 .= 0.84 = 50.5 min. FY (q0.95) = 0.95 ⇔1 −2(q0.95 −1)2 = 0.95 ⇔q0.95 = 1 − p</span></div>

</div>

<h4 class="topic-heading"><strong>Romeo, Julie a kvantily</strong></h4>

<div class="admonition example"><p class="admonition-title">Příklad 3.48 <span class="statement-name">(– kvantily nerovnoměrného rozdělení)<strong>.</strong></span></p>

<p>S pravděpodobností 90% Julie přijde mezi 9,5. a 50,5. minutou.</p>

<div class="facsimile" style="width:16.164em" data-crop="54,635,1326,1164,1701" data-label-masks=""><img src="assets/sazba/p054-635-1326.webp" loading="lazy" width="529" height="375" alt=""><span class="transcript">0.0 0.5 1.0 1.5 2.0 0.0 0.2 0.4 0.6 0.8 1.0</span></div>

<p>Prostřední region, pokrývající čas, kdy daná osoba přijde s pravděpodobností 90%, je znatelně užší pro Julii, než pro Romea. To odpovídá pozorování, že časy příchodu Julie mají nižší rozptyl.</p>

</div>

<h4 class="topic-heading"><strong>Důležité kvantily</strong></h4>

<p>Kvantily rozdělují populaci (tedy možné hodnoty náhodné veličiny) do skupin podle ur&shy;čených pravděpodobností. Důležité dělící body se nazývají:</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> <em>q</em><sub>0</sub><sub><em>.</em></sub><sub>5</sub> – <em>medián</em></li>
<li><span class="item-marker" aria-hidden="true">•</span> <em>q</em><sub>0</sub><sub><em>.</em></sub><sub>25</sub> – <em>dolní kvartil</em></li>
<li><span class="item-marker" aria-hidden="true">•</span> <em>q</em><sub>0</sub><sub><em>.</em></sub><sub>75</sub> – <em>horní kvartil.</em></li>
</ul>

<a class="source-page" id="strana-55" href="assets/BI-PST-Textbook.pdf#page=55">Strana 55</a>

<div class="facsimile" style="width:40.944em" data-crop="55,235,264,1575,671" data-label-masks=""><img src="assets/sazba/p055-235-264.webp" loading="lazy" width="1340" height="407" alt=""><span class="transcript">Tyto kvantily nám mohou dát přehled o chování zkoumané náhodné veličiny: • Medián je mírou polohy, tedy analogií střední hodnoty. • Interkvartilové rozpětí q0.75 −q0.25 je mírou disperze, tedy analogií k rozptylu. Střední hodnota se někdy může od mediánu výrazně lišit, zejména u jednostranných rozdělení s těžkými chvosty.</span></div>

<div class="facsimile" style="width:14.453em" data-crop="55,235,670,708,739" data-label-masks=""><img src="assets/sazba/p055-235-670.webp" loading="lazy" width="473" height="69" alt=""><span class="transcript">Střední hodnota vs. medián</span></div>

<div class="admonition example"><p class="admonition-title">Příklad 3.49</p>

<div class="facsimile" style="width:40.914em" data-crop="55,235,738,1574,1382" data-label-masks="8,2,129,35 129,2,141,35 141,2,208,35"><img src="assets/sazba/p055-235-738.webp" loading="lazy" width="1339" height="644" alt=""><span class="transcript">(– průměrný vs. mediánový příjem). Dle Informačního systému o průměrném výdělku (www.ispv.cz) byl v ČR v roce 2025 průměrný měsíční příjem 52 239 Kč. Nicméně 67% populace mělo příjmy nižší. Mediánový příjem činil 43 241 Kč: 0.000 0.005 0.010 0.015 0.020 0.025 průměrný příjem: 52 239 Kč 67% populace 33% populace 0 20 40 60 80 100 120</span></div>

</div>

<div class="facsimile" style="width:14.453em" data-crop="55,235,1381,708,1449" data-label-masks=""><img src="assets/sazba/p055-235-1381.webp" loading="lazy" width="473" height="68" alt=""><span class="transcript">Střední hodnota vs. medián</span></div>

<div class="admonition example"><p class="admonition-title">Příklad 3.50</p>

<div class="facsimile" style="width:40.914em" data-crop="55,235,1448,1574,2018" data-label-masks="8,3,129,35 129,3,141,35 141,3,208,35"><img src="assets/sazba/p055-235-1448.webp" loading="lazy" width="1339" height="570" alt=""><span class="transcript">(– průměrný vs. mediánový příjem). Dle Informačního systému o průměrném výdělku (www.ispv.cz) byl v ČR v roce 2025 průměrný měsíční příjem 52 239 Kč. Nicméně 67% populace mělo příjmy nižší. Mediánový příjem činil 43 241 Kč: 0.000 0.005 0.010 0.015 0.020 0.025 mediánový příjem: 43 241 Kč průměrný příjem: 52 239 Kč 50% populace 50% populace 0 20 40 60 80 100 120</span></div>

</div>

<a class="source-page" id="strana-56" href="assets/BI-PST-Textbook.pdf#page=56">Strana 56</a>

## 3.7 Důležitá diskrétní rozdělení {#subsection-3-7}

### 3.7.1 Konstantní náhodná veličina {#subsubsection-3-7-1}

<p>Popisuje nenáhodnou situaci, kdy máme jen jeden možný výsledek, který nastává s pravdě&shy;podobností 1.</p>

<div class="admonition definition"><p class="admonition-title">Definice 3.51.</p>

<div class="facsimile" style="width:39.692em" data-crop="56,235,579,1534,704" data-label-masks="8,7,140,40 140,7,152,40 152,7,230,40"><img src="assets/sazba/p056-235-579.webp" loading="lazy" width="1299" height="125" alt=""><span class="transcript">Náhodná veličina X se nazývá konstantní, jestliže pro nějaké c ∈R platí: X(ω) = c pro všechna ω ∈Ω.</span></div>

<p>Tedy platí:</p>

<div class="facsimile" style="width:18.914em" data-crop="56,595,781,1214,827" data-label-masks=""><img src="assets/sazba/p056-595-781.webp" loading="lazy" width="619" height="46" alt=""><span class="transcript">P(X = c) = 1, P(X = x) = 0 ∀x̸ = c</span></div>

<p>Říkáme, že konstantní náhodná veličina je<em> deterministická</em>, nebo že má <em>degenerované</em> roz&shy;dělení.</p>

<p><em>Distribuční funkce</em> konstantní náhodné veličiny je</p>

<div class="facsimile" style="width:11.183em" data-crop="56,720,1054,1086,1154" data-label-masks=""><img src="assets/sazba/p056-720-1054.webp" loading="lazy" width="366" height="100" alt=""><span class="transcript">( 0 pro x &lt; c 1 pro x ≥c FX(x) =</span></div>

</div>

<h4 class="topic-heading"><strong>Konstantní náhodná veličina – střední hodnota a rozptyl</strong></h4>

<div class="admonition example"><p class="admonition-title">Příklad 3.52.</p>

<div class="facsimile" style="width:18.914em" data-crop="56,595,1363,1214,1409" data-label-masks=""><img src="assets/sazba/p056-595-1363.webp" loading="lazy" width="619" height="46" alt=""><span class="transcript">P(X = c) = 1, P(X = x) = 0 ∀x̸ = c</span></div>

<p>Střední hodnota a rozptyl:</p>

<div class="facsimile" style="width:31.808em" data-crop="56,384,1502,1425,1724" data-label-masks=""><img src="assets/sazba/p056-384-1502.webp" loading="lazy" width="1041" height="222" alt=""><span class="transcript">X E(X) = xk P(X = xk) = c P(x = c) = c all xk var(X) = E(X −E X)2 = E(X2) −(E X)2 = k P(X = xk) −(c)2 = x2 X xk = c2 −(c)2 = 0.</span></div>

<p>Při výpočtech používáme:</p>

<div class="facsimile" style="width:22.947em" data-crop="56,529,1834,1280,1929" data-label-masks=""><img src="assets/sazba/p056-529-1834.webp" loading="lazy" width="751" height="95" alt=""><span class="transcript">E(c) = c . . . těžiště konstanty c je c samotná. var(c) = 0 . . . šířka grafu s jedinou hodnotou c je 0.</span></div>

</div>

### 3.7.2 Bernoulliho (Alternativní) rozdělení {#subsubsection-3-7-2}

<p>Uvažujme náhodný experiment se <em>dvěma</em> možnými <em>výsledky</em> (alternativami). Těmto možnos&shy;tem přiřadíme hodnoty 0 (neúspěch) a 1 (úspěch). Experimenty s opakovaným házením mince jsou základním nástrojem pro porozumění sekvencím náhodných veličin. Stejně jako Bernoulli obvykle volíme <em>X</em>(hlava) = 1 a <em>X</em>(orel) = 0. Výskyt“hlavy” obecně označujeme za“úspěch”.</p>

<p>Předpokládáme, že úspěch nastává s pravděpodobností <em>p</em>.</p>

<a class="source-page" id="strana-57" href="assets/BI-PST-Textbook.pdf#page=57">Strana 57</a>

<div class="admonition definition"><p class="admonition-title">Definice 3.53.</p>

<p>Náhodná veličina <em>X</em> má <em>Bernoulliho</em> (alternativní) <em>rozdělení</em> s parametrem <em>p</em> ∈ [0<em>,</em> 1], jestliže platí:</p>

<div class="facsimile" style="width:17.019em" data-crop="57,626,426,1183,472" data-label-masks=""><img src="assets/sazba/p057-626-426.webp" loading="lazy" width="557" height="46" alt=""><span class="transcript">P(X = 1) = p, P(X = 0) = 1 −p.</span></div>

<p>Značení: <em>X</em> ∼ Be(<em>p</em>) či <em>X</em> ∼ Bernoulli(<em>p</em>) nebo <em>X</em> ∼ Alt(<em>p</em>).</p>

</div>

<div class="admonition example"><p class="admonition-title">Příklad 3.54 <span class="statement-name">(– hod mincí)<strong>.</strong></span></p>

<p>Experimenty s opakovaným házením mince jsou základním nástrojem pro porozumění sekvencím náhodných veličin.</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> Stejně jako Bernoulli obvykle volíme <em>X</em>(hlava) = 1 a <em>X</em>(orel) = 0.</li>
<li><span class="item-marker" aria-hidden="true">•</span> V tomto případě výsledek“hlava” označujeme jako“úspěch”: <em>p</em> = P(hlava).</li>
</ul>

</div>

<h4 class="topic-heading"><strong>Bernoulliho rozdělení – graf pravděpodobností</strong></h4>

<div class="facsimile" style="width:26.553em" data-crop="57,296,920,1165,1553" data-label-masks=""><img src="assets/sazba/p057-296-920.webp" loading="lazy" width="869" height="633" alt=""><span class="transcript">Pravdˇepodobnosti hodnot Bernoulliho rozdˇelen´ı s p = 0.3 1 0.7 P(X = x) 0.5 0.3 −1 −0.5 0 0.5 1 1.5 2 0 x</span></div>

<h4 class="topic-heading"><strong>Bernoulliho rozdělení – střední hodnota a rozptyl</strong></h4>

<div class="admonition example"><p class="admonition-title">Příklad 3.55.</p>

<p><em>Bernoulliho náhodná veličina:</em></p>

<div class="facsimile" style="width:25.819em" data-crop="57,482,1821,1327,1917" data-label-masks=""><img src="assets/sazba/p057-482-1821.webp" loading="lazy" width="845" height="96" alt=""><span class="transcript">P(X = 1) = p ∈[0, 1] (hlava, úspěch) P(X = 0) = 1 −p = q (orel, neúspěch).</span></div>

<p>Střední hodnota a rozpyl:</p>

<div class="facsimile" style="width:21.175em" data-crop="57,558,2031,1251,2253" data-label-masks=""><img src="assets/sazba/p057-558-2031.webp" loading="lazy" width="693" height="222" alt=""><span class="transcript">X xk P(X = xk) = 1 · p + 0 · q = p E(X) = all xk k P(X = xk) = 12 · p + 02 · q = p E(X2) = x2 X xk var(X) = E(X2) −(E X)2 = p −p2 = p(1 −p).</span></div>

</div>

<a class="source-page" id="strana-58" href="assets/BI-PST-Textbook.pdf#page=58">Strana 58</a>

### 3.7.3 Binomické rozdělení {#subsubsection-3-7-3}

<p>Při opakovaném házení mincí nás často zajímá, kolikrát z <em>n</em> hodů nám padne“hlava”:</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> Uvažujme <em>n nezávislých</em> pokusů končících <em>dvěma</em> možnými <em>výsledky</em>.</li>
<li><span class="item-marker" aria-hidden="true">•</span> Opět předpokládejme, že každý z pokusů je úspěšný s pravděpodobností <em>p</em>.</li>
</ul>

<div class="facsimile" style="width:40.914em" data-crop="58,235,636,1574,1071" data-label-masks=""><img src="assets/sazba/p058-235-636.webp" loading="lazy" width="1339" height="435" alt=""><span class="transcript">• Pravděpodobnost, že právě k z n pokusů skončí úspěšně, je n pk(1 −p)n−k. k – Pravděpodobnost každého jednotlivého výsledku s k úspěchy (hlavami) a n −k neúspěchy (orly) je pk(1 −p)n−k. n  – Počet takových výsledků odpovídá možným umístěním k úspěchů do n pozic: k (pozice k hlav v posloupnosi n hodů).  různými způsoby (vlastně vybíráme k-tici míst, kde nastane úspěch, v posloupnosti délky n), které mají stejnou prav- děpodobnost pk (k úspěchů) krát (1 −p)n−k (a zbytek (n −k) neúspěchů). n Z kombinatoriky víme, že k úspěchů v n pokusech může nastat k</span></div>

<div class="admonition definition"><p class="admonition-title">Definice 3.56.</p>

<div class="facsimile" style="width:40.914em" data-crop="58,235,1104,1574,1285" data-label-masks="8,7,140,39 140,7,152,39 152,7,230,39"><img src="assets/sazba/p058-235-1104.webp" loading="lazy" width="1339" height="181" alt=""><span class="transcript">Náhodná veličina X má binomické rozdělení s parametry n ∈N a p ∈[0, 1], jestliže   ! n k pk(1 −p)n−k, k = 0, 1, . . . , n. P(X = k) =</span></div>

<p>Značení: <em>X</em> ∼ Binom(<em>n, p</em>) nebo <em>X</em> ∼ Bin(<em>n, p</em>).</p>

</div>

<h4 class="topic-heading"><strong>Binomické rozdělení – normalizace</strong></h4>

<p>Abychom ověřili, že binomické rozdělení je definováno korektně, zkontrolujme<em> normalizační podmínku</em>, tj. že součet pravděpodobností všech možných hodnot je roven 1:</p>

<div class="facsimile" style="width:8.433em" data-crop="58,767,1574,1043,1686" data-label-masks=""><img src="assets/sazba/p058-767-1574.webp" loading="lazy" width="276" height="112" alt=""><span class="transcript">n X P(X = k) = 1. k=0</span></div>

<p>Připomeňme si <em>binomickou větu</em>:</p>

<div class="facsimile" style="width:12.314em" data-crop="58,703,1853,1106,1965" data-label-masks=""><img src="assets/sazba/p058-703-1853.webp" loading="lazy" width="403" height="112" alt=""><span class="transcript">n X   ! n k ak bn−k = (a + b)n. k=0</span></div>

<p>Proto platí</p>

<div class="facsimile" style="width:34.681em" data-crop="58,438,2068,1573,2241" data-label-masks=""><img src="assets/sazba/p058-438-2068.webp" loading="lazy" width="1135" height="173" alt=""><span class="transcript">n X n X   ! n k pk(1 −p)n−k = (p + (1 −p))n = 1n = 1. P(X = k) = k=0 k=0</span></div>

<a class="source-page" id="strana-59" href="assets/BI-PST-Textbook.pdf#page=59">Strana 59</a>

<h4 class="topic-heading"><strong>Binomické rozdělení – graf pravděpodobností</strong></h4>

<div class="facsimile" style="width:29.058em" data-crop="59,296,380,1247,1011" data-label-masks=""><img src="assets/sazba/p059-296-380.webp" loading="lazy" width="951" height="631" alt=""><span class="transcript">Pravdˇepodobnosti hodnot binomick´eho rozdˇelen´ı pro n = 10 a p = 0.3 0.3 0.2 P(X = x) 0.1 0 1 2 3 4 5 6 7 8 9 10 0 x</span></div>

<h4 class="topic-heading"><strong>Binomické rozdělení – střední hodnota a rozptyl</strong></h4>

<p>Při opakovaném házením mince nás zajímá, kolikrát z <em>n</em> hodů nám padne“hlava”. Bino&shy;mická náhodná veličina obecně uvažuje <em>X</em> =“počet úspěchů” během <em>n identických a nezá&shy;vislých</em> opakování Bernoulliho experimentu (s P(<em>úspěch</em>) =<em> p</em>).</p>

<div class="admonition example"><p class="admonition-title">Příklad 3.57.</p>

<p><em>Binomická náhodná veličina X</em> ∼ <em>Bi</em>(<em>n, p</em>)<em>:</em></p>

<div class="facsimile" style="width:40.914em" data-crop="59,235,1341,1574,1847" data-label-masks=""><img src="assets/sazba/p059-235-1341.webp" loading="lazy" width="1339" height="506" alt=""><span class="transcript">!   ! n k n k pk(1 −p)n−k = pkqn−k, k = 0, 1, . . . , n. P(X = k) = n X n X   ! n k k pkqn−k. X E X = xk P(X = xk) = k P(X = k) = all xk k=0 k=0 Suma na pravé straně E X připomíná binomickou větu, až na násobení exponentem k ve výrazu k pk: n X   ! n k pkqn−k = (p + q)n. k=0 Všimněme si, že (pk)′ = k pk−1 a tedy p (pk)′ = k pk. Po derivování obou stran rovnice dle p a vynásobení p získáme výraz, který potřebujeme.</span></div>

</div>

<div class="admonition example"><p class="admonition-title">Příklad 3.58 <span class="statement-name">(pokračování)<strong>.</strong></span></p>

<div class="facsimile" style="width:23.864em" data-crop="59,514,1925,1295,2248" data-label-masks=""><img src="assets/sazba/p059-514-1925.webp" loading="lazy" width="781" height="323" alt=""><span class="transcript">n X   ! n k pkqn−k = (p + q)n zderivujeme dle p k=0 n X   ! n k k pk−1qn−k = n(p + q)n−1 vynásobíme p k=0 n X   ! n k k pkqn−k = np(p + q)n−1 k=0</span></div>

<a class="source-page" id="strana-60" href="assets/BI-PST-Textbook.pdf#page=60">Strana 60</a>

<div class="facsimile" style="width:40.914em" data-crop="60,235,337,1574,515" data-label-masks=""><img src="assets/sazba/p060-235-337.webp" loading="lazy" width="1339" height="178" alt=""><span class="transcript">Dosazením q = 1 −p získáme na levé straně rovnice sumu z předchozího vzorce pro E X. Proto n X   ! n k k pkqn−k = n p (p + q)n−1 = n p (1)n−1 = np. E(X) = k=0</span></div>

</div>

<div class="admonition example"><p class="admonition-title">Příklad 3.59 <span class="statement-name">(pokračování)<strong>.</strong></span></p>

<p>Podobně pomocí opětovného derivování spočteme E(<em>X</em><sup>2</sup>):</p>

<div class="facsimile" style="width:35.169em" data-crop="60,235,574,1386,776" data-label-masks=""><img src="assets/sazba/p060-235-574.webp" loading="lazy" width="1151" height="202" alt=""><span class="transcript">n X   ! n k k2 pkqn−k = np + n(n −1)p2. E X2 = E(X2) = k=0 Proto var(X) = E(X2) −(E X)2 = np + n(n −1)p2 −n2p2 = n p (1 −p).</span></div>

<p>Z předchozího víme, že</p>

<div class="facsimile" style="width:15.064em" data-crop="60,658,834,1151,946" data-label-masks=""><img src="assets/sazba/p060-658-834.webp" loading="lazy" width="493" height="112" alt=""><span class="transcript">n X   ! n k kpkqn−k = np(p + q)n−1 , k=0</span></div>

<p>pokud rovnost zderivujeme podle <em>p</em> a následně vynásobíme <em>p</em> dostaneme požadovanou sumu. Tedy:</p>

<div class="facsimile" style="width:34.253em" data-crop="60,344,1041,1465,1364" data-label-masks=""><img src="assets/sazba/p060-344-1041.webp" loading="lazy" width="1121" height="323" alt=""><span class="transcript">n X   ! kpkqn−k = np(p + q)n−1  zderivujeme dle p n k k=0 n X   ! k2pk−1qn−k = n(p + q)n−1 + n(n −1)p(p + q)n−2  vynásobíme p n k k=0 n X   ! n k k2pkqn−k = np(p + q)n−1 + n(n −1)p2(p + q)n−2 k=0</span></div>

<p>Dosazením <em>q</em> = 1 − <em>p</em> získáme:</p>

<div class="facsimile" style="width:20.044em" data-crop="60,576,1419,1232,1531" data-label-masks=""><img src="assets/sazba/p060-576-1419.webp" loading="lazy" width="656" height="112" alt=""><span class="transcript">n X   ! n k k2 pkqn−k = pn + n(n + 1)p2 E X2 = k=0</span></div>

<p>Předchozí výpočty střední hodnoty a rozptylu přímo z definice jsou dosti náročné. Později, až zavedeme nezávislost náhodných veličin, spočteme střední hodnotu a rozptyl binomického rozdělení snadno jako střední hodnotu a rozptyl součtu<em> n</em> nezávislých náhodných veličin s Ber&shy;noulliho rozdělením.</p>

</div>

<div class="admonition note"><p class="admonition-title">Poznámka:</p>

<p>Střední hodnotu bychom mohli získat i přímým výpočtem rozepsáním kombinač&shy;ního čísla a využitím binomické věty:</p>

<div class="facsimile" style="width:31.992em" data-crop="60,381,1802,1428,1915" data-label-masks=""><img src="assets/sazba/p060-381-1802.webp" loading="lazy" width="1047" height="113" alt=""><span class="transcript">n X n X (n −1)! (k −1)!(n −k)! pk−1qn−k = np, k n! k!(n −k)!pkqn−k = np E(X) = k=1 k=0</span></div>

<p>pro E(<em>X</em><sup>2</sup>) obdobně, případně s využitím výpočtu E(<em>X</em>(<em>X</em> − 1)).</p>

</div>

<h4 class="topic-heading"><strong>Binomické rozdělení – příklad</strong></h4>

<div class="admonition example"><p class="admonition-title">Příklad 3.60 <span class="statement-name">(– hod kostkami)<strong>.</strong></span></p>

<p>Hodíme deseti nezávislými, vyváženými šestistěnnými kost&shy;kami. Jaký je střední počet padlých šestek? Náhodná veličina<em> X</em> značící počet padlých šestek má binomické rozdělení Binom(10<em>,</em> 1<em>/</em>6). Střední hodotu jsme spočítali jako</p>

<div class="facsimile" style="width:16.653em" data-crop="60,632,2206,1177,2253" data-label-masks=""><img src="assets/sazba/p060-632-2206.webp" loading="lazy" width="545" height="47" alt=""><span class="transcript">E X = n · p = 10 · 1/6 = 10/6 = 1.66.</span></div>

</div>

<a class="source-page" id="strana-61" href="assets/BI-PST-Textbook.pdf#page=61">Strana 61</a>

<h4 class="topic-heading"><strong>Binomické rozdělení – příklad</strong></h4>

<div class="admonition example"><p class="admonition-title">Příklad 3.61 <span class="statement-name">(– hod kostkami)<strong>.</strong></span></p>

<p>Hodíme deseti nezávislými, vyváženými šestistěnnými kost&shy;kami. Jaká je pravděpodobnost, že hodíme alespoň tři šestky?</p>

<p>Náhodná veličina<em> X</em> značící počet padlých šestek má binomické rozdělení Binom(10<em>,</em> 1<em>/</em>6).</p>

<div class="facsimile" style="width:34.406em" data-crop="61,235,513,1361,741" data-label-masks=""><img src="assets/sazba/p061-235-513.webp" loading="lazy" width="1126" height="228" alt=""><span class="transcript">! n k pk(1 −p)n−k. Zajímá nás Víme, že P(X = k) = 10−k .= 0.224. 10 X 10 X   ! 1 k 5 10 k P(X ≥3) = P(X = k) = 6 6 k=3 k=3</span></div>

<p>Alternativně</p>

<div class="facsimile" style="width:29.058em" data-crop="61,428,803,1379,1007" data-label-masks=""><img src="assets/sazba/p061-428-803.webp" loading="lazy" width="951" height="204" alt=""><span class="transcript">P(X ≥3) = 1 −P(X ≤2) = 1 −P(X = 0) −P(X = 1) −P(X = 2)   1   1   1 0 5 10 1 5 9 2 5 8 10 0 10 1 10 2 = 1 − − − 6 6 6 6 6 6 = 1 −510 610 −10 59 610 −45 58 610 .= 0.224.</span></div>

</div>

### 3.7.4 Indikátor jevu – Bernoulliho náhodná veličina {#subsubsection-3-7-4}

<p>Speciálním a důležitým příkladem Bernoulliho náhodné veličiny je <em>indikátor jevu</em>.</p>

<div class="admonition definition"><p class="admonition-title">Definice 3.62.</p>

<div class="facsimile" style="width:37.308em" data-crop="61,235,1157,1456,1305" data-label-masks="8,3,140,36 140,3,152,36 152,3,230,36"><img src="assets/sazba/p061-235-1157.webp" loading="lazy" width="1221" height="148" alt=""><span class="transcript">Nechť A ∈ F je náhodný jev. Náhodná veličina definovaná vztahem ( 1 pokud jev A nastal 0 pokud jev A nenastal 1A =</span></div>

<p>se nazývá <em>indikátor</em> jevu <em>A</em>.</p>

<p>V matematické analýze často místo indikátoru mluvíme o charakteristické funkci množiny <em>A</em>. V teorii pravděpodobnosti se ale pojem charakteristická funkce používá pro jiné účely. <em>Pro indikátor</em> jevu <em>A platí</em>:</p>

<div class="facsimile" style="width:20.136em" data-crop="61,575,1520,1234,1632" data-label-masks=""><img src="assets/sazba/p061-575-1520.webp" loading="lazy" width="659" height="112" alt=""><span class="transcript">p = P(1A = 1) = P(A), q = P(1A = 0) = P(AC) = 1 −P(A) = 1 −p.</span></div>

</div>

<h4 class="topic-heading"><strong>Indikátor jevu – příklady</strong></h4>

<div class="admonition example"><p class="admonition-title">Příklady 3.63 <span class="statement-name">(– hod mincí, hody mincí)<strong>.</strong></span></p>

<div class="facsimile" style="width:39.692em" data-crop="61,275,1814,1574,2154" data-label-masks=""><img src="assets/sazba/p061-275-1814.webp" loading="lazy" width="1299" height="340" alt=""><span class="transcript">• Bernoulliho náhodná veličina X z předchozího příkladu s mincemi není nic jiného něž indikátor jevu {H}. Tedy X = 1{H} = 1H. • Binomickou náhodnou veličinou X odpovídající počtu hlav, které padly v n hodech, můžeme vyjádřit jako součet n X 1Hi, X = i=1 kde 1Hi je indikátor jevu Hi = “v i-tém hodu padla hlava”.</span></div>

<p>Poznámka: Vyjádření binomické veličiny součtem (Bernoulliho) indikátorů často vede k významnému zjednodušení výpočtů, což uvidíme později.</p>

</div>

<a class="source-page" id="strana-62" href="assets/BI-PST-Textbook.pdf#page=62">Strana 62</a>

### 3.7.5 Geometrické rozdělení {#subsubsection-3-7-5}

<p>Dalším zajímavým jevem je první výskyt úspěchu při opakovaných pokusech:</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> Uvažujme <em>posloupnost nezávislých</em> pokusů končících <em>dvěma</em> možnými <em>výsledky</em>.</li>
<li><span class="item-marker" aria-hidden="true">•</span> Opět předpokládejme, že každý z pokusů je úspěšný s pravděpodobností <em>p</em>.</li>
<li><span class="item-marker" aria-hidden="true">•</span> Pravděpodobnost, že <em>první úspěšný</em> pokus je <em>k-tý</em> v pořadí, je (1 − <em>p</em>)<sup><em>k</em></sup><sup>−</sup><sup>1</sup><em>p.</em></li>
</ul>

<div class="admonition definition"><p class="admonition-title">Definice 3.64.</p>

<div class="facsimile" style="width:40.914em" data-crop="62,235,672,1574,796" data-label-masks="8,3,140,36 140,3,158,36 158,3,236,36"><img src="assets/sazba/p062-235-672.webp" loading="lazy" width="1339" height="124" alt=""><span class="transcript">Náhodná veličina X má geometrické rozdělení s parametrem p ∈(0, 1), jestliže P(X = k) = (1 −p)k−1 p, k = 1, 2, . . .</span></div>

<p>Značení: <em>X</em> ∼ Geom(<em>p</em>).</p>

<p>Normalizační podmínka je splněna:</p>

<div class="facsimile" style="width:30.036em" data-crop="62,413,976,1396,1088" data-label-masks=""><img src="assets/sazba/p062-413-976.webp" loading="lazy" width="983" height="112" alt=""><span class="transcript">∞ X ∞ X ∞ X (1 −p)m = p 1 −(1 −p) = 1. (1 −p)k−1 p = p P(X = k) = m=0 k=1 k=1</span></div>

</div>

<h4 class="topic-heading"><strong>Geometrické rozdělení – distribuční funkce</strong></h4>

<div class="facsimile" style="width:33.581em" data-crop="62,286,1155,1385,1435" data-label-masks=""><img src="assets/sazba/p062-286-1155.webp" loading="lazy" width="1099" height="280" alt=""><span class="transcript">Distribuční funkci geometrického rozdělení můžeme pro k ∈N vyjádřit jako k−1 X k X p (1 −p)i−1 = p (1 −p)j FX(k) = P(X ≤k) = i=1 j=0 = p 1 −(1 −p)k 1 −(1 −p) = 1 −(1 −p)k.</span></div>

<p>V neceločíselných <em>x &gt;</em> 0 je její hodnota rovna hodnotě v bodě ⌊<em>x</em>⌋ (dolní celá část <em>x</em>):</p>

<div class="facsimile" style="width:15.675em" data-crop="62,648,1524,1161,1580" data-label-masks=""><img src="assets/sazba/p062-648-1524.webp" loading="lazy" width="513" height="56" alt=""><span class="transcript">FX(x) = FX(⌊x⌋) = 1 −(1 −p)⌊x⌋.</span></div>

<p>Snáze spočteme <em>F</em><sub><em>X</em></sub> pomocí pravděpodobnosti, že po <em>k</em> pokusech ještě nenastal úspěch:</p>

<div class="facsimile" style="width:30.036em" data-crop="62,413,1665,1396,1727" data-label-masks=""><img src="assets/sazba/p062-413-1665.webp" loading="lazy" width="983" height="62" alt=""><span class="transcript">P(X &gt; k) = (1 −p)k a tedy FX(k) = 1 −P(X &gt; k) = 1 −(1 −p)k.</span></div>

<a class="source-page" id="strana-63" href="assets/BI-PST-Textbook.pdf#page=63">Strana 63</a>

<h4 class="topic-heading"><strong>Geometrické rozdělení – graf pravděpodobností</strong></h4>

<div class="facsimile" style="width:34.956em" data-crop="63,296,380,1440,988" data-label-masks=""><img src="assets/sazba/p063-296-380.webp" loading="lazy" width="1144" height="608" alt=""><span class="transcript">Pravdˇepodobnosti hodnot geometrick´eho rozdˇelen´ı pro p = 0.3 0.3 0.2 P(X = x) 0.1 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 0 x</span></div>

<h4 class="topic-heading"><strong>Geometrické rozdělení – střední hodnota a rozptyl</strong></h4>

<div class="admonition example"><p class="admonition-title">Příklad 3.65.</p>

<p><em>Geometrická náhodná veličina:</em></p>

<div class="facsimile" style="width:40.944em" data-crop="63,235,1169,1575,1810" data-label-masks=""><img src="assets/sazba/p063-235-1169.webp" loading="lazy" width="1340" height="641" alt=""><span class="transcript">P(X = k) = (1 −p)k−1p = qk−1p, k = 1, 2, . . . ∞ X ∞ X k qk−1p = p k qk−1. X E X = xk P(X = xk) = all xk k=1 k=1 Suma na pravé straně E X připomíná derivaci sumy P∞ k=0 qk: ∞ X qk = 1 1 −q derivujeme dle q k=0 ∞ X k qk−1 = 1 (1 −q)2 . (člen pro k = 0 je nulový) k=1 Zaměňovat pořadí nekonečného součtu a derivování lze jen v případě, že suma stejnoměrně konverguje, což pro tuto sumu platí pro |q| &lt; 1. ∞ X k qk−1 = p (1 −(1 −p))2 = 1 Dosazením q = 1 −p získáme: E(X) = p p. k=1</span></div>

</div>

<div class="admonition example"><p class="admonition-title">Příklad 3.66 <span class="statement-name">(– pokračování)<strong>.</strong></span></p>

<p>Podobným postupem spočteme i E(<em>X</em><sup>2</sup>). Z předchozího vý&shy;počtu víme</p>

<div class="facsimile" style="width:22.275em" data-crop="63,539,1928,1268,2248" data-label-masks=""><img src="assets/sazba/p063-539-1928.webp" loading="lazy" width="729" height="320" alt=""><span class="transcript">∞ X k qk−1 = 1 (1 −q)2 vynásobíme q k=1 ∞ X k qk = q (1 −q)2 zderivujeme dle q k=1 ∞ X k2 qk−1 = 1 (1 −q)2 − −2q (1 −q)3 = 1 + q (1 −q)3 . k=1</span></div>

<a class="source-page" id="strana-64" href="assets/BI-PST-Textbook.pdf#page=64">Strana 64</a>

<p>Dosazením <em>q</em> = 1 − <em>p</em> získáváme:</p>

<div class="facsimile" style="width:23.436em" data-crop="64,521,398,1288,600" data-label-masks=""><img src="assets/sazba/p064-521-398.webp" loading="lazy" width="767" height="202" alt=""><span class="transcript">∞ X ∞ X k2 qk−1 = 2 −p k2 pqk−1 = p E(X2) = p2 k=1 k=1 2 = 1 −p var(X) = E(X2) −(E X)2 = 2 −p 1 p2 − p2 . p</span></div>

</div>

### 3.7.6 Poissonovo rozdělení – motivace {#subsubsection-3-7-6}

<p><em>Počet</em> náhodných událostí během <em>určité doby</em> se často modeluje pomocí tzv. Poissonova roz&shy;dělení. Běžné příklady:</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> <em>X</em> =“počet <em>α</em>-částic emitovaných poloniem během 8 minut” (Rutherford, Geiger).</li>
<li><span class="item-marker" aria-hidden="true">•</span> <em>X</em> =“počet požadavků, které přijdou na server během 15 sekund”.</li>
<li><span class="item-marker" aria-hidden="true">•</span> <em>X</em> =“počet zákazníků v obchodě během polední pauzy”.</li>
<li><span class="item-marker" aria-hidden="true">•</span> Konečná populace: <em>n jedinců</em> se <em>nezávisle</em> rozhodne, zda jít do obchodu.<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">–</span> Pak <em>X</em> je <em>binomická</em> náhodná veličina: <em>X</em> ∼ Binom(<em>n, p</em>).</li>
</ul></li>
<li><span class="item-marker" aria-hidden="true">•</span> Nekonečná populace: zajímá nás rozdělení <em>X</em> ∼ Binom(<em>n, p</em>) <em>v limitě n</em> → ∞.<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">–</span> Užitečná aproximace pro veliké populace (molekuly plynu, uživatelé internetu, atp.).</li>
</ul></li>
</ul>

<div class="admonition example"><p class="admonition-title">Příklad 3.67 <span class="statement-name">(– počet zákazníků v obchodě během polední pauzy)<strong>.</strong></span></p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> <em>n</em> je počet obyvatel ve městě</li>
<li><span class="item-marker" aria-hidden="true">•</span> počet obchodů je úměrný počtu lidí: <em>n</em><sub><em>o</em></sub> =<em> ρn</em>, kde <em>ρ</em> je hustota obchodů</li>
<li><span class="item-marker" aria-hidden="true">•</span> pravděpodobnost, že člověk půjde do <em>nějakého</em> obchodu: <em>z</em></li>
<li><span class="item-marker" aria-hidden="true">•</span> pravděpodobnost, že člověk půjde do <em>konkrétního</em> obchodu: <em>p</em> =<em> z/n</em><sub><em>o</em></sub> =<em> z/</em>(<em>ρn</em>)</li>
<li><span class="item-marker" aria-hidden="true">•</span> počet lidí, kteří půjdou do tohoto obchodu: <em>X</em> ∼ Binom(<em>n, p</em>)</li>
</ul>

<div class="facsimile" style="width:34.864em" data-crop="64,275,1723,1416,1769" data-label-masks=""><img src="assets/sazba/p064-275-1723.webp" loading="lazy" width="1141" height="46" alt=""><span class="transcript">• očekávaný počet je E X = np = nz/(ρn) = z/ρ = λ . . . konstantní.</span></div>

<p>Binomické rozdělení pro <em>n</em> → ∞, <em>p</em> → 0 a <em>np</em> =<em> λ</em> (tedy <em>p</em> =<em> λ/n</em>):</p>

<div class="facsimile" style="width:26.797em" data-crop="64,466,1866,1343,1963" data-label-masks=""><img src="assets/sazba/p064-466-1866.webp" loading="lazy" width="877" height="97" alt=""><span class="transcript">n−k   ! λk 1 −λ n n k pk(1 −p)n−k = n! k!(n −k)!  . P(X = k) = nk</span></div>

<p>Jednotlivé členy si vhodně <em>přerovnáme</em> a provedeme limitu <em>n</em> → ∞</p>

<div class="facsimile" style="width:33.153em" data-crop="64,361,2053,1446,2269" data-label-masks=""><img src="assets/sazba/p064-361-2053.webp" loading="lazy" width="1085" height="216" alt=""><span class="transcript">−k n  λk (n −1) n · · · (n −k + 1) P(X = k) = n n 1 −λ n 1 −λ n  n k! ↓ ↓ ↓ ↓ ↓ ↓ 1 1 · · · 1 λk k! e−λ 1</span></div>

<a class="source-page" id="strana-65" href="assets/BI-PST-Textbook.pdf#page=65">Strana 65</a>

<p>Celkově dostáváme</p>

<div class="facsimile" style="width:30.831em" data-crop="65,400,399,1409,494" data-label-masks=""><img src="assets/sazba/p065-400-399.webp" loading="lazy" width="1009" height="95" alt=""><span class="transcript">lim n→∞P(X = k) = λk k! e−λ . . . takto definujeme Poissonovo rozdělení.</span></div>

<p>Tomuto rozdělení říkáme Poissonovo (viz níže). Pro sekvenci náhodných veličin konver&shy;genci, kdy</p>

<div class="facsimile" style="width:40.914em" data-crop="65,235,595,1574,752" data-label-masks=""><img src="assets/sazba/p065-235-595.webp" loading="lazy" width="1339" height="157" alt=""><span class="transcript">P(Xn = x) →P(X = x), n → ∞, ∀x D→X. Tuto konvergenci budeme definovat a používat později. nazýváme konvergence v distribuci a značíme ji Xn</span></div>

</div>

### 3.7.7 Poissonovo rozdělení {#subsubsection-3-7-7}

<div class="admonition definition"><p class="admonition-title">Definice 3.68.</p>

<p>Náhodná veličina <em>X</em> má <em>Poissonovo rozdělení</em> s parametrem <em>λ &gt;</em> 0 jestliže</p>

<div class="facsimile" style="width:17.264em" data-crop="65,622,928,1187,1024" data-label-masks=""><img src="assets/sazba/p065-622-928.webp" loading="lazy" width="565" height="96" alt=""><span class="transcript">P(X = k) = λk k! e−λ, k = 0, 1, . . . .</span></div>

<p>Značení: <em>X</em> ∼ Poisson(<em>λ</em>)</p>

<div class="facsimile" style="width:40.944em" data-crop="65,235,1107,1575,1534" data-label-masks=""><img src="assets/sazba/p065-235-1107.webp" loading="lazy" width="1340" height="427" alt=""><span class="transcript">Připomeňme si dva důležité vztahy ∀x ∈R: ∞ X n xk 1 + x n  ex = lim n→∞ ex = k! k=0 První vztah jsme použili v předchozím odvození. Druhý poslouží pro ověření normalizační podmínky: ∞ X ∞ X ∞ X λk λk k! e−λ = e−λ k! = e−λeλ = 1. P(X = k) = k=0 k=0 k=0</span></div>

</div>

<h4 class="topic-heading"><strong>Poissonovo rozdělení – graf pravděpodobností</strong></h4>

<div class="facsimile" style="width:28.997em" data-crop="65,296,1635,1245,2243" data-label-masks=""><img src="assets/sazba/p065-296-1635.webp" loading="lazy" width="949" height="608" alt=""><span class="transcript">Pravdˇepodobnosti hodnot Poissonova rozdˇelen´ı pro λ = 1.8 0.4 0.3 P(X = x) 0.2 0.1 0 1 2 3 4 5 6 7 8 9 10 0 x</span></div>

<a class="source-page" id="strana-66" href="assets/BI-PST-Textbook.pdf#page=66">Strana 66</a>

<h4 class="topic-heading"><strong>Poissonovo rozdělení – střední hodnota a rozptyl</strong></h4>

<div class="admonition example"><p class="admonition-title">Příklad 3.69.</p>

<p><em>Poissonova náhodná veličina s parametrem λ &gt;</em> 0<em>:</em></p>

<div class="facsimile" style="width:22.825em" data-crop="66,531,444,1278,891" data-label-masks=""><img src="assets/sazba/p066-531-444.webp" loading="lazy" width="747" height="447" alt=""><span class="transcript">P(X = k) = λk k! e−λ, k = 0, 1, 2, . . . ∞ X ∞ X kλk k! e−λ E X = k P(X = k) = k=0 k=0 ∞ X λk−1 = λ e−λ (k −1)! k=1 ∞ X λm = λ e−λ m! m=0 = λ e−λeλ = λ.</span></div>

</div>

<div class="admonition example"><p class="admonition-title">Příklad 3.70 <span class="statement-name">(pokračování)<strong>.</strong></span></p>

<p>Podobně spočteme i E(<em>X</em><sup>2</sup>):</p>

<div class="facsimile" style="width:29.822em" data-crop="66,415,986,1391,1447" data-label-masks=""><img src="assets/sazba/p066-415-986.webp" loading="lazy" width="976" height="461" alt=""><span class="transcript">∞ X ∞ X k2 λk−1 k2 λk k! e−λ = λe−λ E(X2) = x2 X k P(X = xk) = k(k −1)! all xk k=1 k=0  ∞ X ∞ X ! (k −1) λk−1 λk−1 = λe−λ (k −1)! + (k −1)! k=1 k=1  ∞ X ∞ X ! mλm λm = λe−λ m! + m! m=0 m=0 eλ E X + eλ = λ (λ + 1) = λ2 + λ = λe−λ  var(X) = E(X2) −(E(X)2) = λ2 + λ −λ2 = λ.</span></div>

</div>

<h4 class="topic-heading"><strong>Poissonovo rozdělení – příklad</strong></h4>

<div class="admonition example"><p class="admonition-title">Příklad 3.71 <span class="statement-name">(– překlepy v textu)<strong>.</strong></span></p>

<p>Autor v průměru udělá jeden překlep na tisíc znaků. Jaký je střední počet překlepů na normostraně textu (30 řádků po 60 znacích)? Použijte Poissonovu aproximaci. Máme<em> n</em> = 30·60 = 1800,<em> p</em> = 1<em>/</em>1000 a<em> λ</em> =<em> n</em>·<em>p</em> = 1800<em>/</em>1000 = 1<em>.</em>8. Náhodná ve&shy;ličina <em>X</em> značící počet překlepů má aproximativně Poissonovo rozdělení Poisson(1<em>.</em>8). Střední hodnotu získáme jako</p>

<div class="facsimile" style="width:40.944em" data-crop="66,235,1759,1575,2055" data-label-masks=""><img src="assets/sazba/p066-235-1759.webp" loading="lazy" width="1340" height="296" alt=""><span class="transcript">E X = λ = 1.8. Jaká je pravděpodobnost, že na jedné normostraně textu autor neudělá ani jeden překlep? Víme, že P(X = k) = λk k! e−λ. Tedy P(X = 0) = (1.8)0 0! e−1.8 = e−1.8 = 0.165.</span></div>

</div>

<a class="source-page" id="strana-67" href="assets/BI-PST-Textbook.pdf#page=67">Strana 67</a>

### 3.7.8 Shrnutí důležitých diskrétních rozdělení {#subsubsection-3-7-8}

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> <em>Bernoulliho</em> (Alternativní) rozdělení s parametrem <em>p</em>, 0 ≤ <em>p</em> ≤ 1, <em>X</em> ∼ Be(<em>p</em>): (jiná běžná značení <em>X</em> ∼ Bernoulli(<em>p</em>), <em>X</em> ∼ Alt(<em>p</em>)) (Jeden hod nevyvážnou mincí s pravděpodobností hlavy <em>p</em>.)</li>
</ul>

<div class="facsimile" style="width:26.369em" data-crop="67,514,554,1377,601" data-label-masks=""><img src="assets/sazba/p067-514-554.webp" loading="lazy" width="863" height="47" alt=""><span class="transcript">P(1) = p, P(0) = q = 1 −p, E X = p, var X = p(1 −p).</span></div>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> <em>Binomické</em> rozdělení s parametrem <em>p</em>, 0 ≤ <em>p</em> ≤ 1, <em>X</em> ∼ Binom(<em>n, p</em>), Bin(<em>n, p</em>): (Počet hlav v <em>n</em> hodech nevyvážnou mincí.)</li>
</ul>

<div class="facsimile" style="width:28.142em" data-crop="67,485,753,1406,850" data-label-masks=""><img src="assets/sazba/p067-485-753.webp" loading="lazy" width="921" height="97" alt=""><span class="transcript">! n k pk(1 −p)n−k, E X = np, var X = np(1 −p). P(X = k) =</span></div>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> <em>Geometrické</em> rozdělení s parametrem <em>p</em>, 0<em> &lt; p &lt;</em> 1, <em>X</em> ∼ Geom(<em>p</em>): (Počet hodů nevyvážnou mincí, než padne první hlava.)</li>
</ul>

<div class="facsimile" style="width:29.364em" data-crop="67,465,999,1426,1090" data-label-masks=""><img src="assets/sazba/p067-465-999.webp" loading="lazy" width="961" height="91" alt=""><span class="transcript">p, var X = 1 −p P(X = k) = (1 −p)k−1p, k = 1, 2, . . . , E X = 1 p2 .</span></div>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> <em>Poissonovo</em> rozdělení s parametrem <em>λ &gt;</em> 0, <em>X</em> ∼ Poisson(<em>λ</em>): (V jistém smyslu limita binomického pro <em>n</em> → ∞.)</li>
</ul>

<div class="facsimile" style="width:24.842em" data-crop="67,539,1234,1352,1330" data-label-masks=""><img src="assets/sazba/p067-539-1234.webp" loading="lazy" width="813" height="96" alt=""><span class="transcript">P(X = k) = λk k! e−λ, k = 0, 1, 2, . . . , E X = var X = λ.</span></div>

## 3.8 Důležitá spojitá rozdělení {#subsection-3-8}

### 3.8.1 Rovnoměrné rozdělení {#subsubsection-3-8-1}

<div class="admonition definition"><p class="admonition-title">Definice 3.72.</p>

<p>Náhodná veličina<em> X</em> má<em> rovnoměrné</em> (uniformní) rozdělení na intervalu (<em>a, b</em>), kde <em>a &lt; b</em>, pokud je její hustota na tomto intervalu konstantní:</p>

<div class="facsimile" style="width:15.003em" data-crop="67,650,1627,1141,1771" data-label-masks=""><img src="assets/sazba/p067-650-1627.webp" loading="lazy" width="491" height="144" alt=""><span class="transcript">1 b −a pro x ∈(a, b),    fX(x) = 0 jinde.  </span></div>

<p>Značení: <em>X</em> ∼ Unif(<em>a, b</em>), <em>X</em> ∼ U(<em>a, b</em>).</p>

<p>Normalizace: Ověříme snadno, plocha pod grafem hustoty musí být rovna jedné:</p>

<div class="facsimile" style="width:23.222em" data-crop="67,521,1930,1281,2059" data-label-masks=""><img src="assets/sazba/p067-521-1930.webp" loading="lazy" width="760" height="129" alt=""><span class="transcript">∞ Z b Z b = b −a  x b −a 1 b −a dx = fX(x) dx = b −a = 1. a a −∞</span></div>

<p>Distribuční funkce:</p>

<div class="facsimile" style="width:26.125em" data-crop="67,477,2137,1332,2264" data-label-masks=""><img src="assets/sazba/p067-477-2137.webp" loading="lazy" width="855" height="127" alt=""><span class="transcript">x Z x = x −a  t b −a 1 b −adt = b −a pro x ∈[a, b]. FX(x) = a a</span></div>

</div>

<a class="source-page" id="strana-68" href="assets/BI-PST-Textbook.pdf#page=68">Strana 68</a>

<h4 class="topic-heading"><strong>Rovnoměrné rozdělení – graf hustoty</strong></h4>

<div class="facsimile" style="width:19.067em" data-crop="68,598,403,1222,780" data-label-masks=""><img src="assets/sazba/p068-598-403.webp" loading="lazy" width="624" height="377" alt=""><span class="transcript">fX 1 b−a x b a</span></div>

<h4 class="topic-heading"><strong>Rovnoměrné rozdělení – střední hodnota a rozptyl</strong></h4>

<div class="admonition example"><p class="admonition-title">Příklad 3.73.</p>

<p><em>Rovnoměrná náhodná veličina X</em> ∼ U(<em>a, b</em>)<em>:</em></p>

<div class="facsimile" style="width:33.519em" data-crop="68,356,938,1453,1517" data-label-masks=""><img src="assets/sazba/p068-356-938.webp" loading="lazy" width="1097" height="579" alt=""><span class="transcript">1 b −a pro x ∈(a, b),    fX(x) = 0 jinde.   ∞ Z b Z #b = b2 −a2 &quot; x2 x b −a dx = 2(b −a) = a + b 2 . E X = x fX(x) dx = 2(b −a) a a −∞ ∞ Z b Z #b = · · · = a2 + ab + b2 &quot; x2 x3 E(X2) = x2fX(x) dx = b −a dx = 3 . 3(b −a) a a −∞ var(X) = E(X2) −(E X)2 = a2 + ab + b2 3 −(a + b)2 4 = · · · = (b −a)2 12 .</span></div>

</div>

### 3.8.2 Exponenciální rozdělení {#subsubsection-3-8-2}

<p>Často se používá pro modelování času, v teorii náhodných procesů a systémů hromadné ob&shy;sluhy – tzv. Poissonův proces má nezávislé exponenciální časy mezi událostmi.</p>

<div class="admonition definition"><p class="admonition-title">Definice 3.74.</p>

<div class="facsimile" style="width:40.914em" data-crop="68,235,1704,1574,1899" data-label-masks="8,2,140,35 140,2,150,35 150,2,228,35"><img src="assets/sazba/p068-235-1704.webp" loading="lazy" width="1339" height="195" alt=""><span class="transcript">Náhodná veličina X má exponenciální rozdělení s parametrem λ &gt; 0, jestliže má její hustota tvar: λe−λx pro x ∈[0, ∞),   fX(x) = 0 jinde. </span></div>

<p>Značení: <em>X</em> ∼ Exp(<em>λ</em>).</p>

<div class="facsimile" style="width:32.786em" data-crop="68,235,1959,1308,2264" data-label-masks=""><img src="assets/sazba/p068-235-1959.webp" loading="lazy" width="1073" height="305" alt=""><span class="transcript">Normalizace: ∞ Z ∞ Z #∞ &quot; λe−λx 0 = 0 −λ 0 λe−λxdx = fX(x)dx = −λ = 1. −λ −∞ Distribuční funkce: x Z #x &quot; λe−λt 0 λe−λtdt = 0 = 1 −e−λx. FX(x) = −λ</span></div>

</div>

<a class="source-page" id="strana-69" href="assets/BI-PST-Textbook.pdf#page=69">Strana 69</a>

<h4 class="topic-heading"><strong>Exponenciální rozdělení – graf hustoty</strong></h4>

<div class="facsimile" style="width:18.669em" data-crop="69,604,431,1215,898" data-label-masks=""><img src="assets/sazba/p069-604-431.webp" loading="lazy" width="611" height="467" alt=""><span class="transcript">2 fX fX = λe−λx λ = 2 1 λ = 1 1 2 λ = 1 2 0 x</span></div>

<h4 class="topic-heading"><strong>Exponenciální rozdělení – střední hodnota a rozptyl</strong></h4>

<div class="admonition example"><p class="admonition-title">Příklad 3.75.</p>

<p><em>Exponenciální náhodná veličina X</em> ∼ Exp(<em>λ</em>)<em>:</em></p>

<div class="facsimile" style="width:13.628em" data-crop="69,672,1130,1118,1256" data-label-masks=""><img src="assets/sazba/p069-672-1130.webp" loading="lazy" width="446" height="126" alt=""><span class="transcript">λe−λx pro x ≥0,   fX(x) = 0 jinde. </span></div>

<div class="facsimile" style="width:39.814em" data-crop="69,252,1329,1555,1648" data-label-masks=""><img src="assets/sazba/p069-252-1329.webp" loading="lazy" width="1303" height="319" alt=""><span class="transcript">∞ Z ∞ Z ∞ Z ∞ −e−λx  0 = 1 −xe−λx∞ 0 e−λx dx = per partes = 0 xλe−λxdx  E(X) = 0 x fX(x) dx = 0 + λ λ ∞ Z ∞ Z ∞ Z ∞ Z 0 2xe−λx dx = 2 λ 0 xλe−λx = 2 −x2e−λx∞ 0 x2 fX(x) dx = 0 x2λe−λx per partes = E(X2) =  0 + λ2 λ2 −1 λ2 = 1 var(X) = E(X2) −(E(X))2 = 2 λ2</span></div>

</div>

<h4 class="topic-heading"><strong>Exponenciální rozdělení – příklad</strong></h4>

<div class="admonition example"><p class="admonition-title">Příklad 3.76</p>

<div class="facsimile" style="width:40.914em" data-crop="69,235,1783,1574,2037" data-label-masks="8,2,129,35 129,2,143,35 143,2,209,35"><img src="assets/sazba/p069-235-1783.webp" loading="lazy" width="1339" height="254" alt=""><span class="transcript">(– životnost lampy projektoru). Doba, po kterou vydrží svítit lampa projek- toru, než se porouchá, se řídí exponenciálním rozdělením s parametrem λ = 1 100 (počítáno v hodinách). Jaká je střední doba do poruchy lampy? Víme, že E X = 1 λ = 1 1 100 = 100 hodin.</span></div>

<p>Jaká je pravděpodobnost, že lampa vydrží svítit déle než 50 hodin? Hledáme</p>

<div class="facsimile" style="width:28.753em" data-crop="69,434,2134,1375,2264" data-label-masks=""><img src="assets/sazba/p069-434-2134.webp" loading="lazy" width="941" height="130" alt=""><span class="transcript">∞ Z #∞ &quot; λe−λt 50 = e− 1 100 50 = e−1/2 .= 0.606. 50 λe−λtdt = P(X &gt; 50) = −λ</span></div>

</div>

<a class="source-page" id="strana-70" href="assets/BI-PST-Textbook.pdf#page=70">Strana 70</a>

### 3.8.3 Normální rozdělení {#subsubsection-3-8-3}

<p>Normální rozdělení se používá pro modelování veličin pozorovatelných v přírodě, jako je výška nebo váha. Zároveň jej lze použít pro aproximaci chování součtů či průměrů náhodných veličin</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">–</span> více později.</li>
</ul>

<div class="admonition definition"><p class="admonition-title">Definice 3.77.</p>

<div class="facsimile" style="width:40.914em" data-crop="70,235,546,1574,750" data-label-masks="8,7,140,40 140,7,153,40 153,7,231,40"><img src="assets/sazba/p070-235-546.webp" loading="lazy" width="1339" height="204" alt=""><span class="transcript">Náhodná veličina X má normální (Gaussovo) rozdělení s parametry µ ∈R a σ2 &gt; 0, jestliže platí: 2πσ2 e−(x−µ)2 fX(x) = 1 √ 2σ2 pro x ∈(−∞, ∞).</span></div>

<p>Značení: <em>X</em> ∼ N(<em>µ, σ</em><sup>2</sup>).</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> Pozor: některé knihy a programy používají <em>X</em> ∼ N(<em>µ, σ</em>).</li>
</ul>

<div class="facsimile" style="width:20.289em" data-crop="70,275,878,939,955" data-label-masks=""><img src="assets/sazba/p070-275-878.webp" loading="lazy" width="664" height="77" alt=""><span class="transcript">• Symbolem σ v dalším textu myslíme √ σ2.</span></div>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> N(0<em>,</em> 1) nazýváme <em>standardní normální</em> rozdělení.</li>
</ul>

<p>Distribuční funkce:</p>

<p>Nelze vyjádřit analyticky, pouze vypočítat numericky. Distribuční funkce pro standardní normální rozdělení se značí Φ a její hodnoty jsou tabelovány.</p>

<p><strong>Standardní normální rozdělení</strong> N<strong>(0<em>,</em> 1) – graf hustoty</strong></p>

<div class="facsimile" style="width:22.458em" data-crop="70,542,1284,1277,1838" data-label-masks=""><img src="assets/sazba/p070-542-1284.webp" loading="lazy" width="735" height="554" alt=""><span class="transcript">0.5 fX(x) 0.4 2πe−x2 2 1 √ 0.3 0.2 0.1 −4 −3 −2 −1 0 1 2 3 4 x</span></div>

<p><strong>Hustota normálního rozdělení:</strong> <em>X</em> ∼ N(<em>µ, σ</em><sup>2</sup>)</p>

<div class="facsimile" style="width:26.369em" data-crop="70,467,1940,1330,2205" data-label-masks=""><img src="assets/sazba/p070-467-1940.webp" loading="lazy" width="863" height="265" alt="Obrázek, strana 70"><span class="transcript"></span></div>

<a class="source-page" id="strana-71" href="assets/BI-PST-Textbook.pdf#page=71">Strana 71</a>

<p><strong>Hustota normálního rozdělení:</strong> <em>X</em> ∼ N(<em>µ, σ</em><sup>2</sup>)</p>

<div class="facsimile" style="width:26.369em" data-crop="71,467,390,1330,694" data-label-masks=""><img src="assets/sazba/p071-467-390.webp" loading="lazy" width="863" height="304" alt=""><span class="transcript">Μ￿3Σ Μ￿2Σ Μ￿Σ Μ Μ￿Σ Μ￿2Σ Μ￿3Σ</span></div>

<p><strong>Hustota normálního rozdělení:</strong> <em>Z</em> ∼ N(0<em>,</em> 1)</p>

<div class="facsimile" style="width:26.369em" data-crop="71,467,804,1330,1108" data-label-masks=""><img src="assets/sazba/p071-467-804.webp" loading="lazy" width="863" height="304" alt=""><span class="transcript">￿3 ￿2 ￿1 0 1 2 3</span></div>

</div>

<h4 class="topic-heading"><strong>Hustoty normálního rozdělení</strong></h4>

<div class="facsimile" style="width:26.522em" data-crop="71,465,1200,1333,1579" data-label-masks=""><img src="assets/sazba/p071-465-1200.webp" loading="lazy" width="868" height="379" alt=""><span class="transcript">N(5,1/4) 0.8 N(0,1) N(-1,4) ￿6 ￿4 ￿2 2 4 6</span></div>

<h4 class="topic-heading"><strong>Normální rozdělení – střední hodnota a rozptyl</strong></h4>

<div class="admonition example"><p class="admonition-title">Příklad 3.78.</p>

<p><em>Normální náhodná veličina X</em> ∼ N(<em>µ, σ</em><sup>2</sup>)<em>:</em></p>

<div class="facsimile" style="width:20.992em" data-crop="71,561,1778,1248,1876" data-label-masks=""><img src="assets/sazba/p071-561-1778.webp" loading="lazy" width="687" height="98" alt=""><span class="transcript">2πσ2 e−(x−µ)2 fX(x) = 1 √ 2σ2 pro x ∈(−∞, ∞).</span></div>

<div class="facsimile" style="width:20.319em" data-crop="71,572,1929,1237,2134" data-label-masks=""><img src="assets/sazba/p071-572-1929.webp" loading="lazy" width="665" height="205" alt=""><span class="transcript">∞ Z 2πσ2 e−(x−µ)2 x 1 √ 2σ2 dx substituce = µ E(X) = −∞ var(X) = σ2.</span></div>

<p>Toto je opět složitý výpočet, stejně jak normalizace normálního rozdělení, který s matemati&shy;kou, kterou máme, neumíme provést.</p>

</div>

<a class="source-page" id="strana-72" href="assets/BI-PST-Textbook.pdf#page=72">Strana 72</a>

### 3.8.4 Standardizace obecné náhodné veličiny {#subsubsection-3-8-4}

<p>Mějme náhodnou veličinu <em>X</em> se střední hodnotou E<em> X</em> = <em>µ</em> a rozptylem var<em> X</em> = <em>σ</em><sup>2</sup>. Tato veličina nemusí být spojitá.</p>

<p>Pokusme se ji co nejjednodušeji <em>převést na</em> veličinu <em>Z</em> s parametry E<em> Z</em> = 0 a var<em> Z</em> = 1 (<em>standardizace</em>):</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> Odečteme střední hodnotu <em>µ</em>. Potom</li>
</ul>

<div class="facsimile" style="width:36.911em" data-crop="72,275,656,1483,900" data-label-masks=""><img src="assets/sazba/p072-275-656.webp" loading="lazy" width="1208" height="244" alt=""><span class="transcript">E(X −µ) = E X −µ = 0 a var(X −µ) = var X = σ2. • Přeškálujeme hodnotou σ = √ var X σ2 = σ2 = E(X −µ) = var(X −µ) X −µ X −µ   σ2 = 1. E σ = 0 a var σ σ</span></div>

<p>Hledaná transformace je tedy <em>lineární</em> a náhodná veličina</p>

<div class="facsimile" style="width:5.439em" data-crop="72,814,987,992,1078" data-label-masks=""><img src="assets/sazba/p072-814-987.webp" loading="lazy" width="178" height="91" alt=""><span class="transcript">Z = X −µ σ</span></div>

<p>má skutečně nulovou střední hodnotu a jednotkový rozptyl.</p>

### 3.8.5 Standardizace normální náhodné veličiny {#subsubsection-3-8-5}

<p>Pro praktické použití nás bude nejvíce zajímat standardizování náhodné veličiny s normálním rozdělením.</p>

<div class="admonition theorem"><p class="admonition-title">Věta 3.79.</p>

<div class="facsimile" style="width:40.914em" data-crop="72,235,1336,1574,1540" data-label-masks="8,9,85,42 85,9,100,42 100,9,178,42"><img src="assets/sazba/p072-235-1336.webp" loading="lazy" width="1339" height="204" alt=""><span class="transcript">Nechť náhodná veličina X má normální rozdělení X ∼N(µ, σ2). Pak náhodná veličina Z = X −µ σ má standardní normální rozdělení, tedy Z ∼N(0, 1).</span></div>

</div>

<details class="proof"><summary>Důkaz.</summary>

<div class="facsimile" style="width:36.086em" data-crop="72,392,1612,1573,1898" data-label-masks=""><img src="assets/sazba/p072-392-1612.webp" loading="lazy" width="1181" height="286" alt=""><span class="transcript">X −µ  FZ(z) = P(Z ≤z) = P σ ≤z = P (X ≤σz + µ) = FX(σz + µ) fZ(z) = ∂FZ ∂z (z) = ∂FX ∂z (σz + µ) = σfX(σz + µ) 2πσ2 e−(σz+µ−µ)2 = σ 1 √ 2σ2 = 1 √ 2πe−z2 2 .</span></div>

</details>

<div class="admonition note"><p class="admonition-title">Poznámka 3.80.</p>

<div class="facsimile" style="width:40.914em" data-crop="72,235,1917,1574,2264" data-label-masks="8,3,153,35 153,3,167,35 167,3,225,35 225,3,235,35"><img src="assets/sazba/p072-235-1917.webp" loading="lazy" width="1339" height="347" alt=""><span class="transcript">Předchozí věta: Pokud X ∼N(µ, σ2), pak Z = X−µ σ ∼N(0, 1). se používá pro získání hodnot distribuční funkce X z tabulek pro standardní normální veličinu Z: X −µ σ ≤x −µ  FX(x) = P(X ≤x) = P σ Z ≤x −µ x −µ    . = P = Φ σ σ</span></div>

</div>

<a class="source-page" id="strana-73" href="assets/BI-PST-Textbook.pdf#page=73">Strana 73</a>

<div class="facsimile" style="width:33.550em" data-crop="73,235,341,1333,758" data-label-masks=""><img src="assets/sazba/p073-235-341.webp" loading="lazy" width="1098" height="417" alt=""><span class="transcript">Standardizace normálního rozdělení – graf (X-3)/2 ~ N(0,1) X~N(3,4) X-3~N(0,4) ￿6 ￿4 ￿2 2 4 6 8</span></div>

<h4 class="topic-heading"><strong>Normální rozdělení – příklad</strong></h4>

<div class="admonition example"><p class="admonition-title">Příklad 3.81</p>

<div class="facsimile" style="width:40.914em" data-crop="73,235,882,1574,1385" data-label-masks="8,3,129,36 129,3,141,36 141,3,208,36"><img src="assets/sazba/p073-235-882.webp" loading="lazy" width="1339" height="503" alt=""><span class="transcript">(– výlov). Hmotnost kaprů v rybníce se řídí normálním rozdělením se střední hodnotou 2.5 kg a směrodatnou odchylkou 300 g. Jaká je pravděpodobnost, že vylovíme většího než tříkilového kapra? Hmotnost náhodně vyloveného kapra má rozdělení N(µ, σ2), kde µ = 2.5 a σ2 = (0.3)2. Víme, že Z = X−µ σ má standardní normální rozdělení N(0, 1). P(X &gt; 3) = 1 −P(X ≤3) doplňek X −µ σ ≤3 −µ  = 1 −P standardizace σ = 1 −P(Z ≤3 −2.5 0.3 ) .= 1 −P(Z ≤1.67) dosazení = 1 −Φ(1.67) Z ∼N(0, 1) .= 1 −0.9525 = 0.0475 tabulky.</span></div>

<p><strong>Tabulka hodnot distribuční funkce</strong> Φ <strong>standardního normálního rozdělení</strong> N(0<em>,</em> 1)</p>

<div class="facsimile" style="width:40.975em" data-crop="73,234,1466,1575,2263" data-label-masks=""><img src="assets/sazba/p073-234-1466.webp" loading="lazy" width="1341" height="797" alt=""><span class="transcript">Φ(x) x .00 .01 .02 .03 .04 .05 .06 .07 .08 .09 0.0 0.5000 0.5040 0.5080 0.5120 0.5160 0.5199 0.5239 0.5279 0.5319 0.5359 0.1 0.5398 0.5438 0.5478 0.5517 0.5557 0.5596 0.5636 0.5675 0.5714 0.5753 0.2 0.5793 0.5832 0.5871 0.5910 0.5948 0.5987 0.6026 0.6064 0.6103 0.6141 0.3 0.6179 0.6217 0.6255 0.6293 0.6331 0.6368 0.6406 0.6443 0.6480 0.6517 0.4 0.6554 0.6591 0.6628 0.6664 0.6700 0.6736 0.6772 0.6808 0.6844 0.6879 0.5 0.6915 0.6950 0.6985 0.7019 0.7054 0.7088 0.7123 0.7157 0.7190 0.7224 0.6 0.7257 0.7291 0.7324 0.7357 0.7389 0.7422 0.7454 0.7486 0.7517 0.7549 0.7 0.7580 0.7611 0.7642 0.7673 0.7703 0.7734 0.7764 0.7794 0.7823 0.7852 0.8 0.7881 0.7910 0.7939 0.7967 0.7995 0.8023 0.8051 0.8078 0.8106 0.8133 0.9 0.8159 0.8186 0.8212 0.8238 0.8264 0.8289 0.8315 0.8340 0.8365 0.8389 1.0 0.8413 0.8438 0.8461 0.8485 0.8508 0.8531 0.8554 0.8577 0.8599 0.8621 1.1 0.8643 0.8665 0.8686 0.8708 0.8729 0.8749 0.8770 0.8790 0.8810 0.8830 1.2 0.8849 0.8869 0.8888 0.8907 0.8925 0.8944 0.8962 0.8980 0.8997 0.9015 1.3 0.9032 0.9049 0.9066 0.9082 0.9099 0.9115 0.9131 0.9147 0.9162 0.9177 1.4 0.9192 0.9207 0.9222 0.9236 0.9251 0.9265 0.9279 0.9292 0.9306 0.9319 1.5 0.9332 0.9345 0.9357 0.9370 0.9382 0.9394 0.9406 0.9418 0.9429 0.9441 1.6 0.9452 0.9463 0.9474 0.9484 0.9495 0.9505 0.9515 0.9525 0.9535 0.9545 1.7 0.9554 0.9564 0.9573 0.9582 0.9591 0.9599 0.9608 0.9616 0.9625 0.9633 1.8 0.9641 0.9649 0.9656 0.9664 0.9671 0.9678 0.9686 0.9693 0.9699 0.9706</span></div>

</div>

<a class="source-page" id="strana-74" href="assets/BI-PST-Textbook.pdf#page=74">Strana 74</a>

### 3.8.6 Shrnutí důležitých spojitých rozdělení {#subsubsection-3-8-6}

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> <em>Rovnoměrné</em> rozdělení na intervalu [<em>a, b</em>], <em>X</em> ∼ Unif(<em>a, b</em>):</li>
</ul>

<div class="facsimile" style="width:26.369em" data-crop="74,514,465,1377,560" data-label-masks=""><img src="assets/sazba/p074-514-465.webp" loading="lazy" width="863" height="95" alt=""><span class="transcript">2 , var X = (b −a)2 fX(x) = 1 b −a, x ∈[a, b] E X = a + b 12 .</span></div>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> <em>Exponenciální</em> rozdělení s parametrem <em>λ &gt;</em> 0, <em>X</em> ∼ Exp(<em>λ</em>):</li>
</ul>

<div class="facsimile" style="width:34.681em" data-crop="74,275,656,1410,943" data-label-masks=""><img src="assets/sazba/p074-275-656.webp" loading="lazy" width="1135" height="287" alt=""><span class="transcript">fX(x) = λe−λx, x ∈[0, ∞) E X = 1 λ, var X = 1 λ2 . • Normální (Gaussovo) rozdělení s parametry µ ∈R a σ2 &gt; 0, X ∼N(µ, σ2): 2πσ2 e−(x−µ)2 fX(x) = 1 √ 2σ2 , x ∈(−∞, ∞) E X = µ, var X = σ2.</span></div>
