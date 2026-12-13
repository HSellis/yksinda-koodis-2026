
## Kiir ja peeglid

Lennart ei kavatse lasta varastel arvata, et maja on tühi. Ta tassib elutuppa riidenagi, tõmbab sellele isa mantli selga ja paneb mütsi pähe. Kardina tagant võiks see täitsa inimese moodi paista — kui sellele ainult valgust saaks.

Lamp on toa teises otsas. Lennart seab peeglid nii, et valguskiir liiguks läbi toa soovitud kohta. Et oma lahendust kontrollida, joonistab ta ruudustiku, kuhu märgib peeglite asukohad ja nende suunad.

Aita Lennartil välja selgitada, mitut erinevat ruutu valguskiir läbib, enne kui ruudustikust väljub. Peegliga ruudud lähevad samuti arvesse ning korduvalt läbitud ruutu loetakse ainult üks kord.

## Ülesande kirjeldus

Antud on ruudustik. Iga ruut on kas tühi (`.`) või on seal üks kahte tüüpi peeglitest: `\` või `/`. Kiir alustab ülemisest vasakust ruudust ja liigub paremale.

Kiir liigub ruut haaval otse edasi. Tühjas ruudus kiire suund ei muutu. Kui kiir jõuab peegliga ruutu, pöörab peegel kiirt 90° ja kiir jätkab sealt uues suunas:

| Kiir liigub | Peegel `\` pöörab kiire | Peegel `/` pöörab kiire |
|:---|:---|:---|
| paremale | alla | üles |
| alla | paremale | vasakule |
| vasakule | üles | alla |
| üles | vasakule | paremale |

Kiir liigub seni, kuni väljub ruudustikust.

Leia, mitut **erinevat** ruutu kiir läbis. Arvesse lähevad ka algusruut ja peeglitega ruudud. Kiir võib sama ruutu läbida mitu korda, kuid iga ruut loetakse ainult ühe korra.

## Sisendi formaat

Sisendis on ruudustik, milles on kuni 150 rida ja kuni 150 veergu. Igal real on ühe rea ruudud vasakult paremale, eraldatud ühe tühikuga. Kõigil ridadel on sama palju ruute. Iga ruut on `.`, `\` või `/`.

Ülemine vasak ruut on alati tühi (`.`).

## Väljundi formaat

Väljasta üks täisarv – erinevate ruutude arv, mida kiir läbis.

## Näide

**Sisend:**
```
. . \ .
. . . .
. . \ /
. . . /
```

**Väljund:**
```
8
```

## Selgitus

Ruudud on tähistatud kujul (x, y), kus x on veeru ja y rea number. Mõlemad algavad nullist, ülemine vasak ruut on (0, 0) ja y kasvab allapoole.

| Samm | Ruut | Ruudus on | Kiir liigub edasi |
|---:|:---:|:---:|:---|
| 1 | (0, 0) | `.` | paremale |
| 2 | (1, 0) | `.` | paremale |
| 3 | (2, 0) | `\` | alla |
| 4 | (2, 1) | `.` | alla |
| 5 | (2, 2) | `\` | paremale |
| 6 | (3, 2) | `/` | üles |
| 7 | (3, 1) | `.` | üles |
| 8 | (3, 0) | `.` | üles, väljub ruudustikust |

Kiir läbis 8 ruutu ja ükski neist ei kordunud, seega on vastus **8**.
