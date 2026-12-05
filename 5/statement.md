
## Maailma kõige kehvem labidamees

## Ülesande kirjeldus

Õhtu hakkab kätte jõudma ja kohvrid ootavad koridoris. Enne puhkamist tuleb Lennartil veel hoovist lumi ära lükata, et hommikul kohvritega autoni pääseks.

Ema töötab IT- ja ärinõustamisettevõttes CGI, kus aitab klientidel tehnoloogia abil oma tööd tõhusamalt korraldada. Lennart küsib, kas tema lumelükkamist saaks ka tõhusamaks teha. Näiteks satelliidiga. Ema soovitab alustuseks labidat.

Mõne aja pärast tuleb Lennart tagasi ja teatab uhkelt, et tegi kümme tuhat sammu. Ema vaatab hoovi ja pakub tasuta konsultatsiooni: „Proovi järgmisel korral mõnda uut kohta ka.”

Nad märgivad Lennarti senise teekonna ruudustikule. Enne parema plaani tegemist tuleb välja selgitada, **mitu erinevat ruutu ta tegelikult lumest puhtaks lükkas**.

Hoov on ruudustik. Lennart alustab punktist (0, 0), mis on kohe puhas. Iga sammuga liigub ta ühe ruudu võrra ning puhastab ruudu, kuhu ta astub. Kui Lennart astub ruutu, mis on juba puhas, siis seda uuesti ei loeta.

Hoov on lõpmatult suur, seega võib Lennart liikuda igas suunas kuitahes kaugele, ka negatiivsetesse koordinaatidesse.

## Sisendi formaat

Üks rida, mis koosneb sümbolitest `^`, `v`, `<` ja `>`:

- `^` tähendab sammu üles,
- `v` tähendab sammu alla,
- `<` tähendab sammu vasakule,
- `>` tähendab sammu paremale.

Sisendi pikkus on kuni 100 000 sümbolit.

## Väljundi formaat

Väljasta üks täisarv – mitu erinevat ruutu on pärast kõiki samme puhtad (koos alguspunktiga).

## Näide

**Sisend:**
```
>>v<<^>
```

**Väljund:**
```
6
```

## Selgitus

| Samm | Liikumine | Asukoht | Uus ruut? | Puhtaid kokku |
|---:|:---:|:---:|:---:|---:|
| algus | | (0, 0) | jah | 1 |
| 1 | > | (1, 0) | jah | 2 |
| 2 | > | (2, 0) | jah | 3 |
| 3 | v | (2, 1) | jah | 4 |
| 4 | < | (1, 1) | jah | 5 |
| 5 | < | (0, 1) | jah | 6 |
| 6 | ^ | (0, 0) | ei | 6 |
| 7 | > | (1, 0) | ei | 6 |

Kuuendal sammul jõuab Lennart tagasi alguspunkti ja seitsmendal sammul ruutu (1, 0), mis on mõlemad juba puhtad. Seega on puhtaid ruute kokku **6**.

---

**Tahaksid ka ise tarkvaralahendusi luua?** CGI suvepraktikal saad meeskonnaga arendada päris kliendile prototüübi ning proovida arendaja, testija, analüütiku ja teisi rolle. Tutvu [CGI praktikavõimalustega](https://www.cgi.com/ee/et/suvepraktika).
