
## Raam

Lennart leiab keldrist lahtivõetud ehituskomplekti. Selle liistudest saaks kokku panna raami, mille külge lõks kinnitada. Karbil on isa kirjutatud märkus: „Kõik vajalik on olemas. Mõtle enne, kui haamri võtad.”

Isa õppis TÜ matemaatika ja statistika instituudis matemaatikat ning tema meelest on peaaegu iga kodune tegevus võimalus natuke nuputada. Lennart tahtis kunagi uut riiulit. Sai kombinatoorikaülesande.

Ka seekord ei piisa õigete pikkuste leidmisest. Igal liistul on muster ja numbriline tähis. Järjestikuste liistude otsad peavad kokku sobima. Kastis on ka üleliigseid liiste.

Lennart hakkab suvalise proovimise asemel uurima, milline liist millise järel tuleb. Aita tal raam kokku panna ja leia **kasutamata liistude numbriliste tähiste korrutis**.

## Ülesande kirjeldus

Laual on hunnik sirgeid tükke. Igal tükil on ID (algarv) ja muster, mis koosneb tähtedest (`a–z`, `A–Z`). Tükkidest tuleb kokku panna **k×k** ruudu suurune raam. Raami ümbermõõt on **4(k−1)** ruutu.

**Iga täht on üks ruut.** Näiteks muster `kDeT` katab raamil neli järjestikust ruutu.

Tükid laotakse järjest päripäeva ümber raami. Iga tüki muster loetakse samas suunas.

### Reeglid

- **Algus:** sisendi esimene tükk on raami vasakus ülanurgas: selle esimene täht on nurgaruudus ja muster jätkub mööda ülemist külge paremale.
- **Kattumine:** järjestikused tükid kattuvad täpselt ühe ruudu võrra. Tüki viimane täht ja järgmise tüki esimene täht on samas ruudus, seega peavad need olema sama täht.
- **Suletud raam:** viimase tüki viimane täht on samas ruudus kui esimese tüki esimene täht.
- Tükke ümber pöörata ei saa ja iga tükki saab kasutada kõige rohkem ühe korra.

Kõigi tükkide esimesed tähed on erinevad, seega on iga järgmine tükk üheselt määratud. Raam sulgub täpselt siis, kui kogu ümbermõõt on kaetud, ja ükski tükk ei paindu üle nurga.

Hunnikus on rohkem tükke, kui raami jaoks vaja läheb.

**Mis on kasutamata jäänud tükkide ID-de korrutis?**

## Sisendi formaat

```
k: K
ID: MUSTER
ID: MUSTER
...
```

Piirangud: `k` on kuni 50, tükke on kuni 52 ja iga muster on kuni 12 tähte pikk. ID-d on erinevad algarvud, mis on väiksemad kui 100 000. Vastus võib olla väga suur arv (sadakond numbrikohta).

## Väljundi formaat

Väljasta üks täisarv: kõigi kasutamata jäänud tükkide ID-de korrutis.

---

## Näide

**Sisend:**
```
k: 6
409: Rak
127: SdQR
983: aGkT
251: mLcB
617: eXZ
331: kDeT
541: BfGhJp
773: ZqWe
197: Tbm
449: Lbp
863: pNS
```

**Väljund:**
```
210506018347
```

Valmis raam:
```
R a k D e T
Q         b
d         m
S         L
N         c
p J h G f B
```

Tükid päripäeva vasakust ülanurgast alates:

| Tükk | Muster | Asukoht | Järgmine tükk algab tähega |
|------|--------|---------|----------------------------|
| 409 | `Rak` | ülemine külg, vasakult | `k` |
| 331 | `kDeT` | ülemine külg, paremasse nurka | `T` (nurk) |
| 197 | `Tbm` | parem külg, ülevalt | `m` |
| 251 | `mLcB` | parem külg, alla nurka | `B` (nurk) |
| 541 | `BfGhJp` | kogu alumine külg | `p` (nurk) |
| 863 | `pNS` | vasak külg, alt | `S` |
| 127 | `SdQR` | vasak külg, üles nurka | `R` (nurk, tükk 409) |

Kasutamata jäid tükid 983, 617, 773 ja 449. Näiteks tükk 983 (`aGkT`) lõpeb küll tähega `T`, kuid ükski raami tükk ei lõpe tähega `a`, nii et selleni ei jõuta kunagi. Vastus on 983 × 617 × 773 × 449 = **210506018347**.

---

**Kas Sulle meeldib mustreid märgata ja keerulisi probleeme lahendada?** TÜ matemaatika ja statistika instituudis saad õppida matemaatikat ja matemaatilist statistikat. Tutvu [MSI õppimisvõimalustega](https://math.ut.ee/et).
