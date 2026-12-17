<a class="source-page" id="strana-109" href="assets/BI-PST-Textbook.pdf#page=109">Strana 109</a>

# 6 Základní pojmy statistiky {#section-6}

## 6.1 Statistické metody {#subsection-6-1}

<h3 class="topic-heading"><strong>Úvod do statistiky</strong></h3>

<p>Doposud jsme pracovali s <em>pravděpodobnostními</em> problémy se <em>známými parametry</em>. Napří&shy;klad pokud máme urnu s <em>r</em> červenými a <em>b</em> modrými kuličkami, můžeme:</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> najít pravděpodobnost, že vytáhneme modrou kuličku,</li>
<li><span class="item-marker" aria-hidden="true">•</span> najít pravděpodobnost, že mezi třemi tahy s vracením či bez vracení bude určitý počet modrých kuliček,</li>
<li><span class="item-marker" aria-hidden="true">•</span> najít střední hodnotu počtu modrých kuliček v deseti tazích s vracením,</li>
<li><span class="item-marker" aria-hidden="true">•</span> zkoumat chování posloupnosti 1000 tahů,</li>
<li><span class="item-marker" aria-hidden="true">•</span> apod.</li>
</ul>

<p>Dále budeme řešit<em> statistické</em> problémy. Např. když máme urnu s<em> neznámým</em> počtem červených a modrých kuliček, můžeme na základě náhodného výběru:</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> odhadnout podíl červených a modrých,</li>
<li><span class="item-marker" aria-hidden="true">•</span> testovat, zda je v urně 50% modrých kuliček nebo více,</li>
<li><span class="item-marker" aria-hidden="true">•</span> testovat, zda je ve dvou různých urnách stejný poměr červených a modrých nebo ne,</li>
<li><span class="item-marker" aria-hidden="true">•</span> apod.</li>
</ul>

<p>V <em>teorii pravděpodobnosti</em> vytváříme matematické modely procesů (experimentů, testů apod.) jejichž výsledek je náhodný. Tyto <em>modely</em> pak <em>využíváme k predikci</em> možných <em>výsledků</em>, tj. určujeme pravděpodobnosti jevů, rozdělení a střední hodnoty náhodných veličin apod.</p>

<p><em>Matematická statistika</em> postupuje do jisté míry opačně. <em>Na základě</em> skutečných <em>výsledků vybíráme</em> vhodný model, <em>odhadujeme</em> hodnoty jeho parametrů, <em>testujeme</em> hypotézy o těchto parametrech a <em>ověřujeme</em> shodu modelu se skutečností.</p>

## 6.2 Náhodný výběr {#subsection-6-2}

<div class="admonition definition"><p class="admonition-title">Definice 6.1.</p>

<p><em>n</em>-tice stejně rozdělených nezávislých náhodných veličin (i.i.d.) <em>X</em><sub>1</sub><em>, . . . , X</em><sub><em>n</em></sub> s distribuční funkcí <em>F</em> se nazývá <em>náhodný výběr</em> z rozdělení <em>F</em>.</p>

</div>

<div class="admonition example"><p class="admonition-title">Příklady 6.2.</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> Měření určité fyzikální veličiny při <em>n</em> nezávislých opakováních experimentu.</li>
<li><span class="item-marker" aria-hidden="true">•</span> Délka běhu algoritmu při <em>n</em> opakovaných spuštěních.</li>
<li><span class="item-marker" aria-hidden="true">•</span> Měření výšky <em>n</em> náhodně vybraných lidí.</li>
</ul>

</div>

<div class="admonition definition"><p class="admonition-title">Definice 6.3.</p>

<p><em>Realizace náhodného výběru</em> (vektor náhodných pozorování, případně jen<em> data</em>) je <em>n</em>-tice konkrétních pozorovaných čísel <em>x</em><sub>1</sub><em>, . . . , x</em><sub><em>n</em></sub>.</p>

</div>

<a class="source-page" id="strana-110" href="assets/BI-PST-Textbook.pdf#page=110">Strana 110</a>

### 6.2.1 Kroky statistického uvažování {#subsubsection-6-2-1}

<p>Mějme náhodný výběr z neznámého rozdělení. Na základě naměřených dat (realizace náhod&shy;ného výběru) chceme o tomto rozdělení zjistit co nejvíce.</p>

<p><em>Typické kroky</em> při statistickém zkoumání:</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> <em>Odhad tvaru rozdělení</em> – zúžení úvah na třídu rozdělení<em> F</em><sub><em>θ</em></sub> určenou neznámým parame&shy;trem <em>θ</em>. Vychází z apriorní znalosti, intuice nebo zkušenosti.</li>
<li><span class="item-marker" aria-hidden="true">•</span> <em>Odhad parametrů rozdělení</em><ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">–</span> <em>Bodový odhad</em> – určení“nejpravděpodobnější” hodnoty <em>θ</em>.</li>
<li><span class="item-marker" aria-hidden="true">–</span> <em>Intervalový odhad</em> – určení intervalu, ve kterém <em>θ</em> leží s danou vysokou pravděpo&shy;dobností.</li>
</ul></li>
<li><span class="item-marker" aria-hidden="true">•</span> <em>Ověření správnosti modelu – testování hypotéz</em><ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">–</span> <em>Testy dobré shody</em> – ověřujeme hypotézy o tvaru pravděpodobnostního rozdělení. Např. jestli má zkoumaná veličina normální rozdělení.</li>
<li><span class="item-marker" aria-hidden="true">–</span> <em>Parametrické testy</em> – vytvoříme hypotézu o parametru<em> θ</em> (např.<em> θ</em> = 0) a na základě dat se snažíme rozhodnout, zda je nebo není možné tuto hypotézu zamítnout.</li>
</ul></li>
</ul>

## 6.3 Odhad tvaru rozdělení {#subsection-6-3}

<h3 class="topic-heading"><strong>Odhad tvaru rozdělení – volba modelu</strong></h3>

<p><em>Rozdělení</em> zkoumané náhodné veličiny většinou <em>nemůže být</em> zcela <em>libovolné</em>. Na základě předchozí zkušenosti, intuice nebo povahy problému často</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> tušíme, zda je sledovaná veličina diskrétní nebo spojitá,</li>
<li><span class="item-marker" aria-hidden="true">•</span> známe přibližný tvar jejího rozdělení (např. exponenciální, normální,...),</li>
<li><span class="item-marker" aria-hidden="true">•</span> případně i další určující vlastnosti (rozpětí hodnot dat, nulová střední hodnota,...).</li>
</ul>

<p>Tyto informace nás vedou k <em>volbě</em> určitého <em>modelu</em>, tedy k</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> volbě parametrické třídy rozdělení {<em>F</em><sub><em>θ</em></sub>(<em>x</em>)|<em>θ</em> ∈ Θ}, kde Θ je množina všech možných hodnot parametru <em>θ</em></li>
<li><span class="item-marker" aria-hidden="true">•</span> a <em>předpokladu</em>, že náš náhodný výběr pochází z rozdělení, které je v této rodině.</li>
</ul>

<div class="admonition example"><p class="admonition-title">Příklady možných modelů</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> <em>Bernoulliho rozdělení</em> – házení neznámou mincí</li>
</ul>

<div class="facsimile" style="width:7.914em" data-crop="110,816,2131,1075,2177" data-label-masks=""><img src="assets/sazba/p110-816-2131.webp" loading="lazy" width="259" height="46" alt=""><span class="transcript">{Be(p)|p ∈[0, 1]}</span></div>

<p>Parametr <em>θ</em> =<em> p</em> a Θ = [0<em>,</em> 1].</p>

<a class="source-page" id="strana-111" href="assets/BI-PST-Textbook.pdf#page=111">Strana 111</a>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> <em>Exponenciální rozdělení</em> – časy mezi dvěma příchozími požadavky na databázový server</li>
</ul>

<div class="facsimile" style="width:10.175em" data-crop="111,779,397,1112,443" data-label-masks=""><img src="assets/sazba/p111-779-397.webp" loading="lazy" width="333" height="46" alt=""><span class="transcript">{Exp(λ)|λ ∈(0, +∞)}</span></div>

<p>Parametr <em>θ</em> =<em> λ</em> a Θ = (0<em>,</em> +∞).</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> <em>Normální rozdělení</em> – výsledky IQ testu v dané populaci</li>
</ul>

<div class="facsimile" style="width:18.181em" data-crop="111,648,567,1243,627" data-label-masks=""><img src="assets/sazba/p111-648-567.webp" loading="lazy" width="595" height="60" alt=""><span class="transcript">{N(µ, σ2)|µ ∈(−∞, +∞), σ2 ∈(0, +∞)}</span></div>

<p>Odpovídá dvourozměrnému parametru <em>θ</em> = (<em>µ, σ</em><sup>2</sup>) a Θ = (−∞<em>,</em> +∞) × (0<em>,</em> +∞).</p>

</div>

### 6.3.1 Histogram {#subsubsection-6-3-1}

<p>Hustotu můžeme odhadovat pomocí histogramu.</p>

<div class="facsimile" style="width:25.331em" data-crop="111,433,833,1262,1149" data-label-masks=""><img src="assets/sazba/p111-433-833.webp" loading="lazy" width="829" height="316" alt=""><span class="transcript">4 1 · 10 0.4 3 1 · 10 2 1 · 10 0.2 1 1 · 10 xmin xmax xmin xmax 2 2.5 3 3.5 4 4.5 5 5.5 6 0</span></div>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> Určíme rozsah dat.</li>
<li><span class="item-marker" aria-hidden="true">•</span> Zvolíme počet“přihrádek” <em>k</em> a jejich velikost <em>h</em> (zde <em>k</em> = 4 a <em>h</em> = 1).</li>
<li><span class="item-marker" aria-hidden="true">•</span> Nad každou přihrádkou nakreslíme sloupeček velikosti</li>
</ul>

<div class="facsimile" style="width:17.692em" data-crop="111,657,1388,1236,1478" data-label-masks=""><img src="assets/sazba/p111-657-1388.webp" loading="lazy" width="579" height="90" alt=""><span class="transcript">ozn. = mi h · n. počet pozorování v přihrádce h · počet všech pozorování</span></div>

<p>Všimněme si, že plocha pod histogramem je rovna 1. A to díky dělení celkovým počtem pozorování <em>n</em>. (To se ne vždy provádí.) V takovém případě se nám bude histogram dobře vizuálně porovnávat s hustotami známých rozdělení. Otázkou ovšem zůstává, jak volit počet a umístění přihrádek a mají-li být stejně velké. To není vždy jednoduchá otázka a při nevhodné volbě nám histogram moc neřekne. Velmi spolehlivou vizualizací je vždy empirická distribuční funkce.</p>

<div class="admonition example"><p class="admonition-title">Příklad 6.4.</p>

<p>Naměřili jsme 1000 hodnot z neznámého rozdělení. Histogram hodnot:</p>

<div class="facsimile" style="width:27.469em" data-crop="111,498,1797,1397,2242" data-label-masks=""><img src="assets/sazba/p111-498-1797.webp" loading="lazy" width="899" height="445" alt=""><span class="transcript">N(µ, σ2) 0.4 0.3 fX 0.2 0.1 −4 −3 −2 −1 0 1 2 3 4 0 x</span></div>

<a class="source-page" id="strana-112" href="assets/BI-PST-Textbook.pdf#page=112">Strana 112</a>

<p>Můžeme předpokládat, že se jedná o hodnoty z<em> normálního rozdělení</em> s neznámými parametry <em>µ</em> a <em>σ</em><sup>2</sup>.</p>

</div>

### 6.3.2 Empirická distribuční funkce {#subsubsection-6-3-2}

<p>Distribuční funkci můžeme odhadovat pomocí empirické distribuční funkce.</p>

<div class="facsimile" style="width:19.586em" data-crop="112,584,587,1225,698" data-label-masks=""><img src="assets/sazba/p112-584-587.webp" loading="lazy" width="641" height="111" alt=""><span class="transcript">n X Fn(x, X1, . . . , Xn) = Fn(x) = 1 1{Xi≤x}, n i=1</span></div>

<p>Jinými slovy pravděpodobnost, že zkoumaná veličina bude menší nebo rovná <em>x</em>, můžeme odhadnout jako podíl pozorovaných dat, která jsou menší nebo rovná <em>x</em>:</p>

<div class="facsimile" style="width:54.572em" data-crop="112,0,811,1786,1238" data-label-masks=""><img src="assets/sazba/p112-0-811.webp" loading="lazy" width="1786" height="427" alt=""><span class="transcript">1 0.5 1 n = 1 10 0 xmin xmax ✓Empirická distribuční funkce je po částech konstantní se skoky velikosti 1 n v pozoro- vaných hodnotách. Později uvidíme, že je dobrým odhadem distribuční funkce rozdělení ze kterého náhodný výběr pochází.</span></div>

<div class="admonition example"><p class="admonition-title">Příklad 6.5.</p>

<p>Naměřili jsme 100 a 1000 hodnot z neznámého rozdělení. Empirická distribuční funkce:</p>

<div class="facsimile" style="width:24.078em" data-crop="112,538,1325,1326,1744" data-label-masks=""><img src="assets/sazba/p112-538-1325.webp" loading="lazy" width="788" height="419" alt=""><span class="transcript">1 0.8 0.6 0.4 0.2 N(µ, σ2) −4 −2 0 2 4 6 0</span></div>

<p>Můžeme předpokládát, že se jedná o hodnoty z<em> normálního rozdělení</em> s neznámými parametry <em>µ</em> a <em>σ</em><sup>2</sup>.</p>

</div>

<h4 class="topic-heading"><strong>Odhad tvaru rozdělení – příklad</strong></h4>

<div class="admonition example"><p class="admonition-title">Příklad 6.6 <span class="statement-name">(– čekání na autobus)<strong>.</strong></span></p>

<p>Každé ráno změříme, jak dlouho jsme čekali na autobus cestou do školy. Za 15 dní jsme napozorovali následující data (v minutách, seřazené):</p>

<div class="facsimile" style="width:11.764em" data-crop="112,712,2033,1097,2160" data-label-masks=""><img src="assets/sazba/p112-712-2033.webp" loading="lazy" width="385" height="127" alt=""><span class="transcript">0.1 0.3 0.5 0.7 1.0 1.9 2.8 3.4 3.5 3.8 5.3 7.7 8.6 8.7 11.1</span></div>

<p>Předpokládejme, že doby čekání tvoří náhodný výběr (<em>X</em><sub>1</sub><em>, ..., X</em><sub>15</sub>) z neznámého rozdělení. <em>Najděme histogram a empirickou distribuční funkci tohoto rozdělení.</em></p>

</div>

<a class="source-page" id="strana-113" href="assets/BI-PST-Textbook.pdf#page=113">Strana 113</a>

<h4 class="topic-heading"><strong>Odhad tvaru rozdělení – příklad</strong></h4>

<div class="admonition example"><p class="admonition-title">Příklad 6.6 <span class="statement-name">(– čekání na autobus – histogram)<strong>.</strong></span></p>

<p>Data jsou z intervalu [0<em>,</em> 12]. Pokud zvolíme počet přihrádek <em>k</em> pro histogram příliš malý nebo velký, odhad bude nepřesný:</p>

<div class="facsimile" style="width:33.794em" data-crop="113,304,488,1410,531" data-label-masks=""><img src="assets/sazba/p113-304-488.webp" loading="lazy" width="1106" height="43" alt=""><span class="transcript">0.1 0.3 0.5 0.7 1.0 1.9 2.8 3.4 3.5 3.8 5.3 7.7 8.6 8.7 11.1</span></div>

<p>&gt;hist(waiting_time,prob=T,breaks=12)</p>

<div class="facsimile" style="width:23.161em" data-crop="113,500,618,1258,1041" data-label-masks=""><img src="assets/sazba/p113-500-618.webp" loading="lazy" width="758" height="423" alt=""><span class="transcript">0.00 0.05 0.10 0.15 0.20 0.25 Density 0 2 4 6 8 10 12 waiting_time</span></div>

<p>Počet přihrádek je patrně příliš velký, odhad je kostrbatý.</p>

</div>

<h4 class="topic-heading"><strong>Odhad tvaru rozdělení – příklad</strong></h4>

<div class="admonition example"><p class="admonition-title">Příklad 6.6 <span class="statement-name">(– čekání na autobus – histogram)<strong>.</strong></span></p>

<p>Data jsou z intervalu [0<em>,</em> 12]. Pokud zvolíme počet přihrádek <em>k</em> pro histogram příliš malý nebo velký, odhad bude nepřesný:</p>

<div class="facsimile" style="width:33.794em" data-crop="113,304,1304,1410,1347" data-label-masks=""><img src="assets/sazba/p113-304-1304.webp" loading="lazy" width="1106" height="43" alt=""><span class="transcript">0.1 0.3 0.5 0.7 1.0 1.9 2.8 3.4 3.5 3.8 5.3 7.7 8.6 8.7 11.1</span></div>

<p>&gt;hist(waiting_time,prob=T,breaks=2)</p>

<div class="facsimile" style="width:23.161em" data-crop="113,500,1434,1258,1857" data-label-masks=""><img src="assets/sazba/p113-500-1434.webp" loading="lazy" width="758" height="423" alt=""><span class="transcript">0.00 0.02 0.04 0.06 0.08 0.10 0.12 Density 0 5 10 15 waiting_time</span></div>

<p>Počet přihrádek je patrně příliš malý, odhad je pouze hrubý.</p>

</div>

<h4 class="topic-heading"><strong>Odhad tvaru rozdělení – příklad</strong></h4>

<div class="admonition example"><p class="admonition-title">Příklad 6.6</p>

<div class="facsimile" style="width:40.914em" data-crop="113,235,2043,1574,2199" data-label-masks="8,3,129,36 129,3,139,36 139,3,187,36"><img src="assets/sazba/p113-235-2043.webp" loading="lazy" width="1339" height="156" alt=""><span class="transcript">(– čekání na autobus – histogram). Data jsou z intervalu [0, 12]. Zdá se být rozumné rozdělit interval na šest částí po dvou minutách. Každé pozorování přidá do histogramu 1 h·n = 1 2·15 = 0.0 ¯33: 0.1 0.3 0.5 0.7 1.0 1.9 2.8 3.4 3.5 3.8 5.3 7.7 8.6 8.7 11.1</span></div>

<p>&gt;hist(waiting_time,prob=T)</p>

<a class="source-page" id="strana-114" href="assets/BI-PST-Textbook.pdf#page=114">Strana 114</a>

<div class="facsimile" style="width:23.161em" data-crop="114,500,328,1258,763" data-label-masks=""><img src="assets/sazba/p114-500-328.webp" loading="lazy" width="758" height="435" alt=""><span class="transcript">0.00 0.05 0.10 0.15 0.20 Density G G G G GG G G G G G G G G GG G G G G G G G G G GG G G G G G G G G G G GG G G G G G G G G G G G G GG G G G G G G G G G G G G G GG 0 2 4 6 8 10 12 waiting_time</span></div>

<p>Histogram připomíná exponenciální rozdělení.</p>

</div>

<div class="admonition example"><p class="admonition-title">Příklad 6.6 <span class="statement-name">(– čekání na autobus – empirická distribuční funkce)<strong>.</strong></span></p>

<p>Pro <em>F</em><sub><em>n</em></sub> Postupujeme zleva doprava, v každém pozorovaném bodě přidáváme skok o velikosti 1<em>/</em>15:</p>

<p>&gt;plot(ecdf(waiting_time))</p>

<div class="facsimile" style="width:40.914em" data-crop="114,235,960,1574,1594" data-label-masks=""><img src="assets/sazba/p114-235-960.webp" loading="lazy" width="1339" height="634" alt=""><span class="transcript">0.0 0.2 0.4 0.6 0.8 1.0 G G G G G G G G Fn(x) G G G G G G G 0 2 4 6 8 10 12 waiting_time Nyní můžeme odhadovat pravděpodobnosti tvaru P(X ≤x) pomocí Fn(x). Např. pravděpo- dobnost, že nebudeme čekat déle než šest minut, odhadneme pomocí Fn(6) = 11/15 .= 0.733. Tedy jde o podíl pozorování, která jsou menší nebo rovna 6.</span></div>

</div>

<h4 class="topic-heading"><strong>Odhad tvaru rozdělení – kvantily</strong></h4>

<p><em>Kvantily q</em><sub><em>α</em></sub> rozdělují populaci tak, že pod<em> α</em>-kvantilem by mělo být<em> α</em>% hodnot a nad ním (1 − <em>α</em>)% hodnot. Medián, tedy 50%-kvantil, dělí populaci na dvě stejně velké části co do pravděpodobnosti. Označíme-li seřazená data jako</p>

<div class="facsimile" style="width:40.914em" data-crop="114,235,1819,1574,2046" data-label-masks=""><img src="assets/sazba/p114-235-1819.webp" loading="lazy" width="1339" height="227" alt=""><span class="transcript">  x(1), x(2), ..., x(n) , můžeme α%-kvantil odhadnout jako x(⌈nα⌉). Medián q0.5 tak odhadneme jako prostřední hod- notu ze seřazených dat, x(⌈n 2 ⌉). Jedná se tak o inverzi empirické distribuční funkce. Je-li počet dat sudý, některý software odhaduje medián jako průměr x( n 2 ) a x( n 2 +1).</span></div>

<div class="admonition example"><p class="admonition-title">Příklad 6.7 <span class="statement-name">(– čekání na autobus – medián)<strong>.</strong></span></p>

<p><em>Odhadněme medián doby čekání na autobus z po&shy;zorovaných dat:</em></p>

<div class="facsimile" style="width:40.914em" data-crop="114,235,2127,1574,2252" data-label-masks=""><img src="assets/sazba/p114-235-2127.webp" loading="lazy" width="1339" height="125" alt=""><span class="transcript">0.1 0.3 0.5 0.7 1.0 1.9 2.8 3.4 3.5 3.8 5.3 7.7 8.6 8.7 11.1 Medián odhadneme jako prostřední pozorovanou hodnotu. Tedy s pravděpodobností přibližně 50% budeme čekat méně než 3.4 minuty a též více než 3.4 minuty.</span></div>

</div>
