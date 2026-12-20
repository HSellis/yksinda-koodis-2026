
## Arvuring

Lennart otsustab igaks juhuks ette valmistada ka põgenemistee läbi akna. Selleks vajab ta täpselt **N** sentimeetri pikkust nööri.

Keldrist leiab ta eri pikkusega nöörijuppidest kokku seotud rõnga. Iga jupi pikkus on sellele märgitud. Lennart tahab kasutada võimalikult vähe juppe, et kontrollimist vajavaid sõlmi oleks vähem.

Enne sobiva osa valimist võib ta rõngast eemaldada ühe järjestikuse juppide lõigu ja ühendada allesjäänud otsad uuesti rõngaks. Ta võib ka rõnga muutmata jätta. Seejärel peab ta valima järjestikused jupid, mille kogupikkus on täpselt **N**. Üksikuid juppe lühemaks lõigata ega nende järjekorda muuta ei saa.

Aita Lennartil leida **vähim juppide arv**, millega ta vajaliku pikkuse kokku saab.

## Ülesande kirjeldus

Sihtsumma N tähistab vajalikku nööri pikkust sentimeetrites ja iga arv ühe nöörijupi pikkust sentimeetrites. Allpool tähendab lõigu pikkus selles olevate juppide ehk arvude arvu, mitte nende pikkuste summat.

Antud on **ringikujuline** arvujada: viimase arvu järel tuleb jälle esimene. Kõik arvud on positiivsed täisarvud. Lisaks on antud sihtsumma **N**.

**Lõik** on ringil järjestikku asetsevate arvude jada. Lõik võib minna üle jada lõpu tagasi algusesse, aga iga arv saab lõigus olla ainult ühe korra. Lõigu pikkus on selles olevate arvude arv.

Enne otsimist võid ringist eemaldada **ühe** järjestikuse lõigu (või mitte midagi eemaldada). Tekkinud augu otsad ühendatakse ja ring sulgub jälle. Seejärel otsid uuest ringist lühima lõigu, mille summa on täpselt **N**.

Vali eemaldatav osa nii, et see lõik tuleks võimalikult lühike. **Mis on lühima sellise lõigu pikkus?**

_Kui jääd lahendamisega hätta, saad avada vihje. Vihje kasutamine ei mõjuta punktisummat._

<details>
<summary>Vihje 1</summary>

Lennart märkis valitud jupid kriidiga ja sidus rõnga uuesti algsel kujul kokku. Kriidimärgid moodustasid algsel rõngal alati kõige rohkem kaks järjestikust lõiku. Eemaldamist pole seega vaja otse läbi proovida: piisab, kui otsid algsel ringil kuni kaks mittekattuvat lõiku, mille summa kokku on `N`.

</details>

<details>
<summary>Vihje 2</summary>

Lõika ring esimese ja viimase arvu vahelt lahti tavaliseks jadaks. Siis on kaks võimalust:

- kumbki lõik ei ulatu üle lõikekoha: otsi kaks teineteisega mitte kattuvat alamjada summaga `N`, mille pikkuste summa on vähim (üks neist võib olla tühi);
- üks lõik ulatub üle lõikekoha: siis jäävad valimata kaks mittekattuvat alamjada, mille kogusumma on `S - N` (`S` on kõigi arvude summa). Nende pikkuste summa peab olema suurim.

Mõlemal juhul käi läbi jaotuspunkt `s`. Vasakul pool `s`-i hoia massiivi „summa → parim pikkus“ ja paremal pool `s`-i otsi sellest massiivist sobivat paarilist. Kõik summad on kuni 300 000, seega mahub selline massiiv mällu ja `O(n²)` lahendusest piisab.

</details>

## Sisendi formaat

```
N
a1 a2 a3 ... an
```

Esimesel real on sihtsumma N, teisel real ringi arvud tühikutega eraldatult. On garanteeritud, et N on väiksem kui kõigi arvude summa ja et lahendus on olemas.

Piirangud: arvude arv on kuni 3000, iga arv on vahemikus 1 kuni 100.

## Väljundi formaat

Väljasta üks täisarv: lühima sobiva lõigu pikkus (arvude arv selles lõigus).

---

## Näide

**Sisend:**
```
23
8 7 3 1 1 9 9 6 2 2
```

**Väljund:**
```
3
```

## Selgitus

Ilma midagi eemaldamata on lühim sobiv lõik `3 1 1 9 9` (pikkus 5).

Eemaldame lõigu `2 2`. Uus ring on `8 7 3 1 1 9 9 6`, kus `9 6` järel tuleb kohe `8`. Lõik `9 6 8` annab summa 23 ja pikkus on 3.

(Sama tulemuse annab ka `7 3 1 1 9` eemaldamine: siis tekib lõik `8 9 6`.)
