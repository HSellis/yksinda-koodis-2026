
## Pinball

Lennart kinnitab raamile vana pinball-masina rajad. Ta tahab ehitada mehhanismi, mis suunaks mängukuule eri kohtadesse koridoris — otse varaste jalge ette.

Igas hargnemiskohas on lüliti, mis saadab kuuli vasakule või paremale. Pärast kuuli möödumist pöördub lüliti vastassuunda. Nii sõltub iga järgmise kuuli teekond sellest, kuhu eelmised kuulid lülitid jätsid.

Enne mehhanismi käivitamist tahab Lennart selle tööd arvutis kontrollida. Ta sisestab radade ühendused ja lülitite algsuunad ning küsib: **millisesse taskusse jõuaks 10¹⁵-s kuul?**

## Ülesande kirjeldus

Kuulid lastakse pinball-masinasse ükshaaval ülevalt sisse. Masin on kahendpuu: igas **tipus** on lüliti, mis suunab kuuli kas vasakule või paremale. Iga kuul alustab tipust `START` ja liigub allapoole, kuni jõuab **taskusse** (lehte).

Iga lüliti algne suund on antud sisendis. Kui kuul on lülitist mööda läinud, pöördub lüliti vastassuunda. Järgmine kuul, mis sellesse tippu jõuab, läheb seega teisele poole. Ühes tipus vahelduvad suunad: vasak, parem, vasak, parem... (või vastupidi, kui algsuund on parem).

Iga kuul läbib kogu tee taskuni enne, kui järgmine kuul sisse lastakse.

**Mitmendasse taskusse kukub masinasse lastud 10¹⁵-s kuul?**

## Vihje

 Hoia meeles, mitmes sellesse tippu saabuv kuul on otsitav kuul, ja tähista seda järjekorranumbrit tähega `k`. Lüliti suunab paaritu järjekorranumbriga kuulid algsuunda ja paarisarvulised kuulid vastassuunas. Kui otsitav kuul läheb algsuunas, on tema järjekorranumber selles harus `(k + 1) // 2`. Vastassuunas minnes on uus järjekorranumber `k // 2`. Jätka samamoodi, kuni jõuad taskuni.

## Sisendi formaat

Iga rida kirjeldab ühte tippu:

```
NIMI: VASAK PAREM SUUND
```

- `NIMI` on tipu nimi, mis koosneb ühest või mitmest suurtähest (näiteks `A` või `KXQ`). Puu juur on alati `START`.
- `VASAK` ja `PAREM` on vasaku ja parema järglase nimed. Järglane on kas teine tipp või **tasku**. Taskud on tähistatud numbritega ja neil omaette rida ei ole.
- `SUUND` on lüliti algne suund: `<` (vasakule) või `>` (paremale).

Iga tipp ja tasku on täpselt ühe tipu järglane (välja arvatud `START`, mis pole kellegi järglane). Tsükleid ei ole.

Tippe on kuni 1000 (koos `START`-iga).

## Väljundi formaat

Tasku number, kuhu kukub 10¹⁵-s kuul (kuule loetakse alates 1-st).

---

## Näide

**Sisend:**
```
START: A B <
A: C 3 >
B: 5 D <
C: 1 2 <
D: 4 E >
E: 6 7 <
```

Puu kujul:
```
                START <
              /        \
          A >            B <
         /   \          /   \
      C <     3        5     D >
     /   \                  /   \
    1     2                4     E <
                                /   \
                               6     7
```

Esimesed kuulid:

| Kuul | Tee | Tasku |
|------|-----|-------|
| 1 | START → A → 3 | 3 |
| 2 | START → B → 5 | 5 |
| 3 | START → A → C → 1 | 1 |
| 4 | START → B → D → E → 6 | 6 |
| 5 | START → A → 3 | 3 |
| 6 | START → B → 5 | 5 |
| 7 | START → A → C → 2 | 2 |
| 8 | START → B → D → 4 | 4 |

12. kuul kukub taskusse **7**.

**Väljund:**
```
4
```
(10¹⁵-s kuul kukub taskusse 4)
