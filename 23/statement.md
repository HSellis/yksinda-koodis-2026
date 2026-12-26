
## Viimane riiv

## Ülesande kirjeldus

Majast kostab kolinat ja vandumist. Lõksud on vargaid aeglustanud, kuid Lennart ei taha oodata, kuni nad temani jõuavad. Ta kasutab valmis pandud nööri, pääseb aknast õue ja jookseb kuuri.

Kuuri uksel on isa ehitatud elektrooniline lisariiv. Selle aktiveerimiseks tuleb sisestada kood. Loomulikult pole isa koodi kuhugi üles kirjutanud — selle asemel on juhendis väike programm, mis selle välja arvutab.

Programm kasutab nelja registrit `a`, `b`, `c` ja `d`. Kõigi algväärtus on null ning uksekoodiks on registri `a` väärtus programmi lõpus. Paraku sisaldab programm nii pikki tsükleid, et käskude ükshaaval täitmist ootama jääda Lennart ei saa.

Aita Lennartil leida **registri `a` lõppväärtus**, et ta saaks lisariivi sulgeda enne varaste kohalejõudmist.

## Arvutamise reeglid

Arvutil on 4 registrit `a`–`d`, igaüks märgiga 64-bitine täisarv algväärtusega 0. Programm täidetakse ülevalt alla ja see lõpeb, kui viimane rida on täidetud.

| Käsk | Tulemus |
|---|---|
| `set r k` | `r = k` (`k` on konstant) |
| `add r x` | `r += x` (`x` on register või konstant) |
| `sub r x` | `r -= x` (`x` on register või konstant) |
| `djnz r L` | `r -= 1`; kui `r ≠ 0`, siis hüppa märgise `L` juurde |

Rida kujul `nimi:` on märgis. Märgis ise midagi ei tee, selle juurde saab ainult hüpata.

Märgisest kuni seda kasutava `djnz` käsuni on üks tsükkel ja `djnz` käsu register on selle tsükli loendur. Garantiid:

- Igat märgist kasutab täpselt üks `djnz` käsk, mis asub märgisest allpool. Tsüklid on korrektselt üksteise sees ega lõiku.
- Tsüklisse sisenedes on loenduri väärtus vähemalt 1. Tsükli sees muudab loendurit ainult selle tsükli enda `djnz`.
- Tsükli sees kasutatakse käsku `set` ainult sisemise tsükli loenduri algväärtustamiseks vahetult enne selle märgist.
- Kui registrit kasutatakse tsükli sees käsu `add` või `sub` teise argumendina (`x`), siis see register selle tsükli sees ei muutu.
- Kõik väärtused mahuvad kogu programmi töö ajal märgiga 64-bitisesse täisarvu.

_Kui jääd lahendamisega hätta, saad avada vihje. Vihje kasutamine ei mõjuta punktisummat._

<details>
<summary>Vihje</summary>

Lennart sai aru, et kuna tsükli sees `add` ja `sub` käskude teine register kunagi ei muutu, on tal võimalik tsükli tulemus välja arvutada ilma tsüklit otsast lõpuni läbimata.

</details>

## Sisendi formaat

Programm, iga käsk või märgis eraldi real.

## Väljundi formaat

Väljasta registri `a` väärtus programmi lõpus (see võib olla ka negatiivne).

## Näide

**Sisend:**
```
set b 3
set c 1000000000
välimine:
set d 1000000000
sisemine:
add a b
djnz d sisemine
add a 1
djnz c välimine
```

**Väljund:**
```
3000000001000000000
```

## Selgitus

Iga sisemise tsükli kordus liidab `a`-le 3, seega sisemine tsükkel lisab kokku 10⁹ · 3.

Iga välimise tsükli kordus liidab `a`-le 3 · 10⁹ + 1.

Välimine tsükkel jookseb 10⁹ korda, seega `a` = 10⁹ · (3 · 10⁹ + 1) = 3000000001000000000.
