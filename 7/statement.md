
## Teenindajad ja kliendid

Köögikappidest ei leidunud kõike, mida Lennart tahtis. Ta võtab ostunimekirja ja läheb poodi. Esimest korda saab ta ise otsustada, mida korvi panna, ilma et keegi käsiks maiustused tagasi riiulile viia.

Poes pikki kassajärjekordi vaadates meenub Lennartile venna proovitöö. Vend õpib TÜ-s informaatikat ja on nüüd Playtechis praktikal. Kandideerides kirjutas ta programmi, mis jagas saabuvaid töid eri kiirusega serverite vahel. Iga töö tuli anda serverile, mis lõpetaks selle kõige varem.

Lennart arvab, et sama programm kuluks siin kassades ära. Aita välja selgitada, mitu klienti iga kassiir samasuguse mudeli järgi teenindaks.

## Ülesande kirjeldus

On `k` teenindajat, kes on nummerdatud 1 kuni `k`. Igal kliendil on teenindamise tavakestus `d` ja igal teenindajal kordaja `m`. Mida suurem kordaja, seda aeglasem teenindaja.

Kliendid valivad teenindaja ükshaaval sisendis antud järjekorras, ka siis, kui mitu klienti saabub samal ajal. Iga klient valib teenindaja kohe saabudes ja hiljem ei vaheta. Selleks arvutatakse iga teenindaja kohta, millal ta selle kliendiga valmis saaks:

- teenindamine algab kliendi saabumisel või teenindaja vabanemisel, kumb iganes on hiljem
- teenindamine lõppeb `d × m` ajaühikut pärast algust

Klient läheb teenindaja juurde, kes saaks temaga kõige varem valmis. Kui mitu teenindajat saaksid valmis samal ajal, läheb klient neist väikseima numbriga teenindaja juurde.

Alguses on kõik teenindajad vabad. Leia, mitu klienti iga teenindaja teenindas.

_Kui jääd lahendamisega hätta, saad avada vihje. Vihje kasutamine ei mõjuta punktisummat._

<details>
<summary>Vihje 1</summary>

Lennartile meenus, et poodi sisenedes oli maja seinal suur silt "Objektorienteeritud Pood".

</details>

<details>
<summary>Vihje 2</summary>

Iga teenindaja jaoks piisab kolme asja teadmisest: tema kordaja, aeg, millal ta vabaks saab, ja mitu klienti ta juba teenindanud on.

</details>

## Sisendi formaat

Esimesel real on teenindajate arv `k` (`1 ≤ k ≤ 8`).

Teisel real on `k` tühikutega eraldatud täisarvu – teenindajate kordajad numbrite järjekorras (`1 ≤ m ≤ 5`).

Järgneb kuni 15 000 rida, igal real üks klient: kaks tühikuga eraldatud täisarvu `a` ja `d`, kus `a` on kliendi saabumisaeg (`0 ≤ a ≤ 1 000 000`) ja `d` teenindamise tavakestus (`1 ≤ d ≤ 20`).

Kliendid saabuvad sisendis antud järjekorras.

## Väljundi formaat

Väljasta ühel real `k` tühikutega eraldatud täisarvu – iga teenindaja teenindatud klientide arv teenindajate numbrite järjekorras.

## Näide

**Sisend:**

```
2
1 2
0 5
1 5
2 2
3 4
8 5
```

**Väljund:**

```
3 2
```

## Selgitus

Teenindaja 1 kordaja on 1 ja teenindaja 2 kordaja on 2 ehk teine töötab kaks korda aeglasemalt.

| Klient (`a`, `d`) | Teenindaja 1 saaks valmis | Teenindaja 2 saaks valmis | Klient läheb        |
| :---------------: | :------------------------ | :------------------------ | :------------------ |
|      (0, 5)       | 0 + 5 = 5                 | 0 + 10 = 10               | teenindaja 1 juurde |
|      (1, 5)       | 5 + 5 = 10                | 1 + 10 = 11               | teenindaja 1 juurde |
|      (2, 2)       | 10 + 2 = 12               | 2 + 4 = 6                 | teenindaja 2 juurde |
|      (3, 4)       | 10 + 4 = 14               | 6 + 8 = 14                | teenindaja 1 juurde |
|      (8, 5)       | 14 + 5 = 19               | 8 + 10 = 18               | teenindaja 2 juurde |

Teine klient läheb teenindaja 1 juurde, kuigi teenindaja 2 on juba vaba: teenindaja 1 on hõivatud ajani 5, kuid saaks kliendiga ikkagi varem valmis (10 < 11).

Neljanda kliendiga saaksid mõlemad teenindajad valmis ajal 14, seega läheb klient väiksema numbriga teenindaja ehk teenindaja 1 juurde.

Teenindaja 1 teenindas 3 klienti ja teenindaja 2 teenindas 2 klienti, seega on vastus `3 2`.

---

**Tahaksid õpitut päris projektides rakendada?** Tutvu [Playtechi praktikavõimalustega](https://www.playtechpeople.com/internships/).

---
