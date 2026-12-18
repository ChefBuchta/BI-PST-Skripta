<a class="source-page" id="strana-115" href="assets/BI-PST-Textbook.pdf#page=115">Strana 115</a>

# 7 Bodové odhady {#section-7}

## 7.1 Úvod {#subsection-7-1}

<p>Z naměřených dat můžeme sestrojit aproximaci hodnot parametru <em>θ</em>, kterou nazýváme <em>bodo&shy;vým odhadem</em>.</p>

<div class="admonition definition"><p class="admonition-title">Definice 7.1.</p>

<p><em>Bodový odhad</em> parametru<em> θ</em> je funkce <sup>ˆ</sup><em>θ</em><sub><em>n</em></sub>(<em>X</em><sub>1</sub><em>, . . . , X</em><sub><em>n</em></sub>) náhodného výběru, která nezávisí na hodnotách <em>θ</em>.</p>

</div>

<div class="admonition note"><p class="admonition-title">Poznámky:</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> Bodový odhad je příkladem tzv. <em>statistiky</em>, což je libovolná funkce náhodného výběru, která nezávisí na parametru <em>θ</em>.</li>
<li><span class="item-marker" aria-hidden="true">•</span> Obecně můžeme sestrojit také bodový odhad nějaké funkce parametru <em>g</em>(<em>θ</em>).</li>
</ul>

<div class="facsimile" style="width:36.147em" data-crop="115,275,911,1458,1001" data-label-masks=""><img src="assets/sazba/p115-275-911.webp" loading="lazy" width="1183" height="90" alt=""><span class="transcript">• Typickým příkladem je g(λ) = 1 λ = E X pro X mající exponenciální rozdělení.</span></div>

</div>

### 7.1.1 Nejužívanější bodové odhady {#subsubsection-7-1-1}

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> <em>Výběrový průměr</em> – bodový odhad střední hodnoty E<em> X</em>:</li>
</ul>

<div class="facsimile" style="width:7.058em" data-crop="115,830,1147,1061,1258" data-label-masks=""><img src="assets/sazba/p115-830-1147.webp" loading="lazy" width="231" height="111" alt=""><span class="transcript">n X ¯Xn = 1 Xi. n i=1</span></div>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> <em>Výběrový rozptyl</em> – bodový odhad rozptylu var<em> X</em>:</li>
</ul>

<div class="facsimile" style="width:35.872em" data-crop="115,275,1343,1449,1620" data-label-masks=""><img src="assets/sazba/p115-275-1343.webp" loading="lazy" width="1174" height="277" alt=""><span class="transcript">n X X = 1 n −1 (Xi −¯Xn)2. s2 n = s2 i=1 • Výběrová směrodatná odchylka – bodový odhad směrodatné odchylky √ var X: q s2n. sn =</span></div>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> <em>k-tý výběrový moment</em> – bodový odhad <em>k</em>-tého momentu <em>µ</em><sub><em>k</em></sub> = E<em> X</em><sup><em>k</em></sup>:</li>
</ul>

<div class="facsimile" style="width:7.303em" data-crop="115,826,1716,1065,1828" data-label-masks=""><img src="assets/sazba/p115-826-1716.webp" loading="lazy" width="239" height="112" alt=""><span class="transcript">n X mk = 1 Xk i . n i=1</span></div>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> <em>Výběrová kovariance</em> – bodový odhad kovariance:</li>
</ul>

<div class="facsimile" style="width:16.592em" data-crop="115,674,1913,1217,2024" data-label-masks=""><img src="assets/sazba/p115-674-1913.webp" loading="lazy" width="543" height="111" alt=""><span class="transcript">n X sX,Y = 1 n −1 (Xi −¯Xn)(Yi −¯Yn). i=1</span></div>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> <em>Výběrový korelační koeficient</em> – bodový odhad korelačního koeficientu:</li>
</ul>

<div class="facsimile" style="width:8.647em" data-crop="115,804,2103,1087,2196" data-label-masks=""><img src="assets/sazba/p115-804-2103.webp" loading="lazy" width="283" height="93" alt=""><span class="transcript">rX,Y = r = sX,Y , sXsY</span></div>

<p>kde <em>s</em><sub><em>X</em></sub> a <em>s</em><sub><em>Y</em></sub> jsou odmocniny z výběrových rozptylů <em>X</em> a <em>Y</em> .</p>

<a class="source-page" id="strana-116" href="assets/BI-PST-Textbook.pdf#page=116">Strana 116</a>

## 7.2 Vlastnosti bodových odhadů {#subsection-7-2}

<div class="facsimile" style="width:40.944em" data-crop="116,235,402,1575,576" data-label-masks=""><img src="assets/sazba/p116-235-402.webp" loading="lazy" width="1340" height="174" alt=""><span class="transcript">Bodový odhad, jakožto funkce náhodného výběru, je také náhodnou veličinou s nějakým rozdělením, které zřejmě závisí na parametru θ. “Kvalitní” odhad ˆθn by měl být pro každou hodnotu θ a pro každou realizaci náhodného výběru z Fθ blízký skutečné hodnotě θ. Problematika hledání vhodných odhadů je široká.</span></div>

<p>Obvykle požadujeme, aby odhad byl <em>nestranný</em>:</p>

<div class="admonition definition"><p class="admonition-title">Definice 7.2.</p>

<p>Odhad <sup>ˆ</sup><em>θ</em><sub><em>n</em></sub> parametru <em>θ</em> se nazývá <em>nestranný</em> (nevychýlený), jestliže</p>

<div class="facsimile" style="width:14.881em" data-crop="116,661,710,1148,769" data-label-masks=""><img src="assets/sazba/p116-661-710.webp" loading="lazy" width="487" height="59" alt=""><span class="transcript">E ˆθn = θ, pro všechna θ ∈Θ.</span></div>

<p>Nestrannost znamená, že odhad není zatížen systematickou chybou, tedy že odhadovanou hodnotu systematicky nepřestřeluje ani nepodhodnocuje.</p>

<p>Další důležitá vlastnost odhadu je <em>konzistence</em>:</p>

</div>

<div class="admonition definition"><p class="admonition-title">Definice 7.3.</p>

<p>Odhad <sup>ˆ</sup><em>θ</em><sub><em>n</em></sub> parametru <em>θ</em> se nazývá <em>konzistentní</em>, jestliže pro každé <em>θ</em> ∈ Θ:</p>

<div class="facsimile" style="width:12.008em" data-crop="116,708,1027,1101,1086" data-label-masks=""><img src="assets/sazba/p116-708-1027.webp" loading="lazy" width="393" height="59" alt=""><span class="transcript">P −→θ pro n → ∞. ˆθn</span></div>

<p>Tedy, že pro ∀<em>ε &gt;</em> 0: P(|<sup>ˆ</sup><em>θ</em><sub><em>n</em></sub>(<em>X</em><sub>1</sub><em>, . . . , X</em><sub><em>n</em></sub>) − <em>θ</em>| ≥ <em>ε</em>) → 0<em>.</em> Konzistence znamená, že volbou velkého <em>n</em> lze učinit chybu dostatečně malou.</p>

</div>

<div class="admonition theorem"><p class="admonition-title">Věta 7.4.</p>

<div class="facsimile" style="width:30.372em" data-crop="116,235,1226,1229,1359" data-label-masks="7,11,85,44 85,11,98,44 98,11,157,44"><img src="assets/sazba/p116-235-1226.webp" loading="lazy" width="994" height="133" alt=""><span class="transcript">Nechť E ˆθ2 n &lt; +∞pro každé n. Pokud pro n →+∞platí E ˆθn →θ a var ˆθn →0,</span></div>

<p><em>pak je</em> <sup>ˆ</sup><em>θ</em><sub><em>n</em></sub> konzistentní<em>.</em></p>

</div>

<details class="proof"><summary>Důkaz.</summary>

<div class="facsimile" style="width:40.883em" data-crop="116,235,1464,1573,1501" data-label-masks="7,2,105,35"><img src="assets/sazba/p116-235-1464.webp" loading="lazy" width="1338" height="37" alt=""><span class="transcript">Viz literatura.</span></div>

</details>

### 7.2.1 Výběrový průměr {#subsubsection-7-2-1}

<p>Uvažujme náhodný výběr<em> X</em><sub>1</sub><em>, . . . , X</em><sub><em>n</em></sub> z rozdělení<em> F</em><sub>(</sub><sub><em>µ,σ</em></sub>2<sub>)</sub>, kde E<em> X</em><sub><em>i</em></sub> =<em> µ</em> a var<em> X</em><sub><em>i</em></sub> =<em> σ</em><sup>2</sup>. Střední hodnotu <em>µ</em> odhadneme pomocí výběrového průměru <sup>¯</sup><em>X</em><sub><em>n</em></sub>.</p>

<div class="facsimile" style="width:31.625em" data-crop="116,275,1748,1310,1887" data-label-masks=""><img src="assets/sazba/p116-275-1748.webp" loading="lazy" width="1035" height="139" alt=""><span class="transcript">• Nestrannost: n X n X n X E ¯Xn = E 1 Xi = 1 Xi = 1 E Xi = µ. n E n n i=1 i=1 i=1</span></div>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> <em>Konzistence</em>: ze slabého zákona velkých čísel</li>
</ul>

<div class="facsimile" style="width:28.600em" data-crop="116,275,1986,1211,2177" data-label-masks=""><img src="assets/sazba/p116-275-1986.webp" loading="lazy" width="936" height="191" alt=""><span class="transcript">P −→µ pro n → ∞. ¯Xn • To samé plyne z předchozí věty a faktu, že var ¯Xn = σ2 n →0.</span></div>

<p><em>Výběrový průměr</em> <sup>¯</sup><em>X</em><sub><em>n</em></sub> je tedy <em>nestranným</em> a <em>konzistentním</em> odhadem parametru <em>µ</em>.</p>

<a class="source-page" id="strana-117" href="assets/BI-PST-Textbook.pdf#page=117">Strana 117</a>

<h4 class="topic-heading"><strong>Rozdělení výběrového průměru</strong></h4>

<p>Histogram podílu hlav v 10 hodech mincí (1000 simulací).</p>

<div class="facsimile" style="width:34.589em" data-crop="117,301,472,1433,1011" data-label-masks=""><img src="assets/sazba/p117-301-472.webp" loading="lazy" width="1132" height="539" alt=""><span class="transcript">0.0 0.5 1.0 1.5 2.0 2.5 Density 0.0 0.2 0.4 0.6 0.8 1.0 Xbar</span></div>

<p>Histogram podílu hlav ve 20 hodech mincí (1000 simulací).</p>

<div class="facsimile" style="width:34.589em" data-crop="117,301,1113,1433,1645" data-label-masks=""><img src="assets/sazba/p117-301-1113.webp" loading="lazy" width="1132" height="532" alt=""><span class="transcript">0 1 2 3 Density 0.0 0.2 0.4 0.6 0.8 1.0 Xbar</span></div>

<p>Histogram podílu hlav ve 100 hodech mincí (1000 simulací).</p>

<div class="facsimile" style="width:34.589em" data-crop="117,301,1744,1433,2278" data-label-masks=""><img src="assets/sazba/p117-301-1744.webp" loading="lazy" width="1132" height="534" alt=""><span class="transcript">0 1 2 3 4 5 6 7 Density 0.0 0.2 0.4 0.6 0.8 1.0 Xbar</span></div>

<a class="source-page" id="strana-118" href="assets/BI-PST-Textbook.pdf#page=118">Strana 118</a>

### 7.2.2 Výběrový rozptyl {#subsubsection-7-2-2}

<div class="facsimile" style="width:40.914em" data-crop="118,235,392,1574,1214" data-label-masks=""><img src="assets/sazba/p118-235-392.webp" loading="lazy" width="1339" height="822" alt=""><span class="transcript">Uvažujme náhodný výběr X1, . . . , Xn z rozdělení F(µ,σ2), kde E Xi = µ a var Xi = σ2. Rozptyl σ2 chceme odhadnout pomocí výběrového rozptylu s2 n. Nejprve s2 n přepíšeme jako n X n = 1 n −1 (Xi −¯Xn)2 s2 i=1 n X = 1 n −1   i −2Xi ¯Xn + ¯X2 X2 n i=1 n X  n X ! = 1 n −1 Xi ¯Xn + n ¯X2 X2 i −2 n i=1 i=1  n X ! = 1 n −1 i −n ¯X2 X2 . n i=1 • Nestrannost: Protože E X2 i = σ2 + µ2 a E ¯X2 n = σ2/n + µ2, dostaneme !  X n = 1 n −1 E = 1 n −1   i −n ¯X2 i −n E ¯X2 E s2 X2 n E X2 n n i = 1 n −1 = 1 n −1(n −1)σ2 = σ2. nσ2 + nµ2 −nσ2/n −nµ2 </span></div>

<p>To je důvod, proč dělíme číslem<em> n</em>−1 a ne<em> n</em>, které by bylo na první pohled přirozenější. Ale takový odhad by nebyl nestranný, ale pouze asymptoticky nestranný.</p>

<div class="facsimile" style="width:40.944em" data-crop="118,235,1325,1575,1771" data-label-masks=""><img src="assets/sazba/p118-235-1325.webp" loading="lazy" width="1340" height="446" alt=""><span class="transcript">• Konzistence: Ze zákona velkých čísel platí ¯Xn n→∞ −→µ = E Xi a zároveň 1 n→∞ −→ E X2 i X2 P i n i . Získáme tak !  X   ! = n n −1 n = 1 n −1 1 n i −n ¯X2 i −¯X2 s2 X2 X2 X n n i i i −(E Xi)2 = var Xi = σ2. n→∞ −→1 · (E X2 i −µ2) = E X2 Výběrový rozptyl s2 n je tedy nestranným a konzistentním odhadem parametru σ2. Často existuje více nestranných odhadů daného parametru. V takovém případě se snažíme najít takový nestranný odhad, který má nejmenší rozptyl.</span></div>

<div class="admonition definition"><p class="admonition-title">Definice 7.5.</p>

<div class="facsimile" style="width:40.914em" data-crop="118,235,1789,1574,1962" data-label-masks="7,9,140,42 140,9,157,42 157,9,215,42"><img src="assets/sazba/p118-235-1789.webp" loading="lazy" width="1339" height="173" alt=""><span class="transcript">Odhad bθbest n (X1, . . . , Xn) se nazývá nejlepší nestranný odhad parametru θ, pokud je nestranný a pro každý jiný nestranný odhad bθn platí var(bθn) ≥var(bθbest n ) pro všechna θ ∈Θ .</span></div>

<p>Pro každý případ existuje dolní mez pod kterou rozptyl žádného nestranného odhadu nemůže klesnout (Rao - Cramerova mez). Pokud najdeme odhad s rozptylem rovným této dolní mezi, máme nejlepší nestranný odhad.</p>

</div>

<div class="admonition theorem"><p class="admonition-title">Věta 7.6.</p>

<p><em>Pro binomické, Poissonovo, exponenciální a normální rozdělení je výběrový průměr nejlepším nestranným odhadem střední hodnoty. Pro normální rozdělení je výběrový rozptyl nejlepším nestranným odhadem rozptylu.</em></p>

</div>

<a class="source-page" id="strana-119" href="assets/BI-PST-Textbook.pdf#page=119">Strana 119</a>

## 7.3 Metoda momentů {#subsection-7-3}

<p>Pro rychlý a jednoduchý (ale často ne optimální) odhad parametrů můžeme použít <em>metodu momentů</em>. Uvažujme náhodný výběr <em>X</em><sub>1</sub><em>, . . . , X</em><sub><em>n</em></sub> z rozdělení určeného <em>d</em>-rozměrným parame&shy;trem <em>θ</em> = (<em>θ</em><sub>1</sub><em>, . . . , θ</em><sub><em>d</em></sub>).</p>

<p><em>Postup metody momentů</em></p>

<div class="facsimile" style="width:23.986em" data-crop="119,275,596,1060,656" data-label-masks=""><img src="assets/sazba/p119-275-596.webp" loading="lazy" width="785" height="60" alt=""><span class="transcript">• Napočítáme teoretické momenty E Xk i , k = 1, ..., d.</span></div>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> Vyjádříme parametry jako funkce momentů.</li>
<li><span class="item-marker" aria-hidden="true">•</span> Odhadneme teoretické momenty pomocí výběrových momentů:</li>
</ul>

<div class="facsimile" style="width:10.847em" data-crop="119,768,822,1123,934" data-label-masks=""><img src="assets/sazba/p119-768-822.webp" loading="lazy" width="355" height="112" alt=""><span class="transcript">n X i = mk = 1 [ E Xk Xk i . n i=1</span></div>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> Dosadíme odhadnuté momenty do vztahů mezi parametry a teoretickými momenty. Odhady parametrů sestavíme řešením příslušné soustavy rovnic.</li>
</ul>

<div class="facsimile" style="width:40.944em" data-crop="119,235,1091,1575,1218" data-label-masks=""><img src="assets/sazba/p119-235-1091.webp" loading="lazy" width="1340" height="127" alt=""><span class="transcript">Metoda dává rozumné odhady, protože ze zákona velkých čísel konvergují empirické mo- menty ke skutečným, mk →E Xk i pro n →+∞. Odhady jsou tak vždy konzistentní. Po- známka: Pro pokrytí všech parametrů je někdy potřeba vyjádřit i momenty vyšších řádů.</span></div>

### 7.3.1 Odhad rozptylu metodou momentů {#subsubsection-7-3-1}

<p>Uvažujme <em>X</em><sub>1</sub><em>, . . . , X</em><sub><em>n</em></sub> náhodný výběr z rozdělení <em>F</em><sub>(</sub><sub><em>µ,σ</em></sub>2<sub>)</sub>, kde E<em> X</em><sub><em>i</em></sub> =<em> µ</em> a var<em> X</em><sub><em>i</em></sub> =<em> σ</em><sup>2</sup>.</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> První dva momenty jsou:</li>
</ul>

<div class="facsimile" style="width:36.636em" data-crop="119,275,1489,1474,1729" data-label-masks=""><img src="assets/sazba/p119-275-1489.webp" loading="lazy" width="1199" height="240" alt=""><span class="transcript">i = var Xi + (E Xi)2 = σ2 + µ2. E Xi = µ, E X2 • Parametry lze vyjádřit jako funkce momentů: µ = E Xi, σ2 = E X2 i −(E Xi)2. • Odhadneme E Xi pomocí m1 a E X2 i pomocí m2.</span></div>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> <em>Získáme odhad rozptylu</em></li>
</ul>

<div class="facsimile" style="width:10.786em" data-crop="119,769,1824,1122,1986" data-label-masks=""><img src="assets/sazba/p119-769-1824.webp" loading="lazy" width="353" height="162" alt=""><span class="transcript">ˆσ2 n = m2 −m2 1 n X = 1 i −( ¯Xn)2. X2 n i=1</span></div>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> Po úpravě</li>
</ul>

<div class="facsimile" style="width:17.692em" data-crop="119,656,2065,1235,2176" data-label-masks=""><img src="assets/sazba/p119-656-2065.webp" loading="lazy" width="579" height="111" alt=""><span class="transcript">n X ! = n −1 n = 1 i −n( ¯Xn)2 ˆσ2 X2 n s2 n. n i=1</span></div>

<p>Tento odhad <em>není nestranný</em>, ale jeho vychýlení bude s rostoucím počtem pozorování klesat.</p>

<a class="source-page" id="strana-120" href="assets/BI-PST-Textbook.pdf#page=120">Strana 120</a>

## 7.4 Metoda maximální věrohodnosti {#subsection-7-4}

<div class="admonition example"><p class="admonition-title">Příklad 7.7.</p>

<p><em>Ze čtyř nezávislých hodů mincí nám padlo Hlava, Orel, Hlava, Hlava. Jak můžeme odhadnout pravděpodobnost, že na této minci padne Hlava?</em> Hody <em>X</em><sub>1</sub><em>, X</em><sub>2</sub><em>, X</em><sub>3</sub><em>, X</em><sub>4</sub></p>

<p>tvoří náhodný výběr z Bernoulliho rozdělení s parametrem <em>p</em> a realizacemi 1<em>,</em> 0<em>,</em> 1<em>,</em> 1. Pravdě&shy;podobnost právě takového výsledku je:</p>

<div class="facsimile" style="width:33.153em" data-crop="120,362,593,1447,651" data-label-masks=""><img src="assets/sazba/p120-362-593.webp" loading="lazy" width="1085" height="58" alt=""><span class="transcript">L(p) = P(H,O,H,H) = P(X1 = 1 ∩X2 = 0 ∩X3 = 1 ∩X4 = 1) = p3(1 −p).</span></div>

<p>Jako odhad parametru <em>p</em> vezmeme takovou hodnotu, pro kterou je získaná realizace nejprav&shy;děpodobnější. Tedy najdeme maximum funkce <em>L</em>(<em>p</em>).</p>

<div class="facsimile" style="width:40.914em" data-crop="120,235,763,1574,975" data-label-masks=""><img src="assets/sazba/p120-235-763.webp" loading="lazy" width="1339" height="212" alt=""><span class="transcript">dL dp (p) = d dp(p3 −p4) = 3p2 −4p3 = p2(3 −4p) = 0. 4, přičemž maxima funkce nabývá v bodě 3 4. Dostáváme tedy odhad bpn = 3 Stacionární body jsou 0 a 3 4, což lze předvídat přímo ze zadání.</span></div>

<p>Konzistentní odhady s dobrými vlastnostmi je možné získat <em>metodou maximální věrohod&shy;nosti</em>. Cílem je <em>maximalizovat věrohodnostní funkci</em> pro dané naměřené hodnoty.</p>

</div>

<div class="admonition definition"><p class="admonition-title">Definice 7.8.</p>

<p>Uvažujme náhodný výběr <em>X</em><sub>1</sub><em>, . . . , X</em><sub><em>n</em></sub> se sdruženou</p>

<div class="facsimile" style="width:31.533em" data-crop="120,389,1123,1421,1338" data-label-masks=""><img src="assets/sazba/p120-389-1123.webp" loading="lazy" width="1032" height="215" alt=""><span class="transcript">n Y hustotou fθ(x) = fθ(xi) pro spojité rozdělení, resp. i=1 n Y pravděpodobnostmi pθ(x) = Pθ(Xi = xi) pro diskrétní rozdělení. i=1</span></div>

<p>Při pevných hodnotách pozorovaných dat<strong> x</strong> = (<em>x</em><sub>1</sub><em>, . . . , x</em><sub><em>n</em></sub>) se<em> f</em><sub><em>θ</em></sub>(<strong>x</strong>) resp.<em> p</em><sub><em>θ</em></sub>(<strong>x</strong>) jakožto funkce <em>θ</em> nazývá <em>věrohodnostní funkcí</em> a značí se <em>L</em>(<em>θ</em>;<strong> x</strong>), případně jen <em>L</em>(<em>θ</em>).</p>

<p>Věrohodnostní funkce závisí pouze na parametru <em>θ</em>. Hodnoty <em>x</em><sub>1</sub><em>, . . . , x</em><sub><em>n</em></sub> jsou považovány za známé a pevné.</p>

</div>

<div class="admonition definition"><p class="admonition-title">Definice 7.9.</p>

<p>Hodnota <sup>ˆ</sup><em>θ</em><sub><em>n</em></sub> parametru<em> θ</em>, která maximalizuje věrohodnostní funkci<em> L</em>(<em>θ</em>;<strong> x</strong>) pro dané <strong>X</strong> =<strong> x</strong>, se nazývá <em>maximálně věrohodný odhad</em> (MLE) parametru <em>θ</em>. To znamená, že</p>

<div class="facsimile" style="width:17.631em" data-crop="120,616,1646,1193,1703" data-label-masks=""><img src="assets/sazba/p120-616-1646.webp" loading="lazy" width="577" height="57" alt=""><span class="transcript">L(ˆθn; x) ≥L(θ; x) pro všechna θ ∈Θ.</span></div>

</div>

<div class="admonition note"><p class="admonition-title">Poznámky:</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> Jako maximálně věrohodný odhad funkce parametru <em>g</em>(<em>θ</em>) lze vzít <em>g</em>(<sup>ˆ</sup><em>θ</em><sub><em>n</em></sub>).</li>
<li><span class="item-marker" aria-hidden="true">•</span> Často je výhodné maximalizovat logaritmickou věrohodnostní funkci ln<em> L</em>(<em>θ</em>;<strong> x</strong>), protože se součin změní na součet.</li>
<li><span class="item-marker" aria-hidden="true">•</span> V případě<em> k</em>-rozměrného parametru<em> θ</em> = (<em>θ</em><sub>1</sub><em>, . . . , θ</em><sub><em>k</em></sub>) tak obvykle řešíme soustavu rovnic</li>
</ul>

<div class="facsimile" style="width:18.944em" data-crop="120,637,2008,1257,2101" data-label-masks=""><img src="assets/sazba/p120-637-2008.webp" loading="lazy" width="620" height="93" alt=""><span class="transcript">∂ln L(θ1, . . . , θk; x) = 0 pro j = 1, . . . , k. ∂θj</span></div>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> Jsou-li splněny tzv. podmínky regularity (viz literatura), odhady získané metodou ma&shy;ximální věrohodnosti jsou konzistentní, asymptoticky nestranné a mají asymptoticky normální rozdělení.</li>
</ul>

</div>

<a class="source-page" id="strana-121" href="assets/BI-PST-Textbook.pdf#page=121">Strana 121</a>

### 7.4.1 Odhad parametrů normálního rozdělení {#subsubsection-7-4-1}

<div class="admonition example"><p class="admonition-title">Příklad 7.10</p>

<div class="facsimile" style="width:40.914em" data-crop="121,235,387,1574,632" data-label-masks="8,15,118,45 118,15,129,45 129,15,190,45"><img src="assets/sazba/p121-235-387.webp" loading="lazy" width="1339" height="245" alt=""><span class="transcript">(– parametry normálního rozdělení). Sestrojme MLE odhad parametrů µ a σ2 normál- ního rozdělení N(µ, σ2). Označme τ = σ2. Věrohodnostní funkce pro n naměřených hodnot x1, . . . , xn je: n Y 1 √ 2πτ e−(xi−µ)2 2τ . L(µ, τ; x) = i=1</span></div>

<p>V tomto případě je výhodné maximalizovat log-věrohodnost</p>

<div class="facsimile" style="width:28.814em" data-crop="121,433,693,1376,799" data-label-masks=""><img src="assets/sazba/p121-433-693.webp" loading="lazy" width="943" height="106" alt=""><span class="transcript">n X n X 2 −(xi −µ)2  1 √ 2τ    2πτ e−(xi−µ)2 ln(2πτ)−1 ln L(µ, τ) = . ln = 2τ i=1 i=1</span></div>

<p>Derivováním podle <em>µ</em> dostaneme</p>

<div class="facsimile" style="width:40.914em" data-crop="121,235,857,1574,1096" data-label-masks=""><img src="assets/sazba/p121-235-857.webp" loading="lazy" width="1339" height="239" alt=""><span class="transcript">∂µ = 2 Pn i=1(xi −µ) ∂ln L(µ, τ) 2τ = 0, n X xi −nµ = 0. Řešením této rovnice je maximálně věrohodný odhad což lze převést na rovnost i=1 ˆµn = ¯Xn.</span></div>

</div>

<div class="admonition example"><p class="admonition-title">Příklad 7.10 <span class="statement-name">(– parametry normálního rozdělení – pokračování)<strong>.</strong></span></p>

<p><em>Sestrojme MLE odhad parametrů µ a σ</em><sup>2</sup> <em>normálního rozdělení</em> N(<em>µ, σ</em><sup>2</sup>)<em>.</em></p>

<p>Derivujeme-li log-věrohodnost</p>

<div class="facsimile" style="width:17.692em" data-crop="121,615,1248,1194,1355" data-label-masks=""><img src="assets/sazba/p121-615-1248.webp" loading="lazy" width="579" height="107" alt=""><span class="transcript">n X 2 ln(2πτ) −(xi −µ)2   −1 ln L(µ, τ) = 2τ i=1</span></div>

<p>podle <em>τ</em>, dostaneme</p>

<div class="facsimile" style="width:34.253em" data-crop="121,235,1412,1356,1815" data-label-masks=""><img src="assets/sazba/p121-235-1412.webp" loading="lazy" width="1121" height="403" alt=""><span class="transcript">2 2π 2πτ + Pn i=1(xi −µ)2 ∂ln L(µ, τ) ∂τ = −n1 2τ 2 = 0, což lze převést na rovnost Pn i=1(xi −µ)2 −n + τ = 0. n X Tedy τ = 1 (xi −µ)2. Dosazením odhadu µ získáme maximálně věrohodný odhad n i=1 n X n = ˆτn = 1 (Xi −¯Xn)2. ˆσ2 n i=1</span></div>

</div>

<h4 class="topic-heading"><strong>Odhad rozdělení – příklad</strong></h4>

<div class="admonition example"><p class="admonition-title">Příklad 7.11 <span class="statement-name">(– čekání na autobus – srovnání rozdělení)<strong>.</strong></span></p>

<p><em>Odhadněme parametry známých spojitých rozdělení pro pozorované doby čekání na autobus. Porovnejme hustoty s odhadnutými paramery s histogramem.</em></p>

<div class="facsimile" style="width:33.794em" data-crop="121,352,2061,1458,2104" data-label-masks=""><img src="assets/sazba/p121-352-2061.webp" loading="lazy" width="1106" height="43" alt=""><span class="transcript">0.1 0.3 0.5 0.7 1.0 1.9 2.8 3.4 3.5 3.8 5.3 7.7 8.6 8.7 11.1</span></div>

<p>Odhadneme parametry rovnoměrného Unif(0<em>, b</em>), exponenciálního Exp(<em>λ</em>) a normálního roz&shy;dělení N(<em>µ, σ</em><sup>2</sup>) pomocí metody maximální věrohodnosti. Pro rovnoměrné a exponenciální rozdělení viz cvičení:</p>

<a class="source-page" id="strana-122" href="assets/BI-PST-Textbook.pdf#page=122">Strana 122</a>

<div class="facsimile" style="width:18.792em" data-crop="122,597,329,1212,515" data-label-masks=""><img src="assets/sazba/p122-597-329.webp" loading="lazy" width="615" height="186" alt=""><span class="transcript">Rozdělení Odhadnuté parametry Rovnoměrné a = 0 ˆbn = 11.1 Exponenciální ˆλn = 0.25 − Normální ˆµn = 3.96 ˆσ2 n = 11.7.</span></div>

</div>

<h4 class="topic-heading"><strong>Odhad rozdělení – příklad</strong></h4>

<div class="admonition example"><p class="admonition-title">Příklad 7.11</p>

<div class="facsimile" style="width:40.914em" data-crop="122,235,617,1574,1289" data-label-masks="8,2,204,35"><img src="assets/sazba/p122-235-617.webp" loading="lazy" width="1339" height="672" alt=""><span class="transcript">(– čekání na autobus – srovnání rozdělení, pokračování). Porovnejme histogram s hustotami s odhadnutými parametry: 0.00 0.05 0.10 0.15 0.20 Density 0 2 4 6 8 10 12 waiting_time</span></div>

<p>Histogramu je nejblíže exponenciální rozdělení.</p>

</div>
