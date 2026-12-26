
## Tankimine

Telefonile saabub politsei vastus: abipalve on kätte saadud ja patrull saadetakse Lennarti juurde. Seni tuleb tal turvalises kohas püsida.

Patrullauto alustab täis paagiga, kuid jõulise mootorimürina kõrval on sellel ka jõuline kütusekulu. Kõige lühemat teed mööda sõites ei pruugi kütust Lennarti majani jätkuda. Teel olevates tanklates saab paagi uuesti täita.

Aita leida **lühim teekond, mida mööda patrullauto kütusepiirangut arvestades Lennarti majani jõuab**.

## Ülesande kirjeldus

Antud on kaalutud **suunamata** graaf. Iga serva läbimine võtab servaga sama palju kütust, kui on serva pikkus. Kütusepaagi mahutavus on **C** ja teekonna alguses on paak täis.

Mõnes tipus on **tankla**. Tanklasse jõudes täidetakse paak automaatselt uuesti täis (tasuta ja ajakulu pole). Serva läbida saab ainult siis, kui paagis on vähemalt nii palju kütust kui serva pikkus. Tippu võib jõuda ka täiesti tühja paagiga.

Tippe ja servi võib läbida mitu korda.

**Mis on lühima teekonna pikkus algtipust sihttippu?**

_Kui jääd lahendamisega hätta, saad avada vihje. Vihje kasutamine ei mõjuta punktisummat._

<details>
<summary>Vihje 1</summary>

Kõik servapikkused on positiivsed. Millise algoritmiga leiaksid ühest tipust lühimad kaugused kõigisse teistesse tippudesse?

</details>

<details>
<summary>Vihje 2</summary>

Algtipus ja igas tanklas on paak täis. Tanklaid on vähe: mis juhtub, kui vaatad ainult teekonda ühest sellisest tipust järgmiseni?

</details>

## Sisendi formaat

```
Paak: C
Start: ALGTIPP
Siht: SIHTTIPP
Tanklad: TIPP1 TIPP2 ...

TIPP TIPP PIKKUS
TIPP TIPP PIKKUS
...
```

Päises on paagi mahutavus, alg- ja sihttipp ning tanklate nimekiri. Pärast tühja rida tuleb igal real üks serv: kaks tippu ja serva pikkus (positiivne täisarv). Servad on kahesuunalised.

On garanteeritud, et tanklaid on kuni 50 ja et sihttippu jõudmine on võimalik.

Piirangud: tippe on kuni 6000 ja servi kuni 20 000, serva pikkus on kuni 14 000 ja paagi mahutavus `C` on kuni 1 000 000. Tippude nimed koosnevad suurtähtedest.

## Väljundi formaat

Väljasta üks täisarv: lühima teekonna pikkus algtipust sihttippu.

---

## Näide

**Sisend:**
```
Paak: 10
Start: A
Siht: H
Tanklad: C F

A B 4
B D 3
D H 5
B C 3
C D 4
A E 5
E F 6
F H 4
E G 2
G H 6
F G 3
```

**Väljund:**
```
14
```

Lühim tee ilma kütust arvestamata on `A → B → D → H` (pikkus 12), aga sellel pole tanklat ja 12 > 10. Samal põhjusel ei sobi ka `A → E → G → H` (pikkus 13).

Otse `A → E → F` jõuaks tanklasse alles 11 ühiku järel, nii et kütus saab enne otsa.

Parim teekond on `A → E → G → F → H`. Tanklasse F jõutakse täpselt 10 ühiku järel ehk tühja paagiga. Seal paak täidetakse ja viimased 4 ühikut sõidetakse sihttippu. Kokku 5 + 2 + 3 + 4 = **14**.
