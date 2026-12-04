
## VI-VII

## Ülesande kirjeldus

Lennart istub endiselt trepil, kui tema noorem sugulane avastab kohvri küljes pagasisildi. Sellest piisab, et üle maja kõlaks: **„SIX SEVEN!”**

Poiss on leidnud endale uue ajaviite. Ta loeb üksteise järel kõigi kohvrite pagasisiltidel olevaid numbreid. Iga kuue kohta otsib ta kõiki sellest tagapool asuvaid seitsmeid ja hüüab iga leitud paari peale uuesti. Numbrid ei pea olema kõrvuti ega isegi sama kohvri sildil. Üks kuus võib moodustada paari mitme seitsmega ja üks seitse mitme kuuega.

Lennart tahab teada, mitu korda see hüüe veel kõlab, enne kui poiss kõik paarid läbi käib. Aita tal kokku lugeda paarid, kus **6 asub enne 7**.

## Sisendi formaat

Üks rida, mis koosneb numbritest 0 kuni 9.

Sisendi pikkus on kuni 200 000 numbrit.

## Väljundi formaat

Väljasta üks täisarv – mitu korda poiss karjub ehk mitu paari (6, 7) leidub jadas nii, et 6 asub enne 7.

## Näide

**Sisend:**
```
6177637
```

**Väljund:**
```
4
```

## Selgitus

Jadas on kaks kuut ja kolm seitset (kohad on nummerdatud alates 0-st):

| Kuus | Talle järgnevad seitsmed | Karjeid |
|:---|:---|---:|
| 6 indeksil 0 | indeksitel 2, 3 ja 6 | 3 |
| 6 indeksil 4 | indeksil 6 | 1 |

Seitse indeksil 2 ja seitse indeksil 3 ei moodusta paari kuuega indeksil 4, sest nad asuvad sellest eespool.

**Kokku:** 3 + 1 = 4 karjet.
