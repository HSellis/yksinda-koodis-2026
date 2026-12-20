
## Kellele kaasa elada?

## Ülesande kirjeldus

Kingimäng on läbi, kuid väljas pole veel pimedaks läinud. Lennart avab telefonis jõuluse maleturniiri tulemused ja püüab otsustada, kellele kaasa elada. Ainult võitude arvu järgi ei taha ta valida — oluline on ka see, keda keegi võitnud on.

Ta mõtleb välja fänni vahetamise reegli. Iga päev valiks ta etteantud tõenäosusega juhusliku mängija nende seast, kellele tema praegune lemmik on kaotanud. Ülejäänud tõenäosusega valiks ta juhusliku mängija kõigi osalejate seast. Kui praegune lemmik pole kellelegi kaotanud, valiks ta samuti kõigi seast.

Lennart ei kavatse otsustamiseks tervet turniiri oodata. Aita tal välja arvutada, **millise mängija fänn oleks ta nende reeglite järgi pika aja jooksul kõige suurema osa ajast**.

## Arvutamise reeglid

Turniiril on `N` mängijat, nummerdatud `1` kuni `N`. Iga mängijapaar on omavahel mänginud kõige rohkem ühe korra ja igal mängul on võitja (viike pole).

Lennart on igal päeval täpselt ühe mängija fänn. Olgu tema praegune lemmik mängija `A` ja vahetamise tõenäosus `p`.

- Kui `A` on kaotanud vähemalt ühele mängijale, siis:
  - tõenäosusega `p` saab uueks lemmikuks juhuslik mängija nende seast, kellele `A` kaotas (kõik võrdse tõenäosusega);
  - tõenäosusega `1 − p` saab uueks lemmikuks juhuslik mängija kõigi `N` mängija seast (ka `A` ise võib uuesti tulla).
- Kui `A` pole kellelegi kaotanud, saab uueks lemmikuks juhuslik mängija kõigi `N` mängija seast.

Pika aja jooksul (näiteks kui turniir kestaks miljoneid päevi) on iga mängija lemmik kindla osa ajast. Leia mängija, kelle osakaal on kõige suurem. On garanteeritud, et parim mängija edestab järgmist vähemalt `10⁻⁶` võrra.

_Kui jääd lahendamisega hätta, saad avada vihje. Vihje kasutamine ei mõjuta punktisummat._

<details>
<summary>Vihje</summary>

Lahendamiseks sobiat algoritmi kasutab Google, et otsingute puhul kuvatavaid veebilehti järjestada.

</details>

## Sisendi formaat

- Esimene rida: `mängijaid: N`.
- Teine rida: `tõenäosus vahetada: P%`, kus `P` on täisarv protsentides (`p = P / 100`).
- Iga järgnev rida on kujul `x y` — mängija `x` võitis mängijat `y`.

## Väljundi formaat

Väljasta ühe täisarvuna mängija number, kelle fänn on Lennart pika aja jooksul kõige suurema osa ajast.

## Näide

**Sisend:**
```
mängijaid: 5
tõenäosus vahetada: 85%
1 2
1 3
1 4
5 1
```

**Väljund:**
```
5
```

## Selgitus

Mängijad 2, 3 ja 4 kaotasid ainult mängijale 1, seega neilt liigub Lennart tõenäosusega 85% mängija 1 juurde. Mängija 1 kaotas ainult mängijale 5, seega temalt liigub Lennart tõenäosusega 85% mängija 5 juurde. Mängija 5 pole kaotanud, seega temalt hüppab Lennart alati juhuslikule mängijale.

Pika aja jooksul jaguneb aeg nii:

| Mängija | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Võite | 3 | 0 | 0 | 0 | 1 |
| Aja osakaal | 0.336 | 0.095 | 0.095 | 0.095 | 0.380 |

Mängijal 1 on kõige rohkem võite, aga kõige populaarsem on mängija 5, kes võitis ainult ühe korra, kuid võitis just turniiri tugevaimat.
