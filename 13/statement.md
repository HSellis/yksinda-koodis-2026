
## Andurite paigutamine

Lennart leiab isa töötoast karbi liikumisandureid. Isa on TÜ matemaatika ja statistika instituudi vilistlane ning töötab Cyberneticas seiresüsteemide arendajana ning on koduski väikese katsekomplekti kokku pannud. Seni on sellega peamiselt kontrollitud, kes öösiti külmkapi kallal käib. Tulemused on olnud Lennarti jaoks ebamugavalt täpsed.

Isa on rääkinud, et Cyberneticas töötavad tarkvaraarendajad ja insenerid koos, et anduritest saadud info aitaks toimuvast ülevaadet saada. Tööl valvavad nende loodud süsteemid palju suuremaid alasid. Lennartil on vaja silma peal hoida ühel koridoril.

Ta märgib plaanile teelõigud, mida vargad võivad läbida, ja kohad, kuhu andureid kinnitada saab. Isa komplektis pole andureid lõputult, seega tuleb neid targalt paigutada.

Aita Lennartil leida **vähim andurite arv**, nii et igale märgitud teelõigule jääks vähemalt üks andur. Sama andur võib jääda mitmele teelõigule ja katta need kõik.

## Ülesande kirjeldus

Antud on lubatud kohtade nimekiri ja vahemikud kujul `a-b`. Kohad on tähistatud täisarvudega.

Vahemik sisaldab oma algust, aga mitte lõppu: vahemikku `a-b` kuuluvad kohad `a`, `a + 1`, …, `b - 1`. Näiteks vahemikku `2-6` kuuluvad kohad 2, 3, 4 ja 5.

Andureid saab paigutada ainult lubatud kohtadesse. Üks andur võib korraga olla mitmes vahemikus, kui selle koht kuulub neisse kõigisse.

Leia vähim arv andureid, nii et igas vahemikus oleks vähemalt üks andur.

## Sisendi formaat

Esimesel real on kuni 2000 tühikutega eraldatud täisarvu – lubatud kohad kasvavas järjekorras. Kõik kohad on erinevad.

Järgneb kuni 10 000 rida, igal real üks vahemik kujul `a-b`, kus `a < b`. Vahemikud ei ole antud kindlas järjekorras ja võivad omavahel kattuda.

Kõik arvud on vahemikus 1 kuni 1 000 000 000. Igasse vahemikku kuulub vähemalt üks lubatud koht, seega on lahendus alati olemas.

## Väljundi formaat

Väljasta üks täisarv – vähim andurite arv, millega igas vahemikus on vähemalt üks andur.

## Näide

**Sisend:**
```
1 4 5 8 10 11 15
1-4
2-6
8-10
9-12
15-16
5-7
```

**Väljund:**
```
5
```

## Selgitus

| Vahemik | Vahemikku kuuluvad kohad | Neist lubatud |
|:---|:---|:---|
| `1-4` | 1, 2, 3 | 1 |
| `2-6` | 2, 3, 4, 5 | 4, 5 |
| `8-10` | 8, 9 | 8 |
| `9-12` | 9, 10, 11 | 10, 11 |
| `15-16` | 15 | 15 |
| `5-7` | 5, 6 | 5 |

Andurid paigutatakse kohtadesse 1, 5, 8, 11 ja 15:

- vahemikus `1-4` on ainus lubatud koht 1, sest koht 4 vahemikku enam ei kuulu;
- vahemikus `2-6` sobivad kohad 4 ja 5, valitakse 5, sest see on ka vahemikus `5-7`;
- vahemikus `8-10` on ainus lubatud koht 8, sest koht 10 vahemikku enam ei kuulu;
- vahemikku `9-12` koht 8 ei kuulu, seega on vaja veel ühte andurit, näiteks kohta 11;
- vahemikus `15-16` on ainus lubatud koht 15.

Vähemaga hakkama ei saa, sest vahemikel `1-4`, `2-6`, `8-10`, `9-12` ja `15-16` on paarikaupa erinevad lubatud kohad: ükski lubatud koht ei kuulu neist mitmesse vahemikku, seega vajab igaüks oma andurit. Kohad 3 ja 9 kuuluksid küll kahte vahemikku korraga, kuid need ei ole lubatud. Seega on vastus **5**.

---

**Tahaksid arendada tarkvara, mis aitab päriselt midagi jälgida ja kaitsta?** Tutvu [Cybernetica töövõimalustega](https://cyber.ee/careers/open-positions/) ning [praktikaprogrammiga](https://cyber.ee/careers/internships/), kus saad päris projektides kogemusi omandada ja kogenud spetsialistidelt õppida.
