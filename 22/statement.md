
## Pilt politseile

## Ülesande kirjeldus

Patrull on teel. Lennart tahab politseile saata kaamerapildi varastest, kuid ühendus on endiselt kehv ja suur pilt ei taha kuidagi kohale jõuda.

Kaameraäpp esitab pildi pikslireana, kus iga täht tähistab üht värvi. Ruumi säästmiseks saab järjestikused sama värvi pikslid kokku pakkida: näiteks `AAA` asemel kirjutatakse `A3`. Üksiku piksli puhul jääb arv ära.

Äpp lubab enne pakkimist kustutada kuni etteantud arvu piksleid. Ülejäänud pikslite järjekord peab säilima. Aita Lennartil leida, **kui lühikeseks saab pakitud pikslirea muuta**, et pilt oleks saatmiseks võimalikult väike.

## Arvutamise reeglid

Pikslirida kirjutatakse lõikudena. Iga järjestikuste samavärviliste pikslite lõik kirjutatakse värvi tähena, millele järgneb lõigu pikkus. Kui pikkus on 1, jäetakse number ära. Näiteks `AAABCCD` → `A3BC2D`. Mitmekohaline pikkus võtab mitu märki: 12 pikslit `A` annab `A12`, mille pikkus on 3.

Enne pakkimist võib kustutada kuni `k` pikslit (ka vähem või mitte ühtegi). Ülejäänud pikslite järjekord jääb samaks ja kustutamise järel kokku sattunud samavärvilised pikslid moodustavad ühe lõigu. Leia pakitud rea vähim võimalik pikkus. Kui kustutada saab kõik pikslid, on vastus `0`.

_Kui jääd lahendamisega hätta, saad avada vihje. Vihje kasutamine ei mõjuta punktisummat._

<details>
<summary>Vihje 1</summary>
  
Lennart sai aru, et pildi pakendamisel koondub iga järjestikuste samavärviliste pikslite rühm üheks täheks koos arvuga, näiteks AAAA → A4. Seega on iga piksli puhul tal tegelikult ainult kaks valikut: kas see piksel kustutada või panna see uue rühma algusesse. Kui ta alustab uut rühma, võib ta lisada sinna järgmisi sama värvi piksleid nii palju, kui tahab. Teist värvi pikslid, mis jäävad vahele, tuleb siis kustutada. Rühm ei pea sisaldama kõiki järjestikuseid sama värvi piksleid: ta võib selle lõpetada ka varem. Pärast iga otsust jääb tal alles lühem pildi lõpuosa ja mõni kustutamine vähem, ehk sama ülesanne, ainult väiksem. Ta mõistis, et neid väiksemaid ülesandeid tuleb ette korduvalt ja nende vastused tasub meelde jätta.

</details>

<details>
<summary>Vihje 2</summary>

Pärastpoole mõistis Lennart, et vahel tasub kustutada hoopis sama värvi piksel. Kümme ühesugust pikslit kirjutatakse kujul A10, mis on kolm märki pikk, aga üheksa pikslit kirjutatakse kujul A9, mis on ainult kaks märki. Rühma kirjutamise hind ei kasva koos rühma pikkusega ühtlaselt: see muutub ainult siis, kui pikslite arvus tuleb juurde üks number. Seega peab ta iga rühma puhul proovima, kus see lõpetada, ja ülejäänud sama värvi pikslid kustutama, kui see on kasulik.

</details>

## Sisendi formaat

- Esimene rida: `pilt: ` ja pikslirida suurtest ladina tähtedest.
- Teine rida: `lubatud kaduma läinud pikslid: k`.

## Väljundi formaat

Väljasta üks täisarv — pakitud pikslirea vähim võimalik pikkus.

## Näide

**Sisend:**
```
pilt: AAABCCCD
lubatud kaduma läinud pikslid: 2
```

**Väljund:**
```
4
```

## Selgitus

Kustutame `B` ja `D`, mis annab `AAACCC` → `A3C3`, pikkusega 4. Ilma kustutamata oleks tulemus `A3BC3D`, pikkusega 6.
