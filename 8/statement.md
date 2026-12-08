
## Sulud

Poest koju tulles märkab Lennart kõnniteel vihikut. Selle kaanele on kirjutatud **„Rööviplaan. Leidjal palume mitte politseisse viia.”** Sees on naabruskonna aadressid ja märkmed selle kohta, millal pered jõuludeks ära sõidavad. Oma kodu aadressi juurest leiab ta tänase kuupäeva ja sõnad „õhtul sisse”.

Järgmistel lehtedel on varaste juhised valvesüsteemide kohta. Nad kasutavad nelja tüüpi sulge: `()`, `[]`, `{}` ja `<>`. Avav sulg tähistab toimingu alustamist ning sama tüüpi sulgev sulg selle lõpetamist. Viimasena alustatud toiming tuleb lõpetada esimesena.

Vargad pole oma märkmete kirjutamisel kuigi hoolikad olnud. Mõnes reas on vale sulgev sulg, mõni rida on lihtsalt pooleli jäänud. Vihiku servale on nad kirjutanud ka veapunktid, mille järgi juhiseid kontrollida. Aita Lennartil leida iga vigase rea esimene vale sulgev sulg ja liita nende veapunktid kokku. Korrektsed ning pooleli jäänud read punkte ei anna.

## Ülesande kirjeldus

Iga sisendirida koosneb nelja tüüpi sulgudest: `()`, `[]`, `{}` ja `<>`. Sulg tuleb sulgeda sama tüüpi suluga ja alati tuleb esimesena sulgeda see sulg, mis avati viimasena.

Ridu on kolme liiki:

- **korras** – kõik sulud avanevad ja sulguvad õigesti;
- **vigane** – mõni sulgev sulg ei sobi viimasena avatud (ja veel sulgemata) suluga või tuleb siis, kui ühtegi sulgu pole lahti;
- **pooleli** – vigu pole, aga rea lõpus on veel sulge lahti.

Iga vigase rea puhul loeb ainult **esimene** vale sulgev sulg (rida loetakse vasakult paremale). Selle sulu tüübi järgi saab rida punkte:

| Esimene vale sulgev sulg | Punktid |
|:---:|---:|
| `)` | 3 |
| `]` | 5 |
| `}` | 7 |
| `>` | 11 |

Kui samal real on pärast esimest viga veel vigu, siis neid ei arvestata. Korras ja pooleli read punkte ei anna.

Leia kõigi ridade punktide summa.

## Sisendi formaat

Sisendis on kuni 1200 rida ja iga rida on kuni 120 sümbolit pikk. Read koosnevad sulgudest `(`, `)`, `[`, `]`, `{`, `}`, `<` ja `>`. Tühikuid ega tühje ridu sisendis ei ole.

## Väljundi formaat

Väljasta üks täisarv – kõigi vigaste ridade punktide summa.

## Näide

**Sisend:**
```
{([])}
[(<>]
<{[]}
(]
{<()>}>
```

**Väljund:**
```
21
```

## Selgitus

| Rida | Liik | Põhjendus | Punktid |
|:---|:---|:---|---:|
| `{([])}` | korras | kõik sulud sulguvad õigesti | 0 |
| `[(<>]` | vigane | `]` tuleb siis, kui viimasena avatud sulg on `(` ja oodati `)` | 5 |
| `<{[]}` | pooleli | vigu pole, aga `<` jäi lahti | 0 |
| `(]` | vigane | `]` tuleb siis, kui oodati `)` | 5 |
| `{<()>}>` | vigane | viimane `>` tuleb siis, kui ühtegi sulgu pole lahti | 11 |

Kokku 5 + 5 + 11 = **21** punkti.
