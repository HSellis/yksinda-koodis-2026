
## Sügavuse kaaludega arvude summa

Lennartil on lõksude ehitamiseks materjali vaja. Keldris leidub nii värvipurke, nööri kui ka vanu mänguasju, kuid isa on need hoolikalt kastidesse pakkinud. Väiksemad kastid on suuremate sees ja nende sees omakorda veel väiksemad.

Lennart leiab isa koostatud pakkimisnimekirja. Iga arv näitab esemete hulka ning iga sulgudes nimekiri tähistab kasti sisu.

Et hinnata lahtipakkimise vaeva, annab Lennart igale esemele ühe vaevapunkti iga kastikihi eest. Kõige välimises kastis olevad esemed annavad igaüks ühe punkti, selle sees olevas kastis kaks punkti ja nii edasi.

Aita Lennartil leida kõigi esemete vaevapunktide summa.

## Ülesande kirjeldus

Antud on järjend, mille elemendid on arvud ja teised järjendid. Sisemiste järjendite elemendid võivad omakorda olla arvud ja järjendid.

Arvu **sügavus** näitab, mitme järjendi sees see arv on: välimise järjendi arvud on sügavusel 1, selle sees oleva järjendi arvud sügavusel 2 ja nii edasi.

Iga arv korrutatakse oma sügavusega. Leia kõigi nende korrutiste summa.

Mõni järjend võib olla ka tühi (`[]`). Tühi järjend summat ei muuda.

## Sisendi formaat

Sisendis on üks rida – järjend kujul `[3, [2, 5], [[1], 4]]`.

Järjend algab märgiga `[` ja lõpeb märgiga `]`. Elemendid on eraldatud koma ja tühikuga (`, `), muid tühikuid sisendis ei ole. Iga element on kas täisarv vahemikus 1 kuni 100 või samal kujul järjend, mis võib olla ka tühi (`[]`).

Kokku on sisendis kuni 10 000 arvu ja kõige sügavamal olev arv on sügavusel kuni 60.

## Väljundi formaat

Väljasta üks täisarv – kõigi arvude ja nende sügavuste korrutiste summa.

## Näide

**Sisend:**
```
[3, [2, 5], [[1], 4]]
```

**Väljund:**
```
28
```

## Selgitus

| Arv | Sügavus | Arv × sügavus |
|---:|:---:|---:|
| 3 | 1 | 3 |
| 2 | 2 | 4 |
| 5 | 2 | 10 |
| 1 | 3 | 3 |
| 4 | 2 | 8 |
| **Kokku** | | **28** |

Arv 3 on välimises järjendis ehk sügavusel 1. Arvud 2 ja 5 on ühe järjendi võrra sügavamal ehk sügavusel 2, nagu ka arv 4. Arv 1 on veel ühe järjendi sees ehk sügavusel 3.
