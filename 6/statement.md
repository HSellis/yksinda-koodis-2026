
## Kogused ja päringud

Lennart ärkab harjumatu vaikuse peale. Koridoris pole kohvreid, hoovis pole autot ja keegi ei hüüa, et ta hiljaks jääb. Pere on lennujaama sõitnud. Temata.

Köögis ootab siiski üks hea uudis. Pere on jõuludeks varunud A. Le Coqi alkoholivabu jooke ning sahvririiulile mahub terve joogikaart: Aura mahlad hommikusöögi kõrvale ja limonaad jõulufilmi juurde. Lennart otsustab tänase menüü ise koostada.

Ta uurib pakendeid ja paneb kirja oma lemmikud. Mõnda lemmikjooki soovib ta oma menüüsse rohkem kui ühe paki või pudeli. Mõne puhul selgub aga, et vend on viimase pudeli juba kaasa pakkinud. Lennart pole kindel, kumb teda rohkem solvab: kas see, et vend võttis limonaadi kaasa, või see, et tema jäeti maha.

Aita Lennartil oma joogiplaan varudega kokku viia. Iga soov tähendab üht pakki või pudelit kindlat jooki. Soovid vaadatakse läbi järjest ning täidetud soov vähendab vastavat varu ühe võrra. **Mitu soovi jääb täitmata?**

## Ülesande kirjeldus

Antud on jookide algsed kogused ja seejärel päringute ehk joogisoovide nimekiri. Iga päring küsib üht pakki või pudelit kindlat jooki. Päringud täidetakse järjest:

- kui küsitud jooki on veel alles, väheneb selle kogus ühe võrra;
- kui küsitud jook on otsas (kogus on 0), jääb päring täitmata;
- kui küsitud jooki pole koguste nimekirjas üldse, jääb päring samuti täitmata.

Leia, mitu päringut jäi täitmata.

## Sisendi formaat

Sisend koosneb kahest osast, mille vahel on üks tühi rida.

Esimeses osas on kuni 150 rida, igal real ühe varudes oleva joogi nimi ja kogus kujul `nimi: kogus`. Kogus on täisarv vahemikus 0 kuni 40. Iga jook esineb selles osas täpselt ühe korra.

Teises osas on kuni 20 000 rida, igal real üks päring ehk soovitud joogi nimi. Päringud on samas järjekorras, nagu sisendis on antud.

Joogi nimi koosneb väiketähtedest (pane tähele, et nende seas võivad olla `õ`, `ä`, `ö`, `ü` ja `š`) ning võib sisaldada sidekriipsu ja numbreid, näiteks `aura-õunamahl` või `kelluke2`. Tühikuid ega kooloneid nimes ei ole.

## Väljundi formaat

Väljasta üks täisarv – täitmata jäänud päringute arv ehk mitu joogisoovi jäi täitmata.

## Näide

**Sisend:**
```
aura-õunamahl: 3
limonaad: 1
aura-apelsinimahl: 0

aura-õunamahl
aura-apelsinimahl
limonaad
aura-õunamahl
limonaad
aura-õunamahl
aura-õunamahl
talvelimonaad
```

**Väljund:**
```
4
```

## Selgitus

| Päring | Jook | Kogus enne | Tulemus | Täitmata kokku |
|---:|:---|:---:|:---|---:|
| 1 | aura-õunamahl | 3 | täidetud, alles jääb 2 | 0 |
| 2 | aura-apelsinimahl | 0 | täitmata | 1 |
| 3 | limonaad | 1 | täidetud, alles jääb 0 | 1 |
| 4 | aura-õunamahl | 2 | täidetud, alles jääb 1 | 1 |
| 5 | limonaad | 0 | täitmata | 2 |
| 6 | aura-õunamahl | 1 | täidetud, alles jääb 0 | 2 |
| 7 | aura-õunamahl | 0 | täitmata | 3 |
| 8 | talvelimonaad | – | täitmata, sest talvelimonaadi pole nimekirjas | 4 |

Täitmata jääb **4** päringut.
