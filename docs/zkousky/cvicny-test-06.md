# Cvičný test 6

**6 úloh · 60 bodů**

U spojitého rozdělení označuje qₚ kvantil, pro který platí P(X ≤ qₚ) = p.

## 1. Příjezd ke kyvadlovému spoji

V každém dvacetiminutovém cyklu odjíždí vůz v minutě 0 a v minutě 6.<br>
Cestující přichází v rovnoměrně rozděleném okamžiku cyklu.

**(a) 5 bodů.** Jaká je pravděpodobnost, že bude čekat nejvýše čtyři minuty?

**(b) 5 bodů.** Pokud víme, že čekal déle než čtyři minuty, jaká je pravděpodobnost, že přišel v delší mezeře?

??? proof "Řešení"
    **(a)**

    - V první mezeře délky 6 vyhovují poslední čtyři minuty před odjezdem v minutě 6.
    - V druhé mezeře délky 14 opět vyhovují poslední čtyři minuty před dalším cyklem.
    - Pravděpodobnost je poměr délek **8/20 = 0,4**.

    **(b)**

    - Při čekání nad čtyři minuty zůstávají přípustné úseky délky 6 − 4 = 2 a 14 − 4 = 10.
    - Podmíněním omezíme jmenovatel na jejich celkovou délku, takže delší mezera má podíl **10/12 = 5/6**.

    [Výklad ve skriptech · 1.1](../oddil-1-1.md)

## 2. Rezervovaná kapacita

Počet zájemců N o prohlídku je 1, 2, 3 nebo 4 s pravděpodobnostmi postupně 0,1, 0,2, 0,4 a 0,3.<br>
Organizátor nabízí právě tři místa.

**(a) 5 bodů.** Najděte očekávaný počet obsazených míst.

**(b) 5 bodů.** Jaká je nejmenší celočíselná kapacita, při níž lze přijmout všechny zájemce s pravděpodobností alespoň 0,8?

??? proof "Řešení"
    **(a)**

    - Obsazenost je X = min(N,3), takže pro tři i čtyři zájemce obsadíme tři místa.
    - Rozdělení X přiřazuje hodnotám 1, 2, 3 pravděpodobnosti 0,1, 0,2, 0,7.
    - E(X) = 0,1 + 0,4 + 2,1 = **2,6 místa**.

    **(b)**

    - Pro kapacitu k potřebujeme P(N ≤ k) ≥ 0,8.
    - Tři místa stačí s pravděpodobností 0,7, čtyři s pravděpodobností 1.
    - Potřebná kapacita je **4 místa**.

    [Výklad ve skriptech · 3.6](../oddil-3-6.md)

## 3. Výběr ze tří přihrádek

V krabici jsou dva červené, tři modré a jeden zelený žeton.<br>
Rovnoměrně vybereme dva různé žetony a označíme X počet červených a Y počet modrých ve výběru.

**(a) 5 bodů.** Určete P(X = 1, Y = 1) a P(X = 1).

**(b) 5 bodů.** Určete E(Y | X = 1) a srovnejte ji s E(Y).

??? proof "Řešení"
    **(a)**

    - Z celkem C(6,2) = 15 dvojic má 2 · 3 dvojic jednu červenou a jednu modrou, takže společná pravděpodobnost je **6/15**.
    - Pro právě jednu červenou může být druhý žeton kterýkoli ze čtyř nečervených, tedy P(X = 1) = **8/15**.

    **(b)**

    - Při jedné červené je zbylý žeton modrý s pravděpodobností 3/4, jinak je zelený, takže **E(Y | X = 1) = 3/4**.
    - Bez podmínky má na každé ze dvou pozic modrý žeton pravděpodobnost 3/6, proto **E(Y) = 1**.
    - Rozdíl podmíněného a nepodmíněného průměru zde také prokazuje závislost.

    [Výklad ve skriptech · 4.1](../oddil-4-1.md)

## 4. Fronta u výdejního okénka

Osm nezávisle vybraných zákazníků čekalo 1, 2, 2, 3, 4, 6, 6 a 8 minut.<br>
Označte Fₙ empirickou distribuční funkci čekací doby.

**(a) 4 body.** Určete Fₙ(2), Fₙ(6) a podíl zákazníků s čekáním v intervalu (2,6].

**(b) 3 body.** Najděte nejmenší čas t, pro který Fₙ(t) ≥ 0,75.

**(c) 3 body.** Vypočtěte výběrový průměr a opravený výběrový rozptyl.

??? proof "Řešení"
    **(a)**

    - Empirická distribuční funkce přiřazuje hranici podíl pozorování, která jí jsou rovna nebo leží pod ní.
    - Nejvýše dvě minuty čekali tři zákazníci a nejvýše šest minut sedm zákazníků, proto **Fₙ(2) = 3/8** a **Fₙ(6) = 7/8**.
    - Rozdíl Fₙ(6) − Fₙ(2) = **4/8 = 1/2** zahrnuje obě šestky a vynechává obě dvojky.

    **(b)**

    - Potřebujeme pokrýt alespoň 0,75 · 8 = 6 pozorování, takže v seřazeném souboru vezmeme šestou hodnotu.
    - Při čtyřech minutách je podíl teprve 5/8 a při šesti už 7/8, proto je odpověď **6 minut**.

    **(c)**

    - Součet hodnot je 32, takže **x̄ = 32/8 = 4 minuty**.
    - Součet čtverců odchylek od čtyř je 9 + 4 + 4 + 1 + 0 + 4 + 4 + 16 = 42.
    - Opravený výběrový rozptyl dělí tento součet počtem stupňů volnosti n − 1, takže **s² = 42/7 = 6 min²**.

    [Výklad ve skriptech · Empirická distribuční funkce](../oddil-6-3.md)

## 5. Srovnání dvou způsobů odečtu

U osmi nezávisle vybraných nádob odečteme objem oběma metodami.<br>
Rozdíly A − B považujeme za normálně rozdělené; jejich průměr je 0,6 ml a opravená směrodatná odchylka 1,2 ml.<br>
Pro Studentovo rozdělení se sedmi stupni volnosti použijte q₀,₉₇₅ = 2,365.

**(a) 5 bodů.** Sestrojte oboustranný 95% interval pro střední rozdíl.

**(b) 5 bodů.** Otestujte pomocí intervalu na hladině 5 %, zda mají metody rozdílné střední odečty, a interpretujte závěr.

??? proof "Řešení"
    **(a)**

    - Oba odečty téže nádoby patří do páru, proto analyzujeme osm rozdílů.
    - Směrodatná chyba je 1,2/√8 ≈ 0,4243 ml.
    - Interval je 0,6 ± 2,365 · 0,4243 ≈ **(−0,403; 1,603) ml**.

    **(b)**

    - Pro oboustrannou alternativu μᴅ ≠ 0 testujeme H₀: μᴅ = 0.
    - Nula v intervalu leží, proto **H₀ nezamítáme**.
    - Interval připouští i rozdíly přes 1 ml, takže z výsledku nelze vyvodit přesnou shodu metod.

    [Výklad ve skriptech · 9.6](../oddil-9-6.md)

## 6. Úspěšnost výrobního nastavení

V každé nezávislé sérii opakujeme stejný pokus až do prvního úspěchu.<br>
Pravděpodobnost úspěchu p je stálá a leží v (0,1).<br>
Počty pokusů v pěti sériích byly 1, 3, 2, 1 a 3.

**(a) 5 bodů.** Sestavte věrohodnost a odvoďte odhad p.

**(b) 5 bodů.** Jaká je odhadnutá pravděpodobnost, že v příští sérii budou nutné alespoň čtyři pokusy?

??? proof "Řešení"
    **(a)**

    - Každá série přispěje jedním úspěchem a o jeden menším počtem neúspěchů, než kolik měla pokusů.
    - Souhrnně pozorujeme pět úspěchů a pět neúspěchů, takže L(p) = p⁵(1 − p)⁵.
    - Derivace log-věrohodnosti 5/p − 5/(1 − p) mizí při **p̂ = 1/2** a záporná druhá derivace potvrzuje maximum.

    **(b)**

    - Alespoň čtyři pokusy znamenají tři počáteční neúspěchy, čtvrtý výsledek už událost neovlivní.
    - Dosazovací odhad je **(1 − p̂)³ = 1/8**.

    [Výklad ve skriptech · 7.4](../oddil-7-4.md)
