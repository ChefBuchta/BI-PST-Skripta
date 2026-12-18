# BI-PST – Pravděpodobnost a statistika

Webová podoba skript pro zimní semestr 2026/2027. Podkladem je soubor `BI-PST-Textbook.pdf` o 156 stranách. Autory skript jsou Rudolf B. Blažek, Pavel Hrabák, Jitka Hrabáková, Petr Novák a Daniel Vašata.

## Spuštění

V kořeni projektu spusť v PowerShellu následující příkazy. První dva připraví prostředí při prvním spuštění.

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\python -m mkdocs serve
```

Čtečku otevři na [localhostu na portu 8000](http://127.0.0.1:8000/). V levém menu rozbal kapitolu a vyber podkapitolu, například **3.2 Diskrétní náhodné veličiny**. Mezi podkapitolami můžeš přecházet také šipkami v zápatí. Číslo strany ve výkladu otevírá totéž místo v původním PDF.

Statický web pro běžný webový server sestavíš příkazem `.\.venv\Scripts\python -m mkdocs build --strict`. Výstup najdeš ve složce `site`.

## Podklady a vzhled

Zkouškové termíny mají vlastní přehled v `docs/zkousky/index.md`. Pro další termín přidej do stejné složky stránku se zadáním, odkaž na ni z přehledu a připiš ji do části Zkoušky v `mkdocs.yml`. Postup každé úlohy patří pod `??? proof "Řešení"` s odsazením čtyř mezer.

V zadání piš každou větu na nový řádek (uvnitř odstavce použij `<br>`). Každou označenou podúlohu začni samostatným odstavcem.

Každou větu řešení piš jako samostatnou odrážku. Zápis Ω, dosazení a výsledek dej na vlastní řádky.

Pořadí kapitol, číslování i znění vycházejí z dodaného PDF. Referencí pro navigaci, typografii a vzhled studijních bloků je [AG1](https://github.com/truepeak78/ag1).

Definice mají zelené zvýraznění, příklady žluté a věty modré. Důkaz se otevírá kliknutím na jeho modré záhlaví nebo klávesou Enter.

## Kontrola předlohy

Zdrojové kapitoly v Markdownu i jejich ilustrace jsou uložené v `docs`. PyMuPDF čte text, souřadnice a kresby PDF. Pillow ukládá složité vzorce, grafy a tabulky jako bezeztrátové výřezy. U těchto míst se zachovává původní sazba, textová vrstva slouží pro hledání. Tištěná záhlaví, zápatí a tečkovaná vodítka obsahu nahrazuje navigace.

Převod a kontrolu proti samostatnému vstupnímu souboru můžeš zopakovat od začátku.

```powershell
.\.venv\Scripts\python tools/textbook.py
.\.venv\Scripts\python -m mkdocs build --strict
.\.venv\Scripts\python tools/verify.py --pdf "$env:USERPROFILE\Downloads\BI-PST-Textbook.pdf"
```

Otisk SHA-256 dodané verze je `f2d95f7902e5bdfdc368f5b3e2c9cb036e53f5f2e1f0b6284c69921f80ed0d4a`. Rozsah kontrol a výsledky popisuje [protokol ověření](OVERENI.md).
