<a class="source-page" id="strana-134" href="assets/BI-PST-Textbook.pdf#page=134">Strana 134</a>

# 9 Testování hypotéz {#section-9}

## 9.1 Princip testování hypotéz {#subsection-9-1}

<h3 class="topic-heading"><strong>Testování hypotéz – motivace</strong></h3>

<p>Často potřebujeme ověřit nějaké tvrzení o zkoumaném rozdělení dat, přičemž k dispozici máme jen náhodný výběr.</p>

<p><em>Příjem dodávky zboží</em> Dodávku zboží přijmeme, pokud bude procento vadných výrobků menší než určitá hranice, např. 5%.</p>

<p>Často není možné prověřit všechny výrobky. Provedeme tedy náhodný výběr a otestujeme jejich funkčnost. Na základě výsledků máme rozhodnout, zda dodávku přijmout, či ne.</p>

<p><em>Zlepšení technologického procesu</em> Byl navržen nový způsob výroby. Než se uvede do provozu, je nutno rozhodnout, zda je skutečně lepší, než ten současný.</p>

<p>Naměříme <em>n</em><sub>1</sub> vzorků vyrobených původní metodou a <em>n</em><sub>2</sub> vzorků vyrobených novou meto&shy;dou. Na jejich základě máme rozhodnout, zda je nová metoda lepší, či ne.</p>

<h3 class="topic-heading"><strong>Testování hypotéz – hypotézy</strong></h3>

<p>Mějme <em>náhodný výběr</em> z nějakého rozdělení. <em>Tvrzení o</em> tomto <em>rozdělení</em>, která nemůžeme s jistotou potvrdit, nazýváme <em>hypotézy</em>.</p>

<p>Mechanismus, jak na základě napozorovaných dat ověřovat platnost takových tvrzení, nazýváme <em>testování hypotéz</em>. Používáme dva <em>základní pojmy</em>:</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> <em>Nulová hypotéza H</em><sub>0</sub> označuje tvrzení, které chceme potvrdit nebo zamítnout.</li>
<li><span class="item-marker" aria-hidden="true">•</span> <em>Alternativní hypotéza H</em><sub><em>A</em></sub> je opačné tvrzení, které stavíme proti <em>H</em><sub>0</sub>.</li>
</ul>

<p><em>Typy hypotéz</em>:</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> <em>Neparametrické</em> – výběr z obecného rozdělení. Tvrzení se týkají různých vlastností roz&shy;dělení (např. mediánu), případně tvaru celého rozdělení (testy dobré shody).</li>
</ul>

<div class="facsimile" style="width:39.692em" data-crop="134,275,1767,1574,1860" data-label-masks=""><img src="assets/sazba/p134-275-1767.webp" loading="lazy" width="1299" height="93" alt=""><span class="transcript">• Parametrické – náhodný výběr z rozdělení s parametrem θ ∈Rd. Tvrzení se týkají hodnoty θ.</span></div>

<h3 class="topic-heading"><strong>Testování hypotéz – chyby testování</strong></h3>

<p><em>Test</em> nulové <em>hypotézy H</em><sub>0</sub> proti alternativní hypotéze <em>H</em><sub><em>A</em></sub> je tedy rozhodovací proces, na jehož základě <em>zamítneme</em> nebo <em>nezamítneme</em> hypotézu <em>H</em><sub>0</sub>.</p>

<p>Při rozhodování se můžeme dopustit jedné ze dvou <em>chyb</em>:</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> Zamítneme <em>H</em><sub>0</sub>, ačkoli platí – <em>chyba prvního druhu</em>.</li>
<li><span class="item-marker" aria-hidden="true">•</span> Nezamítneme <em>H</em><sub>0</sub>, ačkoli neplatí (platí <em>H</em><sub><em>A</em></sub>) – <em>chyba druhého druhu</em>.</li>
</ul>

<a class="source-page" id="strana-135" href="assets/BI-PST-Textbook.pdf#page=135">Strana 135</a>

<p>Většinou lze mít pod kontrolou pouze pravděpodobnost jedné z těchto chyb.</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> Chceme, aby pravděpodobnost <em>chyby prvního druhu</em> byla <em>nejvýš rovna</em> zvolené hodnotě <em>α</em>, kterou nazýváme <em>hladinou významnosti testu</em>.</li>
<li><span class="item-marker" aria-hidden="true">•</span> Běžně volíme <em>α</em> = 5% nebo <em>α</em> = 1%.</li>
<li><span class="item-marker" aria-hidden="true">•</span> Chyba druhého druhu pak může být vysoká či nízká, v závislosti na rozsahu zkoumaného výběru a dalších faktorech.</li>
<li><span class="item-marker" aria-hidden="true">•</span> Hodnota 1 − P(chyba druhého druhu) se nazývá <em>síla testu</em>.</li>
</ul>

<h3 class="topic-heading"><strong>Testování hypotéz – možné výsledky</strong></h3>

<p>Možné výsledky testování:</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> <em>Zamítáme</em> hypotézu <em>H</em><sub>0</sub> (přijímáme <em>H</em><sub><em>A</em></sub>) – s možnou malou pravděpodobností chyby <em>α</em>.</li>
<li><span class="item-marker" aria-hidden="true">•</span> <em>Nezamítáme H</em><sub>0</sub>.</li>
</ul>

<p>Postavení obou hypotéz je tak asymetrické. <em>Za nulovou hypotézu volíme tu, jejíž neoprávněné zamítnutí (tedy chyba prvního druhu) by bylo závažnější.</em></p>

<p><em>Hypotézu, kterou potřebujeme prověřit, volíme jako alternativní hypotézu H</em><sub><em>A</em></sub><em>.</em> Zamítnutí <em>H</em><sub>0</sub> ve prospěch <em>H</em><sub><em>A</em></sub> je silný výsledek.</p>

<h3 class="topic-heading"><strong>Testování hypotéz – možné výsledky</strong></h3>

<p>Celkově tedy říkáme, že <em>“testujeme hypotézu H</em><sub>0</sub> <em>proti alternativě H</em><sub><em>A</em></sub> <em>na hladině význam&shy;nosti α”</em>.</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> Jestliže zamítáme hypotézu <em>H</em><sub>0</sub>, můžeme tedy s velkou spolehlivostí tvrdit, že platí alternativa <em>H</em><sub><em>A</em></sub>. Říkáme, že tvrzení <em>H</em><sub><em>A</em></sub> je <em>“statisticky významné”</em>.</li>
<li><span class="item-marker" aria-hidden="true">•</span> Pokud <em>H</em><sub>0</sub> nezamítáme, nazýváme tvrzení <em>H</em><sub><em>A</em></sub> <em>“statisticky nevýznamné”</em>.</li>
</ul>

## 9.2 Parametrické testy {#subsection-9-2}

<h3 class="topic-heading"><strong>Parametrické testy a intervaly spolehlivosti</strong></h3>

<p>Nechť <em>X</em><sub>1</sub><em>, . . . , X</em><sub><em>n</em></sub> je náhodný výběr z rozdělení s parametrem <em>θ</em>. Chceme testovat parametrickou hypotézu proti <em>oboustranné alternativě</em>:</p>

<div class="facsimile" style="width:40.914em" data-crop="135,235,1807,1574,2063" data-label-masks=""><img src="assets/sazba/p135-235-1807.webp" loading="lazy" width="1339" height="256" alt=""><span class="transcript">H0 : θ = θ0 proti HA : θ̸ = θ0, pro konkrétní hodnotu θ0.  oboustranný 100(1 −α)% interval spolehlivosti pro θ, sestavený na základě náhodného výběru. Pak platí L(X), U(X) Vezměmě  = 1 −α. θ ∈(L, U) P</span></div>

<p>Rozhodneme se následovně:</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> <em>Zamítneme</em> hypotézu <em>H</em><sub>0</sub>, jestliže <em>θ</em><sub>0</sub> <em>/</em>∈ (<em>L, U</em>).</li>
<li><span class="item-marker" aria-hidden="true">•</span> <em>Nezamítneme H</em><sub>0</sub>, jestliže <em>θ</em><sub>0</sub> ∈ (<em>L, U</em>).</li>
</ul>

<a class="source-page" id="strana-136" href="assets/BI-PST-Textbook.pdf#page=136">Strana 136</a>

<h3 class="topic-heading"><strong>Parametrické testy a intervaly spolehlivosti</strong></h3>

<p>Ověřme, že se jedná o test na požadované <em>hladině významnosti α</em>:</p>

<p>Za <em>platnosti</em> nulové hypotézy <em>H</em><sub>0</sub>, tj. <em>θ</em> = <em>θ</em><sub>0</sub>, je pravděpodobnost <em>chyby prvního druhu</em> rovna</p>

<div class="facsimile" style="width:30.769em" data-crop="136,401,569,1408,690" data-label-masks=""><img src="assets/sazba/p136-401-569.webp" loading="lazy" width="1007" height="121" alt=""><span class="transcript"> = P θ0 /∈(L, U)|θ = θ0 θ /∈(L, U)  P(zamítneme H0|H0 platí) = P  = 1 −(1 −α) = α, θ ∈(L, U) = 1 −P</span></div>

<p>protože (<em>L, U</em>) je konfidenční interval pro<em> θ</em> o spolehlivosti 1−<em>α</em>.<em> Hladina významnosti</em> našeho</p>

<p>testu je tedy skutečně <em>α</em>. Rozhodovací pravidlo (test) lze volit mnoha způsoby. Dá se ale</p>

<p>ukázat (viz literatura), že pro širokou třídu rozdělení dostaneme testováním pomocí (1 − <em>α</em>)% konfidenčních intervalů <em>nejnižší pravděpodobnost chyby druhého druhu</em> při dané hladině významnosti <em>α</em>. Získáváme tak <em>nejsilnější test</em> proti příslušné alternativě.</p>

<h3 class="topic-heading"><strong>Parametrické testy a intervaly spolehlivosti</strong></h3>

<p>Nyní chceme testovat parametrickou hypotézu proti <em>jednostranné alternativě</em>:</p>

<div class="facsimile" style="width:16.714em" data-crop="136,631,1208,1178,1259" data-label-masks=""><img src="assets/sazba/p136-631-1208.webp" loading="lazy" width="547" height="51" alt=""><span class="transcript">H0 : θ = θ0 proti HA : θ &gt; θ0.</span></div>

<p>K testování použijeme typ intervalu <em>odpovídající alternativní hypotéze</em>, tj. <em>horní</em> 100(1 − <em>α</em>)% <em>interval spolehlivosti</em> (<em>L,</em> +∞) pro <em>θ</em>. Platí</p>

<div class="facsimile" style="width:16.836em" data-crop="136,629,1389,1180,1460" data-label-masks=""><img src="assets/sazba/p136-629-1389.webp" loading="lazy" width="551" height="71" alt=""><span class="transcript"> = P(L &lt; θ) = 1 −α. θ ∈(L, +∞) P</span></div>

<p>Pokud bude <em>θ</em><sub>0</sub> mimo tento interval, platí s velkou pravděpodobností <em>H</em><sub><em>A</em></sub>. Test volíme násle&shy;dovně:</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> <em>Zamítneme</em> hypotézu <em>H</em><sub>0</sub>, jestliže <em>θ</em><sub>0</sub> <em>/</em>∈ (<em>L,</em> +∞), tj. <em>θ</em><sub>0</sub> <em>&lt; L</em>.</li>
<li><span class="item-marker" aria-hidden="true">•</span> <em>Nezamítneme H</em><sub>0</sub>, jestliže <em>θ</em><sub>0</sub> ∈ (<em>L,</em> +∞), tj. <em>θ</em><sub>0</sub> ≥ <em>L</em>.</li>
</ul>

<div class="admonition note"><p class="admonition-title">Poznámky:</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> <em>Hladina významnosti</em> je opět <em>α</em>.</li>
<li><span class="item-marker" aria-hidden="true">•</span> Analogicky postupujeme v případě opačné alternativy <em>H</em><sub><em>A</em></sub> :<em> θ &lt; θ</em><sub>0</sub>.</li>
<li><span class="item-marker" aria-hidden="true">•</span> Někdy se uvádí nulová hypotéza ve složeném tvaru jako:</li>
</ul>

<div class="facsimile" style="width:16.714em" data-crop="136,672,2084,1219,2136" data-label-masks=""><img src="assets/sazba/p136-672-2084.webp" loading="lazy" width="547" height="52" alt=""><span class="transcript">H0 : θ ≤θ0 proti HA : θ &gt; θ0.</span></div>

<p>Dá se ukázat, že se postup testování založený na intervalech spolehlivosti dá použít stejným způsobem a pro obě formulace tak získáme nejsilnější test.</p>

</div>

<a class="source-page" id="strana-137" href="assets/BI-PST-Textbook.pdf#page=137">Strana 137</a>

<h3 class="topic-heading"><strong>Parametrické testy – ilustrace</strong></h3>

<p>Zamítneme<em> H</em><sub>0</sub> :<em> θ</em> =<em> θ</em><sub>0</sub> ve prospěch oboustranné alternativy<em> H</em><sub><em>A</em></sub> :<em> θ</em≯ =<em> θ</em><sub>0</sub>, pokud testovaná hodnota <em>θ</em><sub>0</sub> neleží v <em>oboustranném</em> konfidenčním intervalu.</p>

<div class="facsimile" style="width:22.428em" data-crop="137,538,471,1272,572" data-label-masks=""><img src="assets/sazba/p137-538-471.webp" loading="lazy" width="734" height="101" alt=""><span class="transcript">U L</span></div>

<p>Zamítneme<em> H</em><sub>0</sub> :<em> θ</em> =<em> θ</em><sub>0</sub><sub> ve prospěch jednostranné alternativy</sub><em> H</em><sub><em>A</em></sub> :<em> θ &gt; θ</em><sub>0</sub>, pokud testovaná hodnota <em>θ</em><sub>0</sub> neleží v <em>horním jednostranném</em> konfidenčním intervalu.</p>

<div class="facsimile" style="width:22.428em" data-crop="137,538,691,1272,792" data-label-masks=""><img src="assets/sazba/p137-538-691.webp" loading="lazy" width="734" height="101" alt=""><span class="transcript">L</span></div>

<p>Zamítneme<em> H</em><sub>0</sub> :<em> θ</em> =<em> θ</em><sub>0</sub><sub> ve prospěch jednostranné alternativy</sub><em> H</em><sub><em>A</em></sub> :<em> θ &lt; θ</em><sub>0</sub>, pokud testovaná hodnota <em>θ</em><sub>0</sub> neleží v <em>dolním jednostranném</em> konfidenčním intervalu.</p>

<div class="facsimile" style="width:22.428em" data-crop="137,538,911,1272,1012" data-label-masks=""><img src="assets/sazba/p137-538-911.webp" loading="lazy" width="734" height="101" alt=""><span class="transcript">U</span></div>

<h3 class="topic-heading"><strong>Parametrické testy – průběh testu</strong></h3>

<p>Průběh testu:</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> Zvolíme hladinu významnosti <em>α</em>.</li>
<li><span class="item-marker" aria-hidden="true">•</span> Napozorujeme realizace náhodného výběru.</li>
<li><span class="item-marker" aria-hidden="true">•</span> Zkonstruujeme konfidenční interval o spolehlivosti 1 − <em>α</em>, odpovídající alternativní hy&shy;potéze <em>H</em><sub><em>A</em></sub>.</li>
<li><span class="item-marker" aria-hidden="true">•</span> Zamítneme <em>H</em><sub>0</sub>, pokud testovaná hodnota <em>θ</em><sub>0</sub> neleží v tomto intervalu spolehlivosti.</li>
</ul>

## 9.3 Testy o parametrech normálního rozdělení {#subsection-9-3}

<div class="facsimile" style="width:38.072em" data-crop="137,235,1547,1481,2261" data-label-masks=""><img src="assets/sazba/p137-235-1547.webp" loading="lazy" width="1246" height="714" alt=""><span class="transcript">Testy o parametrech normálního rozdělení Nechť X1, . . . , Xn je náhodný výběr z N(µ, σ2). Test H0 : µ = µ0 proti alternativě HA : µ̸ = µ0 na hladině významnosti α: • Při známém rozptylu σ2 hypotézu H0 zamítneme, pokud µ0 neleží v intervalu  σ √n , ¯Xn + zα/2 σ √n  ¯Xn −zα/2 . • Při neznámém rozptylu σ2 hypotézu H0 zamítneme, pokud µ0 neleží v intervalu  sn √n , ¯Xn + tα/2,n−1 sn √n  ¯Xn −tα/2,n−1 . 0 proti alternativě HA : σ2̸ = σ2 0 na hladině významnosti α: Test H0 : σ2 = σ2 • Hypotézu H0 zamítneme, pokud σ2 0 neleží v intervalu   ! (n −1)s2 , (n −1)s2 n χ2 n χ2 . α/2,n−1 1−α/2,n−1</span></div>

<a class="source-page" id="strana-138" href="assets/BI-PST-Textbook.pdf#page=138">Strana 138</a>

<div class="facsimile" style="width:38.072em" data-crop="138,235,341,1481,1050" data-label-masks=""><img src="assets/sazba/p138-235-341.webp" loading="lazy" width="1246" height="709" alt=""><span class="transcript">Testy o parametrech normálního rozdělení Nechť X1, . . . , Xn je náhodný výběr z N(µ, σ2). Test H0 : µ = µ0 proti alternativě HA : µ &gt; µ0 na hladině významnosti α: • Při známém rozptylu σ2 hypotézu H0 zamítneme, pokud µ0 neleží v intervalu  σ √n , +∞  ¯Xn −zα . • Při neznámém rozptylu σ2 hypotézu H0 zamítneme, pokud µ0 neleží v intervalu  sn √n , +∞  ¯Xn −tα,n−1 . 0 proti alternativě HA : σ2 &gt; σ2 0 na hladině významnosti α: Test H0 : σ2 = σ2 • Hypotézu H0 zamítneme, pokud σ2 0 neleží v intervalu   ! (n −1)s2 n χ2 , +∞ . α,n−1</span></div>

<h3 class="topic-heading"><strong>Testy o parametrech normálního rozdělení – příklad</strong></h3>

<div class="admonition example"><p class="admonition-title">Příklad 9.1 <span class="statement-name">(– váha kaprů)<strong>.</strong></span></p>

<p><em>Na základě dat o vylovených kaprech z minula chceme na hladině významnosti 5% otestovat, jestli je střední váha kaprů 4.7 kg, nebo jestli je významně nižší.</em> Váhy kaprů považujeme za nezávislé s normálním rozdělením N(<em>µ, σ</em><sup>2</sup>). Zvážením deseti kaprů jsme spočítali výběrový průměr a výběrový rozptyl jako</p>

<div class="facsimile" style="width:16.958em" data-crop="138,627,1288,1182,1346" data-label-masks=""><img src="assets/sazba/p138-627-1288.webp" loading="lazy" width="555" height="58" alt=""><span class="transcript">¯Xn = 4.565 kg a s2 n = 0.0342 kg2.</span></div>

<p>Chceme testovat <em>H</em><sub>0</sub> :<em> µ</em> = 4<em>.</em>7 proti <em>H</em><sub><em>A</em></sub> :<em> µ &lt;</em> 4<em>.</em>7</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> Testujeme proti jednostranné alternativě typu“menší než” na hladině <em>α</em> = 5%, takže potřebu&shy;jeme dolní 95% interval spolehlivosti.</li>
<li><span class="item-marker" aria-hidden="true">•</span> Testujeme hypotézu o střední hodnotě s neznámým rozptylem, tedy použijeme interval založený na Studentově t-rozdělení.</li>
</ul>

<p>Příslušný interval spolehlivosti pak je:</p>

<div class="facsimile" style="width:34.803em" data-crop="138,335,1655,1474,1767" data-label-masks=""><img src="assets/sazba/p138-335-1655.webp" loading="lazy" width="1139" height="112" alt=""><span class="transcript">√     0.0342 √ sn √n −∞, ¯Xn + tα,n−1 −∞, 4.565 + 1.833 = (−∞, 4.672). (L, U) = = 10</span></div>

<p>Testovaná hodnota<em> µ</em><sub>0</sub> = 4<em>.</em>7 v intervalu neleží, tedy na hladině významnosti 5% nulovou hypotézu zamítneme ve prospěch alternativy, že je skutečná střední váha kaprů významně nižší než 4.7 kg.</p>

</div>

## 9.4 Testy hypotéz založené na CLV {#subsection-9-4}

<h3 class="topic-heading"><strong>Testování hypotéz založené na CLV</strong></h3>

<p>Pokud má náhodný výběr jiné než normální rozdělení, můžeme postupovat přibližně. Z centrální limitní věty víme, že výběrový průměr <sup>¯</sup><em>X</em><sub><em>n</em></sub> má v limitě normální rozdělení. Přibližné konfidenční intervaly pro <em>střední hodnotu</em> tak lze sestavit stejně, jako pro výběr z normálního rozdělení.</p>

<p>Testy založené na konfidenčních intervalech pak mají<em> asymptotickou</em> hladinu významnosti <em>α</em>.</p>

<a class="source-page" id="strana-139" href="assets/BI-PST-Textbook.pdf#page=139">Strana 139</a>

<h3 class="topic-heading"><strong>Testování hypotéz založené na CLV</strong></h3>

<div class="admonition example"><p class="admonition-title">Příklad 9.2 <span class="statement-name">(– test vyváženosti mince)<strong>.</strong></span></p>

<p><em>Z dvaceti hodů mincí nám padla jen čtyřikrát hlava. Je mince nevyvážená? Testujme na hladině významnosti</em> 5%. Hody mincí můžeme reprezentovat jako Bernoulliho náhodné veličiny:</p>

<div class="facsimile" style="width:13.353em" data-crop="139,684,564,1121,659" data-label-masks=""><img src="assets/sazba/p139-684-564.webp" loading="lazy" width="437" height="95" alt=""><span class="transcript">( 1 v i-tém hodu hlava 0 v i-tém hodu orel. Xi =</span></div>

<p>Víme, že pak</p>

<div class="facsimile" style="width:17.325em" data-crop="139,621,715,1188,774" data-label-masks=""><img src="assets/sazba/p139-621-715.webp" loading="lazy" width="567" height="59" alt=""><span class="transcript">µ = E Xi = p, σ2 = var Xi = p(1 −p).</span></div>

<p>Pravděpodobnost <em>p</em>, že padne hlava je střední hodnotou rozdělení. Odhadneme ji výběrovým průmě&shy;rem:</p>

<div class="facsimile" style="width:10.603em" data-crop="139,731,897,1078,1003" data-label-masks=""><img src="assets/sazba/p139-731-897.webp" loading="lazy" width="347" height="106" alt=""><span class="transcript">n X Xi = 4 20 = 1 5. ˆpn = 1 n i=1</span></div>

<p>Rozptyl pak můžeme odhadnout jako</p>

<div class="facsimile" style="width:34.131em" data-crop="139,235,1087,1352,1262" data-label-masks=""><img src="assets/sazba/p139-235-1087.webp" loading="lazy" width="1117" height="175" alt=""><span class="transcript">n X (Xi −¯Xn)2 = n n −1 ˆpn(1 −ˆpn) = 20 19 · 1 5 · 4 5 .= 0.168. n = 1 n −1 s2 i=1 Za cenu určité ztráty přesnosti lze použít i odhad ˆσ2 n = ˆpn(1 −ˆpn) jako minule.</span></div>

</div>

<h3 class="topic-heading"><strong>Testování hypotéz založené na CLV</strong></h3>

<div class="admonition example"><p class="admonition-title">Příklad 9.2 <span class="statement-name">(– test vyváženosti mince, pokračování)<strong>.</strong></span></p>

<p>Testujeme <em>H</em><sub>0</sub> :<em> p</em> = 0<em>.</em>5 proti <em>H</em><sub><em>A</em></sub> :<em> p</em≯ = 0<em>.</em>5 na hladině významnosti 5%. Přibližný 95% oboustranný interval spolehlivosti sestavíme jako</p>

<div class="facsimile" style="width:22.153em" data-crop="139,542,1552,1267,1793" data-label-masks=""><img src="assets/sazba/p139-542-1552.webp" loading="lazy" width="725" height="241" alt=""><span class="transcript">sn √n , ¯Xn + tα/2,n−1 sn √n   ¯Xn −tα/2,n−1 (L, U) = 1 5 −2.093 √ 5 + 2.093 √   ! 0.168 √ 0.168 √ 20 , 1 = 20 = (0.008, 0.392) .</span></div>

<p>Testovaná hodnota<em> p</em><sub>0</sub> = 0<em>.</em>5 v intervalu neleží, takže můžeme hypotézu vyváženosti na hladině významnosti 5 % zamítnout ve prospěch alternativy, že je pravděpodobnost, že padne hlava, významně odlišná od 0<em>.</em>5.</p>

</div>

## 9.5 Kritické obory a testové statistiky {#subsection-9-5}

<p>Následující část týkající se testových statistik není potřeba znát ke zkoušce, jsou ovšem po&shy;třeba pro vyřešení domácího úkolu. Tento přístup bude využíván v navazujícím předmětu MI-SPI a případně i v dalších pokročilých kurzech. Hodí se též pro řešení konkrétních pro&shy;blémů z praxe, kdy je potřeba statistického vyhodnocení dat.</p>

<a class="source-page" id="strana-140" href="assets/BI-PST-Textbook.pdf#page=140">Strana 140</a>

<h3 class="topic-heading"><strong>Testování hypotéz pomocí testových statistik</strong></h3>

<p>Pro testování můžeme využít alternativní přístup, založený na porovnávání testované hod&shy;noty s jejím bodovým odhadem. Například když pozorujeme náhodný výběr z normálního rozdělení N(<em>µ, σ</em><sup>2</sup>), mohli bychom zamítnout hypotézu <em>H</em><sub>0</sub> : <em>µ</em> = <em>µ</em><sub>0</sub>, pokud by se výběrový průměr <sup>¯</sup><em>X</em><sub><em>n</em></sub> a testovaná hodnota <em>µ</em><sub>0</sub> významně lišily. Jaký rozdíl je ale dostatečný pro zamít&shy;nutí? Víme, že když platí <em>H</em><sub>0</sub> a rozptyl <em>σ</em><sup>2</sup> je známý, platí</p>

<div class="facsimile" style="width:10.267em" data-crop="140,738,589,1074,687" data-label-masks=""><img src="assets/sazba/p140-738-589.webp" loading="lazy" width="336" height="98" alt=""><span class="transcript">¯Xn −µ0 √n ∼N(0, 1). σ</span></div>

<p>Tedy s vysokou pravděpodobností 1 − <em>α</em> by měla standardizovaná vzdálenost výběrového průměru a testované hodnoty být uvnitř mezí daných kritickými hodnotami N(0<em>,</em> 1). Tedy bychom mohli zamítnout <em>H</em><sub>0</sub> :<em> µ</em> =<em> µ</em><sub>0</sub> ve prospěch <em>H</em><sub><em>A</em></sub> :<em> µ</em≯ =<em> µ</em><sub>0</sub>, pokud</p>

<div class="facsimile" style="width:9.747em" data-crop="140,745,818,1064,934" data-label-masks=""><img src="assets/sazba/p140-745-818.webp" loading="lazy" width="319" height="116" alt=""><span class="transcript">¯Xn −µ0   &gt; zα/2. √n σ</span></div>

<div class="facsimile" style="width:40.853em" data-crop="140,235,958,1572,1225" data-label-masks=""><img src="assets/sazba/p140-235-958.webp" loading="lazy" width="1337" height="267" alt=""><span class="transcript">Testy o parametrech normálního rozdělení Nechť X1, . . . , Xn je náhodný výběr z N(µ, σ2). Testujme H0 : µ = µ0 proti alternativě HA : µ̸ = µ0 na hladině významnosti α: Je-li rozptyl σ2 známý, můžeme zkonstruovat testovou statistiku T = T(X1, . . . , Xn) jako ¯Xn −µ0 √n. T = σ</span></div>

<p>Hypotézu <em>H</em><sub>0</sub> zamítneme ve prospěch <em>H</em><sub><em>A</em></sub>, pokud testová statistika leží v <em>kritickém oboru</em>:</p>

<div class="facsimile" style="width:10.542em" data-crop="140,732,1283,1077,1334" data-label-masks=""><img src="assets/sazba/p140-732-1283.webp" loading="lazy" width="345" height="51" alt=""><span class="transcript">Wα = {T : |T| &gt; zα/2}.</span></div>

<p>Hypotézu<em> H</em><sub>0</sub> tedy zamítáme, pokud<em> T</em> ∈ <em>W</em><sub><em>α</em></sub>, tedy pokud |<em>T</em>| je vysoká a <sup>¯</sup><em>X</em><sub><em>n</em></sub> je daleko od <em>µ</em><sub>0</sub>. Alternativně, <em>H</em><sub>0</sub> <em>nezamítáme</em>, pokud platí:</p>

<div class="facsimile" style="width:14.636em" data-crop="140,665,1438,1144,1536" data-label-masks=""><img src="assets/sazba/p140-665-1438.webp" loading="lazy" width="479" height="98" alt=""><span class="transcript">¯Xn −µ0 !   √n &lt; zα/2 −zα/2 &lt; . σ</span></div>

<p>Úpravou nerovností a osamostatněním <em>µ</em><sub>0</sub> získáme oboustranný konfidenční interval pro <em>µ</em> o spolehlivosti 1 − <em>α</em>. Oba přístupy jsou zde tedy ekvivalentní.</p>

<h3 class="topic-heading"><strong>Testování hypotéz pomocí testových statistik</strong></h3>

<p>Přístup založený na konstrukci<em> testové statistiky T</em> a příslušném<em> kritickém oboru testu W</em><sub><em>α</em></sub> lze shrnout následovně: Průběh testu:</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> Zvolíme hladinu významnosti <em>α</em>.</li>
<li><span class="item-marker" aria-hidden="true">•</span> Napozorujeme realizace náhodného výběru.</li>
<li><span class="item-marker" aria-hidden="true">•</span> Spočteme testovou statistiku <em>T</em>.</li>
<li><span class="item-marker" aria-hidden="true">•</span> Nalezneme příslušný kritický obor <em>W</em><sub><em>α</em></sub>, založený na odlehlých částech rozdělení testové statistiky <em>T</em>.</li>
<li><span class="item-marker" aria-hidden="true">•</span> Zamítneme <em>H</em><sub>0</sub>, pokud <em>T</em> ∈ <em>W</em><sub><em>α</em></sub></li>
</ul>

<div class="facsimile" style="width:26.797em" data-crop="140,235,2200,1112,2253" data-label-masks=""><img src="assets/sazba/p140-235-2200.webp" loading="lazy" width="877" height="53" alt=""><span class="transcript">✓Kritický obor se dá často převést na interval spolehlivosti.</span></div>

<a class="source-page" id="strana-141" href="assets/BI-PST-Textbook.pdf#page=141">Strana 141</a>

<h3 class="topic-heading"><strong>Testy o parametrech normálního rozdělení</strong></h3>

<p>Nechť <em>X</em><sub>1</sub><em>, . . . , X</em><sub><em>n</em></sub> je náhodný výběr z N(<em>µ, σ</em><sup>2</sup>). Testy o střední hodnotě na hladině významnosti <em>α</em>:</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> Testová statisika a kritické obory při <em>známém</em> rozptylu <em>σ</em><sup>2</sup>:</li>
</ul>

<div class="facsimile" style="width:27.042em" data-crop="141,503,608,1388,788" data-label-masks=""><img src="assets/sazba/p141-503-608.webp" loading="lazy" width="885" height="180" alt=""><span class="transcript">H0 HA testová statistika T kritický obor Wα µ = µ0 µ̸ = µ0 |T| &gt; zα/2 µ ≤µ0 µ &gt; µ0 T &gt; zα µ ≥µ0 µ &lt; µ0 T &lt; −zα ¯Xn −µ0 √n T = σ</span></div>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> Testová statisika a kritické obory při <em>neznámém</em> rozptylu <em>σ</em><sup>2</sup>:</li>
</ul>

<div class="facsimile" style="width:27.042em" data-crop="141,503,950,1388,1131" data-label-masks=""><img src="assets/sazba/p141-503-950.webp" loading="lazy" width="885" height="181" alt=""><span class="transcript">H0 HA testová statistika T kritický obor Wα µ = µ0 µ̸ = µ0 |T| &gt; tα/2,n−1 µ ≤µ0 µ &gt; µ0 T &gt; tα,n−1 µ ≥µ0 µ &lt; µ0 T &lt; −tα,n−1 ¯Xn −µ0 √n T = sn</span></div>

<p>Testy o rozptylu na hladině významnosti <em>α</em>:</p>

<div class="facsimile" style="width:32.725em" data-crop="141,369,1251,1440,1437" data-label-masks=""><img src="assets/sazba/p141-369-1251.webp" loading="lazy" width="1071" height="186" alt=""><span class="transcript">H0 HA test. statistika T kritický obor Wα σ2 = σ2 0 σ2̸ = σ2 T &gt; χ2 α/2,n−1 ∨T &lt; χ2 0 T = (n −1)s2 1−α/2,n−1 σ2 ≤σ2 0 σ2 &gt; σ2 n σ2 0 T &gt; χ2 α,n−1 σ2 ≥σ2 0 σ2 &lt; σ2 0 T &lt; χ2 0 1−α,n−1</span></div>

<h3 class="topic-heading"><strong>Testování pomocí testových statistik – příklad</strong></h3>

<div class="admonition example"><p class="admonition-title">Příklad 9.3</p>

<div class="facsimile" style="width:40.914em" data-crop="141,235,1558,1574,1856" data-label-masks="8,3,129,35 129,3,145,35 145,3,193,35"><img src="assets/sazba/p141-235-1558.webp" loading="lazy" width="1339" height="298" alt=""><span class="transcript">(– váha kaprů). Na základě dat o vylovených kaprech z minula chceme na hladině významnosti 5% otestovat pomocí testové statistiky, jestli je střední váha kaprů 4.7 kg, nebo jestli je významně nižší. Prozkoumáme, zda je vzdálenost testované hodnoty µ0 = 4.7 kg a výběrového průměru ¯Xn = 4.565 kg příliš vysoká, než aby mohla platit nulová hypotéza H0 : µ = 4.7 kg. Testujeme hypotézu o střední hodnotě při neznámém rozptylu, testová statistika tak má tvar ¯Xn −µ0 √ √n = 4.565 −4.7 √ 10 = −2.308. T = sn 0.0342</span></div>

<p>Testujeme proti jednostranné alternativě typu“menší než” na hladině <em>α</em> = 5%, takže zkoumáme, zda je testová statisika menší než kritická hodnota −<em>t</em><sub><em>α,n</em></sub><sub>−</sub><sub>1</sub>. Zde</p>

<div class="facsimile" style="width:13.597em" data-crop="141,682,1995,1127,2040" data-label-masks=""><img src="assets/sazba/p141-682-1995.webp" loading="lazy" width="445" height="45" alt=""><span class="transcript">T = −2.308 &lt; −1.833 = −t0.05,9,</span></div>

<p>takže na hladině významnosti 5% nulovou hypotézu zamítneme ve prospěch alternativy, že je skutečná střední váha kaprů významně nižší než 4.7 kg. Na hladině <em>α</em> = 1% bychom ale už nulovou hypotézu nezamítli, protože</p>

<div class="facsimile" style="width:13.597em" data-crop="141,682,2209,1127,2254" data-label-masks=""><img src="assets/sazba/p141-682-2209.webp" loading="lazy" width="445" height="45" alt=""><span class="transcript">T = −2.308 &gt; −2.821 = −t0.01,9.</span></div>

</div>

<a class="source-page" id="strana-142" href="assets/BI-PST-Textbook.pdf#page=142">Strana 142</a>

<h3 class="topic-heading"><strong>Testování hypotéz – p-hodnota</strong></h3>

<p>V literatuře a mnoha statistických programech se vyskytuje pojem <em>p-hodnota</em>. Nulovou hypotézu nelze na základě naměřených dat zamítnout na každé hladině význam&shy;nosti <em>α</em>. <em>Minimální hladina významnosti</em>, na které lze hypotézu <em>H</em><sub>0</sub> při dané realizaci náhod&shy;ného výběru zamítnout, se nazývá <em>p-hodnota</em>. p-hodnota tak záleží na realizaci náhodného výběru. Význam p-hodnoty:</p>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> Mnoho statistických programů dává jako výstup testování hypotéz pouze p-hodnotu.</li>
<li><span class="item-marker" aria-hidden="true">•</span> Je-li p-hodnota menší než naše požadovaná hladina významnosti <em>α</em>, zamítáme <em>H</em><sub>0</sub>.</li>
<li><span class="item-marker" aria-hidden="true">•</span> Velikost p-hodnoty nám říká, jak silné je zamítnutí <em>H</em><sub>0</sub>, nebo jak slabé je nezamítnutí.</li>
<li><span class="item-marker" aria-hidden="true">•</span> Čím je p-hodnota menší, tím významnější je zamítnutí <em>H</em><sub>0</sub>.</li>
</ul>

## 9.6 Dvouvýběrové a párové problémy {#subsection-9-6}

<h3 class="topic-heading"><strong>Párový t-test</strong></h3>

<div class="facsimile" style="width:40.944em" data-crop="142,235,1100,1575,1517" data-label-masks=""><img src="assets/sazba/p142-235-1100.webp" loading="lazy" width="1340" height="417" alt=""><span class="transcript">Pozorujme náhodný výběr párů (X1, Y1), ..., (Xn, Yn). Veličiny uvnitř párů mohou být závislé, ale páry navzájem považujeme za nezávislé. Chceme porovnat veličiny tvořící páry. Tato situace může nastat, když například sledujeme hodnotu určitého ukazatele u stejných pacientů před a po klinické proceduře. Chceme určit, zda ukazatel zůstal stejný, nebo jestli se vlivem procedury významně zvýšil či snížil. Předpokládáme, že jsou všechny veličiny normálně rozdělené s Xi ∼N(µ1, σ2 1) a Yi ∼N(µ2, σ2 2). Chceme testovat hypotézu H0 : µ1 = µ2. Vezmeme-li Zi = Yi −Xi, výsledné veličiny budou mít také normální rozdělení, tentokrát se střední hodnotou µdiff = µ2 −µ1. Test shody středních hodnot párových dat tak můžeme ekvivalentně převést na jednovýběrový test hypotézy o střední hodnotě rozdílů Zi, tedy H0 : µdiff = 0.</span></div>

<h3 class="topic-heading"><strong>Párový t-test – příklad</strong></h3>

<div class="admonition example"><p class="admonition-title">Příklad 9.4 <span class="statement-name">(– porovnání výšky otců a synů)<strong>.</strong></span></p>

<p>Chceme prověřit, zde výška populace roste z ge&shy;nerace na generaci. Pozorovali jsme pět dvojic otců a jejich synů, nyní dospělých. Naměřili jsme jejich výšky v centimetrech jako:</p>

<div class="facsimile" style="width:24.658em" data-crop="142,501,1779,1308,1904" data-label-masks=""><img src="assets/sazba/p142-501-1779.webp" loading="lazy" width="807" height="125" alt=""><span class="transcript">výška otce Xi 172 176 180 184 186 výška syna Yi 178 188 177 192 193 rozdíl Zi = Yi −Xi 6 12 -3 8 7</span></div>

<p>Testujeme, jestli jsou střední hodnoty výšky otců a synů stejné, proti alternativě, že synové jsou významně vyšší. Volíme <em>α</em> = 5%. Horní jednostranný 95% konfidenční interval pro střední hodnotu <em>µ</em><sub>diff</sub> rozdílů <em>Z</em><sub><em>i</em></sub> je</p>

<div class="facsimile" style="width:28.325em" data-crop="142,441,2062,1368,2149" data-label-masks=""><img src="assets/sazba/p142-441-2062.webp" loading="lazy" width="927" height="87" alt=""><span class="transcript">   5 , +∞  sZ √n , +∞ 6 −2.132 · 5.52 √ .= .= (0.735, +∞). ¯Zn −tα,n−1</span></div>

<p>Testovaná hodnota<em> µ</em><sub>diff</sub> = 0 v intervalu neleží, můžeme tedy shodu zamítnout ve prospěch alternativy, že synové jsou významně vyšší, než jejich otcové.</p>

</div>

<a class="source-page" id="strana-143" href="assets/BI-PST-Textbook.pdf#page=143">Strana 143</a>

<h3 class="topic-heading"><strong>Párový t-test – příklad</strong></h3>

<div class="admonition example"><p class="admonition-title">Příklad 9.4 <span class="statement-name">(– porovnání výšky otců a synů, pokračování)<strong>.</strong></span></p>

<p>Testovou statistiku, p-hodnotu a konfidenční interval můžeme v R získat voláním funkce t.test s příslušnými parametry:</p>

<p>&gt; t.test(height_son,height_father,paired=T,alternative=&quot;greater&quot;)</p>

<p>Paired t-test</p>

<div class="facsimile" style="width:32.144em" data-crop="143,235,630,1287,924" data-label-masks=""><img src="assets/sazba/p143-235-630.webp" loading="lazy" width="1052" height="294" alt=""><span class="transcript">data: height_son and height_father t = 2.4293, df = 4, p-value = 0.03602 alternative hypothesis: true difference in means is greater than 0 95 percent confidence interval: 0.7347268 Inf sample estimates: mean of the differences 6</span></div>

<p>p-hodnota je nižší než <em>α</em> = 5%, takže shodu výšek můžeme na hladině významnosti 5% zamítnout ve prospěch alternativy. Stejný výsledek nám dá porovnání testové statistiky <em>T</em> = 2<em>.</em>4293 s kritickou hodnotou <em>t</em><sub>0</sub><sub><em>.</em></sub><sub>05</sub><sub><em>,</em></sub><sub>4</sub> = 2<em>.</em>132<em>.</em></p>

</div>

<h3 class="topic-heading"><strong>Dvouvýběrový t-test</strong></h3>

<div class="facsimile" style="width:40.944em" data-crop="143,235,1141,1575,1640" data-label-masks=""><img src="assets/sazba/p143-235-1141.webp" loading="lazy" width="1340" height="499" alt=""><span class="transcript">Chceme porovnat náhodný výběr X1, ..., Xn1 se druhým nezávislým výběrem Y1, ..., Yn2. Taková situace může nastat, když například sledujeme hodnotu určitého ukazatele u dvou ne- závislých skupin pacientů, kde každá skupina podstupuje jiný druh léčby. Chceme zjistit, jestli je hodnota ukazatele stejná pro obě skupiny, nebo jestli se významně liší. Předpokládejme, že jsou všechny veličiny nezávislé, normálně rozdělené s Xi ∼N(µ1, σ2 1) a Yi ∼N(µ2, σ2 2). Chceme testovat H0 : µ1 = µ2. Dá se ukázat (viz literatura), že za platnosti H0 má statistika ¯Xn1 −¯Yn2 T = s• Studentovo t-rozdělení. Výběrová směrodatná odchylka s• a počet stupňů volnosti závisí na tom, zda mají oba výběry shodný rozptyl (σ2 1 = σ2 2), nebo ne. Test pak můžeme provést porovnáním testové statistiky T s příslušnými kritickými hodnotami t-rozdělení.</span></div>

<div class="facsimile" style="width:41.097em" data-crop="143,235,1683,1580,2195" data-label-masks=""><img src="assets/sazba/p143-235-1683.webp" loading="lazy" width="1345" height="512" alt=""><span class="transcript">Dvouvýběrové testy – normální rozdělení Nechť X1, . . . , Xn1 je náhodný výběr z N(µ1, σ2 1) a Y1, . . . , Yn2 je náhodný výběr z N(µ2, σ2 2). Testy o shodě středních hodnot pro σ2 1 = σ2 2: H0 HA testová statistika T kritický obor Wα µ1 = µ2 µ1̸ = µ2 |T| &gt; tα/2,n1+n2−2 µ1 ≤µ2 µ1 &gt; µ2 T &gt; tα,n1+n2−2 µ1 ≥µ2 µ1 &lt; µ2 T &lt; −tα,n1+n2−2 r n1n2 ¯Xn1 −¯Yn2 T = s12 n1 + n2 s (n1 −1)s2 X + (n2 −1)s2 Y n1 + n2 −2 • Kde s12 = • s2 X a s2 Y jsou výběrové rozptyly X1, ..., Xn1 a Y1, ..., Yn2,</span></div>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> <em>t</em><sub><em>α,n</em></sub><sub>1</sub><sub>+</sub><sub><em>n</em></sub><sub>2</sub><sub>−</sub><sub>2</sub> je kritická hodnota Studentova <em>t</em>-rozdělení s <em>n</em><sub>1</sub><sub> +</sub><em> n</em><sub>2</sub><sub> −</sub> 2 stupni volnosti.</li>
</ul>

<a class="source-page" id="strana-144" href="assets/BI-PST-Textbook.pdf#page=144">Strana 144</a>

<div class="facsimile" style="width:41.097em" data-crop="144,235,341,1580,936" data-label-masks=""><img src="assets/sazba/p144-235-341.webp" loading="lazy" width="1345" height="595" alt=""><span class="transcript">Dvouvýběrové testy – normální rozdělení 1) a Y1, . . . , Yn2 je náhodný výběr z N(µ2, σ2 2). Testy o shodě středních hodnot pro σ2 Nechť X1, . . . , Xn1 je náhodný výběr z N(µ1, σ2 1̸ = σ2 2: H0 HA testová statistika T kritický obor Wα µ1 = µ2 µ1̸ = µ2 |T| &gt; tα/2,nd µ1 ≤µ2 µ1 &gt; µ2 T &gt; tα,nd µ1 ≥µ2 µ1 &lt; µ2 T &lt; −tα,nd ¯Xn1 −¯Yn2 T = sd s + s2 s2 Y n2 X n1 • Kde sd = , • nd = s4 d 2 2   s2 s2 1 n1−1 + 1 n2−1 X n1 Y n2</span></div>

<h3 class="topic-heading"><strong>Dvouvýběrový t-test – příklad</strong></h3>

<div class="admonition example"><p class="admonition-title">Příklad 9.5 <span class="statement-name">(– porovnání výšky mezi zeměmi)<strong>.</strong></span></p>

<p>Chceme zjistit, jestli je střední výška mužů v České republice a v Norsku stejná, nebo zda se významně liší. Změřili jsme pět Čechů a šest Norů a získali jsme jejich výšky v centimetrech:</p>

<div class="facsimile" style="width:40.944em" data-crop="144,235,1174,1575,1470" data-label-masks=""><img src="assets/sazba/p144-235-1174.webp" loading="lazy" width="1340" height="296" alt=""><span class="transcript">výška CZE Xi 169 178 179 186 191 výška NOR Yi 175 182 183 189 191 192 Testujeme, zda jsou střední hodnoty výšek mezi výběry shodné, proti alternativě, že se nerovnají, na hladině významnosti α = 5%. Uvažujme shodný rozptyl výběrů. Testovou statistiku můžeme sestrojit jako r n1n2 ¯Xn1 −¯Yn2 = −1.0545. T = s12 n1 + n2</span></div>

<p><em>α/</em>2 kritická hodnota t-rozdělení s<em> n</em><sub>1</sub>+<em>n</em><sub>2</sub>−2 stupni volnosti je<em> t</em><sub><em>α/</em></sub><sub>2</sub><sub><em>,n</em></sub><sub>1</sub><sub>+</sub><sub><em>n</em></sub><sub>2</sub><sub>−</sub><sub>2</sub> =<em> t</em><sub>0</sub><sub><em>.</em></sub><sub>025</sub><sub><em>,</em></sub><sub>9</sub> = 2<em>.</em>262<em>.</em> Protože</p>

<div class="facsimile" style="width:15.125em" data-crop="144,657,1547,1152,1595" data-label-masks=""><img src="assets/sazba/p144-657-1547.webp" loading="lazy" width="495" height="48" alt=""><span class="transcript">1.0545 = |T| &lt; tα/2,n1+n2−2 = 2.262,</span></div>

<p>hypotézu shody nezamítáme. Na základě našich dat nelze prokázat významný rozdíl ve střední výšce mužů mezi oběma zeměmi.</p>

</div>

<h3 class="topic-heading"><strong>Dvouvýběrový t-test – příklad</strong></h3>

<div class="admonition example"><p class="admonition-title">Příklad 9.5 <span class="statement-name">(– porovnání výšky mezi zeměmi, pokračování)<strong>.</strong></span></p>

<p>Testovou statistiku, p-hodnotu a konfidenční interval můžeme v R získat voláním funkce t.test s příslušnými parametry:</p>

<p>&gt; t.test(height_cze,height_nor,paired=F,</p>

<p>alternative=&quot;two.sided&quot;,var.equal=T)</p>

<p>Two Sample t-test</p>

<div class="facsimile" style="width:32.144em" data-crop="144,235,2067,1287,2253" data-label-masks=""><img src="assets/sazba/p144-235-2067.webp" loading="lazy" width="1052" height="186" alt=""><span class="transcript">data: height_cze and height_nor t = -1.0545, df = 9, p-value = 0.3191 alternative hypothesis: true difference in means is not equal to 0 95 percent confidence interval: -14.887283 5.420617</span></div>

<a class="source-page" id="strana-145" href="assets/BI-PST-Textbook.pdf#page=145">Strana 145</a>

<p>sample estimates: mean of x mean of y</p>

<div class="facsimile" style="width:9.106em" data-crop="145,251,412,549,455" data-label-masks=""><img src="assets/sazba/p145-251-412.webp" loading="lazy" width="298" height="43" alt=""><span class="transcript">180.6000 185.3333</span></div>

<p>p-hodnota je vyšší než <em>α</em> = 5%, takže shodu výšek na hladině významnosti 5% nelze zamítnout.</p>

</div>

<div class="facsimile" style="width:41.097em" data-crop="145,235,557,1580,937" data-label-masks=""><img src="assets/sazba/p145-235-557.webp" loading="lazy" width="1345" height="380" alt=""><span class="transcript">Dvouvýběrové testy – normální rozdělení 1) a Y1, . . . , Yn2 je náhodný výběr z N(µ2, σ2 2). Testy o shodě rozptylů – F-test: Nechť X1, . . . , Xn1 je náhodný výběr z N(µ1, σ2 H0 HA testová statistika kritický obor Wα σ2 1 = σ2 2 σ2 1̸ = σ2 2 T = s2 T &lt; F1−α/2,n1−1,n2−1 ∨T &gt; Fα/2,n1−1,n2−1 σ2 1 ≤σ2 2 σ2 1 &gt; σ2 2 T &gt; Fα,n1−1,n2−1 σ2 X s2 1 ≥σ2 2 σ2 1 &lt; σ2 2 T &lt; F1−α,n1−1,n2−1 Y • Kde s2 X je výběrový rozptyl prvního náhodného výběru a s2 Y druhého výběru.</span></div>

<ul class="reading-list" role="list">
<li><span class="item-marker" aria-hidden="true">•</span> <em>F</em><sub><em>α,n</em></sub><sub>1</sub><sub>−</sub><sub>1</sub><sub><em>,n</em></sub><sub>2</sub><sub>−</sub><sub>1</sub> je kritická hodnota <em>Fisherova-Snedecorova F-rozdělení</em> s <em>n</em><sub>1</sub> − 1 a <em>n</em><sub>2</sub> − 1 stupni volnosti.</li>
<li><span class="item-marker" aria-hidden="true">•</span> Důležitá poznámka: F-test je obzvlášť citlivý na splnění předpokladu normality<em> X</em> a <em>Y</em> . Pokud si nejsme jisti, že data pochází z normálního rozdělení, je potřeba použít jiný test nebo použít variantu t-testu pro různé rozptyly.</li>
</ul>

<h3 class="topic-heading"><strong>Test shody rozptylů – příklad</strong></h3>

<div class="admonition example"><p class="admonition-title">Příklad 9.6 <span class="statement-name">(– porovnání výšky mezi zeměmi – shoda rozptylů)<strong>.</strong></span></p>

<p>Abychom věděli, jakou variantu dvouvýběrového t-testu máme použít, chceme otestovat, zda mají výšky v obou zemích shodný rozptyl. To provedeme voláním funkce var.test:</p>

<p>&gt; var.test(height_cze,height_nor)</p>

<p>F test to compare two variances</p>

<div class="facsimile" style="width:31.656em" data-crop="145,235,1562,1271,1856" data-label-masks=""><img src="assets/sazba/p145-235-1562.webp" loading="lazy" width="1036" height="294" alt=""><span class="transcript">data: height_cze and height_nor F = 1.6477, num df = 4, denom df = 5, p-value = 0.5919 alternative hypothesis: true ratio of variances is not equal to 1 95 percent confidence interval: 0.2230213 15.4294289 sample estimates: ratio of variances 1.647656</span></div>

<p>p-hodnota je vyšší než <em>α</em> = 5%, takže shodu rozptylů výšek na hladině významnosti 5% nezamítáme.</p>

</div>
