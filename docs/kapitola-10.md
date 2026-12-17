<a class="source-page" id="strana-146" href="assets/BI-PST-Textbook.pdf#page=146">Strana 146</a>

# 10 Lineární regrese {#section-10}

## 10.1 Kovariance a korelace {#subsection-10-1}

<h3 class="topic-heading"><strong>Kovariance a korelace</strong></h3>

<p>Chceme prozkoumat souvislost mezi dvěma náhodnými veličinami. Někdy můžeme před&shy;pokládat, že na sobě náhodné veličiny závisí, někdy zase čekáme, že se navzájem neovlivňují.</p>

<div class="admonition example"><p class="admonition-title">Příklady 10.1.</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span>Výška otce a výška syna.</li>
<li><span class="item-marker" aria-hidden="true">•</span>Tělesná výška a váha.</li>
<li><span class="item-marker" aria-hidden="true">•</span>Průměrná teplota v regionu a zeměpisná šířka.</li>
<li><span class="item-marker" aria-hidden="true">•</span>Příjem a délka studia.</li>
<li><span class="item-marker" aria-hidden="true">•</span>Počet čápů a počet novorozenců ve městě (viz literatura).</li>
</ul>

<p>Nejprve budeme souvislost veličin modelovat pomocí <em>korelace</em>.</p>

</div>

<h3 class="topic-heading"><strong>Kovariance a korelace</strong></h3>

<p><em>Kovariance</em> dvou náhodných veličin <em>X</em> a <em>Y</em> je definována následovně:</p>

<div class="facsimile" style="width:16.531em" data-crop="146,634,1304,1175,1351" data-label-masks=""><img src="assets/sazba/p146-634-1304.webp" loading="lazy" width="541" height="47" alt=""><span class="transcript">cov(X, Y ) = E[(X −E X)(Y −E Y )]</span></div>

<p>a dá se vyjádřit jako</p>

<div class="facsimile" style="width:14.025em" data-crop="146,675,1426,1134,1472" data-label-masks=""><img src="assets/sazba/p146-675-1426.webp" loading="lazy" width="459" height="46" alt=""><span class="transcript">cov(X, Y ) = E[XY ] −E X E Y.</span></div>

<p><em>Korelační koeficient</em> je definován jako</p>

<div class="facsimile" style="width:10.450em" data-crop="146,732,1562,1074,1656" data-label-masks=""><img src="assets/sazba/p146-732-1562.webp" loading="lazy" width="342" height="94" alt=""><span class="transcript">ρX,Y = cov(X, Y ) √ √ var X var Y</span></div>

<p>a udává míru vzájemné <em>lineární závislosti</em> mezi <em>X</em> a <em>Y</em> .</p>

<h3 class="topic-heading"><strong>Kovariance a korelace</strong></h3>

<div class="admonition theorem"><p class="admonition-title">Věta 10.2.</p>

<p><em>Pro korelační koeficient ρ</em><sub><em>X,Y</em></sub> <em>platí:</em></p>

<div class="facsimile" style="width:8.067em" data-crop="146,260,1916,524,1967" data-label-masks=""><img src="assets/sazba/p146-260-1916.webp" loading="lazy" width="264" height="51" alt=""><span class="transcript">i) ρX,Y ∈[−1, 1].</span></div>

<ol class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">ii)</span><em>Když jsou X a Y nezávislé, pak ρ</em><sub><em>X,Y</em></sub> = 0 <em>(veličiny jsou nekorelované).</em></li>
<li><span class="item-marker" aria-hidden="true">iii)</span><em>Když Y</em> =<em> a</em> +<em> bX pro b &gt;</em> 0<em>, pak ρ</em><sub><em>X,Y</em></sub> = 1<em>.</em></li>
<li><span class="item-marker" aria-hidden="true">iv)</span><em>Když Y</em> =<em> a</em> +<em> bX pro b &lt;</em> 0<em>, pak ρ</em><sub><em>X,Y</em></sub> = −1<em>.</em></li>
</ol>

</div>

<details class="proof"><summary>Důkaz.</summary>

<div class="facsimile" style="width:40.883em" data-crop="146,235,2210,1573,2248" data-label-masks="7,3,105,36"><img src="assets/sazba/p146-235-2210.webp" loading="lazy" width="1338" height="38" alt=""><span class="transcript">Viz přednáška 7.</span></div>

</details>

<a class="source-page" id="strana-147" href="assets/BI-PST-Textbook.pdf#page=147">Strana 147</a>

<h3 class="topic-heading"><strong>Korelace – výběr 1000 hodnot</strong></h3>

<div class="facsimile" style="width:25.269em" data-crop="147,496,430,1323,980" data-label-masks=""><img src="assets/sazba/p147-496-430.webp" loading="lazy" width="827" height="550" alt=""><span class="transcript">10 Y ρ = 0 5 X −4 −3 −2 −1 1 2 3 4 −5 −10</span></div>

<h3 class="topic-heading"><strong>Korelace – výběr 1000 hodnot</strong></h3>

<div class="facsimile" style="width:25.269em" data-crop="147,496,1120,1323,1670" data-label-masks=""><img src="assets/sazba/p147-496-1120.webp" loading="lazy" width="827" height="550" alt=""><span class="transcript">10 Y ρ = 0.7 5 X −4 −3 −2 −1 1 2 3 4 −5 −10</span></div>

<h3 class="topic-heading"><strong>Kovariance a korelace – odhad</strong></h3>

<p>Na základě náhodného výběru dvojic (<em>X</em><sub>1</sub><em>, Y</em><sub>1</sub>)<em>, ...,</em> (<em>X</em><sub><em>n</em></sub><em>, Y</em><sub><em>n</em></sub>) lze kovarianci odhadnout po&shy;mocí <em>výběrové kovariance</em>:</p>

<div class="facsimile" style="width:40.914em" data-crop="147,235,1874,1574,2262" data-label-masks=""><img src="assets/sazba/p147-235-1874.webp" loading="lazy" width="1339" height="388" alt=""><span class="transcript">n X sX,Y = 1 n −1 (Xi −¯Xn)(Yi −¯Yn). i=1 Korelační koeficient pak můžeme odhadnout pomocí výběrového korelačního koeficientu jako: rX,Y = sX,Y , sXsY q q s2 s2 kde sX = X a sY = Y jsou výběrové směrodatné odchylky X a Y .</span></div>

<a class="source-page" id="strana-148" href="assets/BI-PST-Textbook.pdf#page=148">Strana 148</a>

<h3 class="topic-heading"><strong>Výběrová kovariance a korelace – vlastnosti</strong></h3>

<p>Výběrovou kovarianci můžeme přepsat jako</p>

<div class="facsimile" style="width:16.592em" data-crop="148,633,434,1176,754" data-label-masks=""><img src="assets/sazba/p148-633-434.webp" loading="lazy" width="543" height="320" alt=""><span class="transcript">n X sX,Y = 1 n −1 (Xi −¯Xn)(Yi −¯Yn) i=1  n X ! = 1 n −1 XiYi −n ¯Xn ¯Yn i=1 n X   ! = n n −1 1 n XiYi −¯Xn ¯Yn . i=1</span></div>

<p>Ze zákona velkých čísel pak plyne, že se jedná o<em> konzistentní</em> odhad skutečné kovariance. Dá se ukázat, že je to také<em> nestranný</em> odhad. Protože jsou výběrové rozptyly konzistentními odhady skutečných rozptylů, je i výběrový korelační koeficient konzistentním odhadem korelačního koeficientu.</p>

<h3 class="topic-heading"><strong>Odhad korelace – příklad</strong></h3>

<div class="admonition example"><p class="admonition-title">Příklad 10.3 <span class="statement-name">(– souvislost výšky otců a synů)<strong>.</strong></span></p>

<p>Chceme odhadnout míru korelace mezi výškami otců a jejich synů. Změřili jsme výšku pěti dvojic otců a jejich dospělých synů a získali jsme:</p>

<div class="facsimile" style="width:22.581em" data-crop="148,535,1130,1274,1218" data-label-masks=""><img src="assets/sazba/p148-535-1130.webp" loading="lazy" width="739" height="88" alt=""><span class="transcript">výška otce [cm] Xi 172 176 180 184 186 výška syna [cm] Yi 178 183 180 188 190</span></div>

<p>Z dat jsme spočítali tyto charakteristiky:</p>

<div class="facsimile" style="width:18.058em" data-crop="148,609,1287,1200,1615" data-label-masks=""><img src="assets/sazba/p148-609-1287.webp" loading="lazy" width="591" height="328" alt=""><span class="transcript">n X n X Xi = 898, Yi = 919, i=1 i=1 n X n X Y 2 X2 i = 169017, i = 161412, i=1 i=1 n X XiYi = 165156. i=1</span></div>

</div>

<h3 class="topic-heading"><strong>Odhad korelace – příklad</strong></h3>

<div class="admonition example"><p class="admonition-title">Příklad 10.3 <span class="statement-name">(– souvislost výšky otců a synů, pokračování)<strong>.</strong></span></p>

<p>Z naměřených charakteristik spo&shy;čítáme výběrové průměry, rozptyly a kovarianci:</p>

<div class="facsimile" style="width:30.464em" data-crop="148,406,1799,1403,2247" data-label-masks=""><img src="assets/sazba/p148-406-1799.webp" loading="lazy" width="997" height="448" alt=""><span class="transcript">n X n X ¯Xn = 1 Xi = 898 5 = 179.6, ¯Yn = 1 Yi = 919 5 = 183.8, n n i=1 i=1  n X ! X = 1 n −1 = 1 i −n ¯X2 161412 −5 · 179.62 = 32.8, s2 X2 4  n i=1  n X ! Y = 1 n −1 = 1 i −n ¯Y 2 s2 Y 2 169017 −5 · 183.82 = 26.2, 4  n i=1  n X ! sX,Y = 1 n −1 = 1 XiYi −n ¯Xn ¯Yn 4 (165156 −5 · 179.6 · 183.8) = 25.9. i=1</span></div>

<a class="source-page" id="strana-149" href="assets/BI-PST-Textbook.pdf#page=149">Strana 149</a>

<p>Výběrový korelační koeficient je pak</p>

<div class="facsimile" style="width:16.531em" data-crop="149,634,408,1175,503" data-label-masks=""><img src="assets/sazba/p149-634-408.webp" loading="lazy" width="541" height="95" alt=""><span class="transcript">= 25.9 √ rX,Y = sX,Y p 32.8 · 26.2 .= 0.883. s2 Xs2 Y</span></div>

<p>Můžeme říct, že mezi výškami otců a jejich synů je silná pozitivní korelace. Výběrový korelační koefi&shy;cient můžeme v R spočítat pomocí funkce cor(height_father,height_son).</p>

</div>

<h3 class="topic-heading"><strong>Odhad korelace – příklad</strong></h3>

<div class="facsimile" style="width:30.861em" data-crop="149,362,730,1372,1430" data-label-masks=""><img src="assets/sazba/p149-362-730.webp" loading="lazy" width="1010" height="700" alt=""><span class="transcript">178 180 182 184 186 188 190 + + height_son + + + 172 174 176 178 180 182 184 186 height_father</span></div>

<h3 class="topic-heading"><strong>Testování nulovosti korelace</strong></h3>

<p>Chceme být schopni určit, zda je korelace mezi veličinami <em>statisticky významná</em>. K tomu nám pomůže následující tvrzení:</p>

<div class="admonition theorem"><p class="admonition-title">Věta 10.4.</p>

<div class="facsimile" style="width:40.914em" data-crop="149,235,1653,1574,1824" data-label-masks="8,2,85,35 85,2,103,35 103,2,180,35"><img src="assets/sazba/p149-235-1653.webp" loading="lazy" width="1339" height="171" alt=""><span class="transcript">Pozorujeme-li nezávislé a normálně rozdělené dvojice, potom když ρX,Y = 0, statistika √ T = rX,Y q n −2 1 −r2 X,Y</span></div>

<p><em>má Studentovo t-rozdělení s n</em> − 2 <em>stupni volnosti.</em></p>

</div>

<details class="proof"><summary>Důkaz.</summary>

<div class="facsimile" style="width:40.883em" data-crop="149,235,1927,1573,1964" data-label-masks="7,3,105,35"><img src="assets/sazba/p149-235-1927.webp" loading="lazy" width="1338" height="37" alt=""><span class="transcript">Viz literatura.</span></div>

</details>

<p>Můžeme tedy testovat hypotézu <em>H</em><sub>0</sub> :<em> ρ</em><sub><em>X,Y</em></sub> = 0 a zamítnout ji ve prospěch <em>H</em><sub><em>A</em></sub> :<em> ρ</em><sub><em>X,Y</em></sub><sub≯</sub> = 0 na hladině významnosti<em> α</em>, pokud |<em>T</em>|<em> &gt; t</em><sub><em>α/</em></sub><sub>2</sub><sub><em>,n</em></sub><sub>−</sub><sub>2</sub>, tedy pokud je normovaný výběrový korelační koeficient významně daleko od nuly.</p>

<h3 class="topic-heading"><strong>Testování nulovosti korelace – příklad</strong></h3>

<a class="source-page" id="strana-150" href="assets/BI-PST-Textbook.pdf#page=150">Strana 150</a>

<div class="admonition example"><p class="admonition-title">Příklad 10.4</p>

<div class="facsimile" style="width:40.914em" data-crop="150,235,341,1574,555" data-label-masks="8,2,129,35 129,2,143,35 143,2,209,35"><img src="assets/sazba/p150-235-341.webp" loading="lazy" width="1339" height="214" alt=""><span class="transcript">(– souvislost výšky otců a synů, pokračování). Existuje statisticky významná souvislost mezi výškami otců a jejich synů? Testujme na hladině významnosti α = 5%. Zís- káme 1 −0.8832 √ √ n −2 .= 0.883 √ T = rX,Y q 3 .= 3.267. 1 −r2 X,Y</span></div>

<p>Příslušná kritická hodnota je <em>t</em><sub><em>α/</em></sub><sub>2</sub><sub><em>,n</em></sub><sub>−</sub><sub>2</sub> =<em> t</em><sub>0</sub><sub><em>.</em></sub><sub>025</sub><sub><em>,</em></sub><sub>3</sub> = 3<em>.</em>182<em>,</em> tedy</p>

<div class="facsimile" style="width:13.353em" data-crop="150,686,651,1123,702" data-label-masks=""><img src="assets/sazba/p150-686-651.webp" loading="lazy" width="437" height="51" alt=""><span class="transcript">3.267 = |T| &gt; t0.025,3 = 3.182.</span></div>

<p>Na hladině významnosti 5% zamítáme hypotézu, že mezi veličinami je nulová korelace. Mů&shy;žeme říct, že existuje<em> statisticky významná</em> pozitivní korelace mezi výškami otců a jejich synů.</p>

</div>

<h3 class="topic-heading"><strong>Testování nulovosti korelace – příklad</strong></h3>

<div class="admonition example"><p class="admonition-title">Příklad 10.4 <span class="statement-name">(– souvislost výšky otců a synů, pokračování)<strong>.</strong></span></p>

<p>Nulovost korelace lze v R testovat pomocí funkce cor.test:</p>

<p>&gt; cor.test(height_father,height_son)</p>

<p>Pearson’s product-moment correlation</p>

<div class="facsimile" style="width:28.294em" data-crop="150,235,1184,1161,1406" data-label-masks=""><img src="assets/sazba/p150-235-1184.webp" loading="lazy" width="926" height="222" alt=""><span class="transcript">data: height_father and height_son t = 3.267, df = 3, p-value = 0.04688 alternative hypothesis: true correlation is not equal to 0 95 percent confidence interval: 0.00564631 0.99229297 sample estimates:</span></div>

<p>cor 0.8835115</p>

<p>p-hodnota je menší než <em>α</em> = 5%, takže hypotézu nekorelovanosti můžeme zamítnout na hladině vý&shy;znamnosti 5%. Alternativně bychom se mohli rozhodnout pomocí t-statistiky <em>T</em> = 3<em>.</em>267.</p>

</div>

## 10.2 Regresní model {#subsection-10-2}

<p>Zajímáme se o <em>závislost</em> náhodné veličiny <em>Y na</em> vysvětlující <em>proměnné x</em>, kterou považujeme za <em>pevnou</em>.</p>

<div class="admonition example"><p class="admonition-title">Příklady 10.5.</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span>Počet aut na mostě v různou denní dobu.</li>
<li><span class="item-marker" aria-hidden="true">•</span>Rychlost větru v závislosti na nadmořské výšce.</li>
<li><span class="item-marker" aria-hidden="true">•</span>Výška člověka v závislosti na věku.</li>
<li><span class="item-marker" aria-hidden="true">•</span>Váha člověka v závislosti na jeho výšce.</li>
</ul>

<a class="source-page" id="strana-151" href="assets/BI-PST-Textbook.pdf#page=151">Strana 151</a>

<div class="facsimile" style="width:40.914em" data-crop="151,235,337,1574,467" data-label-masks=""><img src="assets/sazba/p151-235-337.webp" loading="lazy" width="1339" height="130" alt=""><span class="transcript">Mějme náhodnou veličinu Y = Y (x) závisející lineárně na vysvětlující proměnné x. Provedeme n nezávislých pozorování Yi = Y (xi) v bodech x1, . . . , xn a dostaneme dvojice (x1, Y1), . . . , (xn, Yn).</span></div>

<p>Na základě těchto dvojic chceme <em>analyzovat lineární závislost Y</em> =<em> Y</em> (<em>x</em>). Pro popis lineární závislosti použijeme <em>lineární regresní model</em></p>

<div class="facsimile" style="width:15.369em" data-crop="151,653,611,1156,662" data-label-masks=""><img src="assets/sazba/p151-653-611.webp" loading="lazy" width="503" height="51" alt=""><span class="transcript">Yi = α + βxi + εi i = 1, . . . , n.</span></div>

<p>Předpokládáme, že:</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span><em>x</em><sub><em>i</em></sub> jsou dané hodnoty – ne všechny stejné,</li>
<li><span class="item-marker" aria-hidden="true">•</span><em>ε</em><sub><em>i</em></sub> jsou i.i.d. náhodné veličiny s nulovou střední hodnotou (experimentální chyby), často N(0<em>, σ</em><sup>2</sup>),</li>
<li><span class="item-marker" aria-hidden="true">•</span><em>α</em> a <em>β</em> jsou neznámé parametry.</li>
</ul>

<p>Z toho plyne:</p>

<div class="facsimile" style="width:19.097em" data-crop="151,592,1036,1217,1093" data-label-masks=""><img src="assets/sazba/p151-592-1036.webp" loading="lazy" width="625" height="57" alt=""><span class="transcript">E Yi = α + βxi, var Yi = var εi = σ2.</span></div>

<p><em>Chceme najít odhady a</em> a <em>b parametrů α</em> a <em>β</em> takové, že hodnoty</p>

<div class="facsimile" style="width:6.447em" data-crop="151,798,1170,1009,1229" data-label-masks=""><img src="assets/sazba/p151-798-1170.webp" loading="lazy" width="211" height="59" alt=""><span class="transcript">ˆYi = a + b · xi</span></div>

<p>budou nejlepšími aproximacemi <em>Y</em><sub><em>i</em></sub>.</p>

</div>

### 10.2.1 Metoda nejmenších čtverců pro odhady parametrů regresní přímky {#subsubsection-10-2-1}

<p>Parametry <em>α</em> a <em>β</em> odhadujeme <em>metodou nejmenších čtverců</em>.</p>

<p>Odhady s dobrými vlastnostmi lze vzít jako takové <em>a</em> a <em>b</em>, které minimalizují <em>reziduální součet čtverců S</em><sub><em>e</em></sub></p>

<div class="facsimile" style="width:22.214em" data-crop="151,541,1546,1268,1871" data-label-masks=""><img src="assets/sazba/p151-541-1546.webp" loading="lazy" width="727" height="325" alt=""><span class="transcript">n X n X n X (Yi −ˆYi)2 = e2 (Yi −(a + bxi))2. Se = i = i=1 i=1 i=1 e5 e6 Rezidua ei e4 e3 e1 e2</span></div>

<p>Odhadnutá regresní přímka<em> a</em>+<em>b</em>·<em>x</em> má tedy<em> nejmenší</em> součet čtverců<em> vertikálních</em> vzdáleností od naměřených hodnot.</p>

<h4 class="topic-heading"><strong>Odhad parametrů regresní přímky</strong></h4>

<div class="admonition theorem"><p class="admonition-title">Věta 10.6.</p>

<p><em>Bodové odhady regresních parametrů získané metodou nejmenších čtverců jsou</em></p>

<div class="facsimile" style="width:23.436em" data-crop="151,521,2162,1288,2267" data-label-masks=""><img src="assets/sazba/p151-521-2162.webp" loading="lazy" width="767" height="105" alt=""><span class="transcript">i=1(xi −¯xn)(Yi −¯Yn) Pn Pn i=1(xi −¯xn)2 a a = ¯Yn −b ¯xn, b =</span></div>

<a class="source-page" id="strana-152" href="assets/BI-PST-Textbook.pdf#page=152">Strana 152</a>

<div class="facsimile" style="width:30.128em" data-crop="152,235,329,1221,555" data-label-masks=""><img src="assets/sazba/p152-235-329.webp" loading="lazy" width="986" height="226" alt=""><span class="transcript">i=1 xi a ¯Yn = 1 Pn Pn kde ¯xn = 1 i=1 Yi. Nestranným odhadem rozptylu var Yi = σ2 je reziduální rozptyl n n n X s2 = 1 n −2 (Yi −a −b · xi)2 = 1 n −2 Se. i=1</span></div>

</div>

<details class="proof"><summary>Důkaz.</summary>

<div class="facsimile" style="width:38.897em" data-crop="152,235,579,1508,934" data-label-masks="7,3,105,35"><img src="assets/sazba/p152-235-579.webp" loading="lazy" width="1273" height="355" alt=""><span class="transcript">Uvažujme naměřená data y1, ..., yn: Derivací Se podle a a b najdeme minimum: ∂Se ∂a = 0 ∂Se ∂b = 0 n X −2 (yi −a −b · xi) = 0 → a = ¯yn −b ¯xn i=1 n X −2 (yi −a −b · xi) xi = 0 i=1</span></div>

<div class="facsimile" style="width:39.325em" data-crop="152,286,1025,1573,1331" data-label-masks=""><img src="assets/sazba/p152-286-1025.webp" loading="lazy" width="1287" height="306" alt=""><span class="transcript">n X n X n X n X x2 xiyi −¯yn xi −b i + b ¯xn xi 0 = i=1 i=1 i=1 i=1 Pn Pn i=1 xiyi −n¯yn¯xn Pn i=1(yi −¯yn)(xi −¯xn) Pn b = = i=1 x2 i=1(xi −¯xn)2 i −n¯x2n ✓Pomocí matice druhých derivací lze ukázat, že se jedná skutečně o minimum. Důkaz nestrannosti reziduálního rozptylu jako odhadu σ2 viz literatura.</span></div>

</details>

<div class="facsimile" style="width:40.914em" data-crop="152,235,1356,1574,1450" data-label-masks=""><img src="assets/sazba/p152-235-1356.webp" loading="lazy" width="1339" height="94" alt=""><span class="transcript">✓Dá se ukázat, že výše zmíněné odhady jsou nejlepší nestranné odhady regresních para- metrů.</span></div>

<p>Kdybychom považovali vysvětlující proměnné za náhodné veličiny <em>X</em><sub>1</sub><em>, ..., X</em><sub><em>n</em></sub>, odhad re&shy;gresního parametru <em>β</em> lze zapsat pomocí odhadů rozptylů a kovariance:</p>

<div class="facsimile" style="width:21.969em" data-crop="152,545,1552,1264,1659" data-label-masks=""><img src="assets/sazba/p152-545-1552.webp" loading="lazy" width="719" height="107" alt=""><span class="transcript">i=1(Xi −¯Xn)(Yi −¯Yn) Pn Pn i=1(Xi −¯Xn)2 = sX,Y sY sX b = = rX,Y , s2 X</span></div>

<p>kde <em>s</em><sub><em>X,Y</em></sub> je výběrová kovariance a <em>r</em><sub><em>X,Y</em></sub> výběrový korelační koeficient</p>

<div class="facsimile" style="width:25.575em" data-crop="152,485,1744,1322,1856" data-label-masks=""><img src="assets/sazba/p152-485-1744.webp" loading="lazy" width="837" height="112" alt=""><span class="transcript">n X (Xi −¯Xn)(Yi −¯Yn), rX,Y = sX,Y sX,Y = 1 n −1 sXsY i=1</span></div>

<p>a <em>s</em><sub><em>X</em></sub> a <em>s</em><sub><em>Y</em></sub> jsou odmocniny z výběrových rozptylů</p>

<div class="facsimile" style="width:26.614em" data-crop="152,480,1940,1351,2052" data-label-masks=""><img src="assets/sazba/p152-480-1940.webp" loading="lazy" width="871" height="112" alt=""><span class="transcript">n X n X Y = 1 n −1 X = 1 n −1 (Xi −¯Xn)2, s2 (Yi −¯Yn)2. s2 i=1 i=1</span></div>

<div class="admonition example"><p class="admonition-title">Příklad 10.7 <span class="statement-name">(– závislost výšky synů na výšce jejich otců)<strong>.</strong></span></p>

<p>Modelujme lineární regresní závislost výšky synů na výšce jejich otců na základě dat z předchozího příkladu. Naměřili jsme:</p>

<div class="facsimile" style="width:22.336em" data-crop="152,539,2175,1270,2263" data-label-masks=""><img src="assets/sazba/p152-539-2175.webp" loading="lazy" width="731" height="88" alt=""><span class="transcript">výška otce [cm] xi 172 176 180 184 186 výška syna [cm] Yi 178 183 180 188 190</span></div>

<a class="source-page" id="strana-153" href="assets/BI-PST-Textbook.pdf#page=153">Strana 153</a>

<p>Výběrový rozptyl a výběrovou kovarianci jsme spočítali následovně:</p>

<div class="facsimile" style="width:31.869em" data-crop="153,383,394,1426,497" data-label-masks=""><img src="assets/sazba/p153-383-394.webp" loading="lazy" width="1043" height="103" alt=""><span class="transcript">n X n X X = 1 n −1 (Xi −¯ Xn)2 = 32.8, sX,Y = 1 n −1 (Xi −¯ Xn)(Yi −¯Yn) = 25.9. s2 i=1 i=1</span></div>

<p>Parametry regresní přímky tak můžeme odhadnout jako</p>

<div class="facsimile" style="width:18.914em" data-crop="153,595,601,1214,765" data-label-masks=""><img src="assets/sazba/p153-595-601.webp" loading="lazy" width="619" height="164" alt=""><span class="transcript">b = sX,Y = 25.9 32.8 .= 0.79 s2 X a = ¯Yn −b · ¯Xn .= 183.8 −25.9 32.8 · 179.6 .= 41.98</span></div>

<p>Za každý centimetr rozdílu ve výšce otců očekáváme průměrný rozdíl 0.79 centimetru ve výšce jejich synů. Odhady parametrů můžeme v R získat pomocí lm(height_son∼height_father).</p>

<div class="facsimile" style="width:30.861em" data-crop="153,362,923,1372,1622" data-label-masks=""><img src="assets/sazba/p153-362-923.webp" loading="lazy" width="1010" height="699" alt=""><span class="transcript">178 180 182 184 186 188 190 + + height_son + + + 172 174 176 178 180 182 184 186 height_father</span></div>

</div>

### 10.2.2 Přesnost regresního modelu {#subsubsection-10-2-2}

<p>K popisu přesnosti lineárního modelu se používá <em>koeficient determinace R</em><sup>2</sup>:</p>

<div class="facsimile" style="width:40.944em" data-crop="153,235,1799,1575,2253" data-label-masks=""><img src="assets/sazba/p153-235-1799.webp" loading="lazy" width="1340" height="454" alt=""><span class="transcript">R2 = 1 −Se , ST kde Se je reziduální součet čtverců a ST = (n −1)s2 Y : n X (Yi −¯Yn)2. ST = i=1 Čím je koeficient determinace R2 blíže jedné, tím přesněji lineární model odpovídá datům. R2 můžeme interpretovat jako podíl variability v datech, která je vysvětlená lineárním modelem.</span></div>

<a class="source-page" id="strana-154" href="assets/BI-PST-Textbook.pdf#page=154">Strana 154</a>

### 10.2.3 Testování lineární závislosti {#subsubsection-10-2-3}

<p>Následující vzorce pro testování lineární závislosti a intervaly predikce není třeba znát k úspěš&shy;nému složení zkoušky. Pro řešení problémů z praxe je dobré vědět, že se lineární závislost a spolehlivost predikce dají testovat.</p>

<p>Často chceme testovat hypotézu</p>

<div class="facsimile" style="width:16.164em" data-crop="154,640,594,1169,645" data-label-masks=""><img src="assets/sazba/p154-640-594.webp" loading="lazy" width="529" height="51" alt=""><span class="transcript">H0 : β = 0 proti HA : β̸ = 0.</span></div>

<p>To ekvivalentně znamená testovat</p>

<div class="facsimile" style="width:40.944em" data-crop="154,235,741,1575,1056" data-label-masks=""><img src="assets/sazba/p154-235-741.webp" loading="lazy" width="1340" height="315" alt=""><span class="transcript">H0 : Yi = α + εi proti HA : Yi = α + βxi + εi. Testování založíme na intervalech spolehlivosti. Dá se ukázat, že pokud mají regresní odchylky εi normální rozdělení, oboustranný konfidenční interval pro β o spolehlivosti (1−α)% lze najít jako:  √ √  s2 qP x2 s2 qP x2 b −tα/2,n−2 , b + tα/2,n−2 , i −n¯x2n i −n¯x2n</span></div>

<p>kde<em> s</em><sup>2</sup> je<em> reziduální rozptyl</em> a<em> t</em><sub><em>α/</em></sub><sub>2</sub><sub><em>,n</em></sub><sub>−</sub><sub>2</sub> je kritická hodnota Studentova<em> t</em>-rozdělení s<em> n</em>−2 stupni volnosti.</p>

<p>Sestavíme interval a zjistíme, zda v něm leží 0. Ekvivalentně můžeme rozhodnout podle p-hodnoty testu.</p>

<div class="admonition example"><p class="admonition-title">Příklad 10.8 <span class="statement-name">(– závislost výšky synů na výšce otců, pokračování)<strong>.</strong></span></p>

<p>Testujeme, zda výška synů závisí významně na výšce jejich otců. V R můžeme zobrazit vlastnosti odhadnutého lineárního modelu pomocí funkce summary(lm()):</p>

<p>&gt; summary(lm(height_son~height_father))</p>

<p>Call: lm(formula = height_son ~ height_father)</p>

<p>Residuals:</p>

<div class="facsimile" style="width:15.217em" data-crop="154,248,1546,746,1612" data-label-masks=""><img src="assets/sazba/p154-248-1546.webp" loading="lazy" width="498" height="66" alt=""><span class="transcript">1 2 3 4 5 0.2012 2.0427 -4.1159 0.7256 1.1463</span></div>

<p>Coefficients:</p>

<div class="facsimile" style="width:24.536em" data-crop="154,235,1660,1038,1924" data-label-masks=""><img src="assets/sazba/p154-235-1660.webp" loading="lazy" width="803" height="264" alt=""><span class="transcript">Estimate Std. Error t value Pr(&gt;|t|) (Intercept) 41.9817 43.4272 0.967 0.4050 height_father 0.7896 0.2417 3.267 0.0469 * --- Signif. codes: 0 ‘***’ 0.001 ‘**’ 0.01 ‘*’ 0.05 ‘.’ 0.1 ‘ ’ 1 Residual standard error: 2.769 on 3 degrees of freedom Multiple R-squared: 0.7806, Adjusted R-squared: 0.7075 F-statistic: 10.67 on 1 and 3 DF, p-value: 0.04688</span></div>

<p>p-hodnota příslušná testu hypotézy <em>H</em><sub>0</sub> : <em>β</em> = 0 je 0.0469, tedy je menší než <em>α</em> = 5%. Na hladině významnosti 5% tak můžeme zamítnout hypotézu, že výšky synů na výšce jejich otců nezávisí.</p>

</div>

<a class="source-page" id="strana-155" href="assets/BI-PST-Textbook.pdf#page=155">Strana 155</a>

### 10.2.4 Intervaly predikce {#subsubsection-10-2-4}

<p>Pro danou hodnotu <em>x</em> můžeme pomocí regresního modelu najít nejpravděpodobnější přísluš&shy;nou hodnotu <em>Y</em> , které říkáme <em>predikce</em>:</p>

<div class="facsimile" style="width:6.386em" data-crop="155,800,498,1009,552" data-label-masks=""><img src="assets/sazba/p155-800-498.webp" loading="lazy" width="209" height="54" alt=""><span class="transcript">ˆY = a + b · x.</span></div>

<p>Můžeme také najít (1 − <em>α</em>)100% <em>interval spolehlivosti</em> predikce, tedy interval, kde se bude predikovaná hodnota nacházet se zadanou vysokou pravděpodobností:</p>

<div class="facsimile" style="width:20.167em" data-crop="155,575,674,1235,780" data-label-masks=""><img src="assets/sazba/p155-575-674.webp" loading="lazy" width="660" height="106" alt=""><span class="transcript">s √ 1 n + (x −¯xn)2 Pn s2 a + b · x ± tα/2,n−2 i=1(xi −¯xn)2</span></div>

<p>Zobrazíme-li regresní přímku a meze intervalu spolehlivosti predikce jako funkci<em> x</em>, získáme <em>intervaly spolehlivosti kolem regresní přímky</em>.</p>

<div class="facsimile" style="width:40.914em" data-crop="155,235,872,1574,1010" data-label-masks=""><img src="assets/sazba/p155-235-872.webp" loading="lazy" width="1339" height="138" alt=""><span class="transcript">Region, ve kterém leží celá regresní přímka s pravděpodobností 1 −α, nazýváme pás spolehlivosti pro regresní přímku. Lze zkonstruovat pomocí Fisherova-Snedecorova F-rozdělení nahrazením tα/2,n−2 v předchozím vztahu kritickou hodnotou q 2Fα/2,2,n−2.</span></div>

<h4 class="topic-heading"><strong>Regresní predikce – příklad</strong></h4>

<div class="admonition example"><p class="admonition-title">Příklad 10.9 <span class="statement-name">(– závislost výšky synů na výšce otců, pokračování)<strong>.</strong></span></p>

<p><em>Chceme odhadnout střední výšku syna, jehož otec je 175 centimetrů vysoký.</em> Pro dané <em>x</em> = 175 cm chceme predikovat <sup>ˆ</sup><em>Y</em> :</p>

<div class="facsimile" style="width:10.114em" data-crop="155,739,1208,1070,1361" data-label-masks=""><img src="assets/sazba/p155-739-1208.webp" loading="lazy" width="331" height="153" alt=""><span class="transcript">ˆY = a + b · x .= 41.98 + 0.79 · 175 .= 180.2 cm.</span></div>

<p>95% oboustranný interval spolehlivosti pro tuto predikci pak je</p>

<div class="facsimile" style="width:6.569em" data-crop="155,797,1449,1012,1495" data-label-masks=""><img src="assets/sazba/p155-797-1449.webp" loading="lazy" width="215" height="46" alt=""><span class="transcript">(174.9, 185.5).</span></div>

</div>

<div class="admonition example"><p class="admonition-title">Příklad 10.10 <span class="statement-name">(– koncentrace kyseliny mléčné)<strong>.</strong></span></p>

<p>Zjišťovalo se, kolik kyseliny mléčné je ve 100 ml krve u matek (hodnoty <em>x</em><sub><em>i</em></sub>) a u jejich novorozenců (hodnoty <em>Y</em><sub><em>i</em></sub>) těsně po porodu.</p>

<div class="facsimile" style="width:15.431em" data-crop="155,652,1613,1157,1712" data-label-masks=""><img src="assets/sazba/p155-652-1613.webp" loading="lazy" width="505" height="99" alt=""><span class="transcript">xi 40 64 34 15 57 45 Yi 33 46 23 12 56 40</span></div>

<p>Předpokládáme lineární závislost mezi koncentrací u matek a koncentrací u jejich novorozenců. Odhady regresních parametrů získáme jako:</p>

<div class="facsimile" style="width:17.203em" data-crop="155,623,1816,1186,1972" data-label-masks=""><img src="assets/sazba/p155-623-1816.webp" loading="lazy" width="563" height="156" alt=""><span class="transcript">i=1(xi −¯xn)(Yi −¯Yn) P6 b = i=1(xi −¯xn)2 = 0.8543, P6 a = ¯Yn −b ¯xn = −1.3082.</span></div>

<p>Testujme hypotézu, že koncentrace u matek nijak neovlivňuje koncentraci u jejich novoro&shy;zenců, <em>H</em><sub>0</sub> :<em> β</em> = 0 proti <em>H</em><sub><em>A</em></sub> :<em> β</em≯ = 0.</p>

<p>95% interval spolehlivosti pro <em>β</em> je</p>

<div class="facsimile" style="width:7.975em" data-crop="155,774,2150,1035,2196" data-label-masks=""><img src="assets/sazba/p155-774-2150.webp" loading="lazy" width="261" height="46" alt=""><span class="transcript">0 /∈(0.404, 1.305)</span></div>

<p>a nulovou hypotézu zamítáme. Závislost je tedy statisticky významná.</p>

</div>

<a class="source-page" id="strana-156" href="assets/BI-PST-Textbook.pdf#page=156">Strana 156</a>

<div class="admonition example"><p class="admonition-title">Příklad 10.10</p>

<div class="facsimile" style="width:40.914em" data-crop="156,235,341,1574,900" data-label-masks="8,2,129,35 129,2,147,35 147,2,233,35"><img src="assets/sazba/p156-235-341.webp" loading="lazy" width="1339" height="559" alt=""><span class="transcript">(– koncentrace kyseliny mléčné, pokračování). Zobrazme naměřená data, regresní přímku a pásy spolehlivosti. 60 p´as spolehlivosti pro regresn´ı pˇr´ımku 40 20 y=a+b·x intervaly spolehlivosti kolem regresn´ı pˇr´ımky 0 10 20 30 40 50 60 70 0</span></div>

</div>
