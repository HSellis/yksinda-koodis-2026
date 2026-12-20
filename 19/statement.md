
## Katkenud abipalve

## Ülesande kirjeldus

Kaamerapilt ei jäta enam kahtlust: vargad üritavad majja pääseda. Lennart saadab politseile abipalve, kuid just nüüd hakkab ühendus tõrkuma.

Sõnumirakendus näitab nii Lennarti algset sõnumit kui ka seda osa, mis vastuvõtjani jõudis. Mõned märgid on teel kaduma läinud ja mõned juurde tekkinud. Lisaks katkes vastuvõtt enne, kui kogu sõnum kohale jõudis.

Aita Lennartil leida **vähim märkide lisamiste ja kustutamiste arv**, mis selgitab saadetud ning vastuvõetud sõnumi erinevust. Katkestuse tõttu vastu võtmata jäänud sõnumi lõppu veaks ei loeta.

## Arvutamise reeglid

Antud on algne saadetud sõnum ja vastu võetud sõnum. Lubatud muudatused on ühe märgi kustutamine ja ühe märgi lisamine (märgi asendamine ei ole lubatud, see läheb kirja ühe kustutamise ja ühe lisamisena).

Vastuvõtt võis katkeda saadetud sõnumi mistahes kohas, ka päris alguses või alles lõpus. Leia vähim lisamiste ja kustutamiste arv, millega saab mõnest saadetud sõnumi algusosast vastu võetud sõnumi. Pärast seda algusosa vastu võtmata jäänud märke veaks ei loeta. Siiski ei tõrkenud ühendus väga hullusti - vastu võetud sõnumis on vähe vigu ja ei ole pikem kui saadetud sõnum.

_Kui jääd lahendamisega hätta, saad avada vihje. Vihje kasutamine ei mõjuta punktisummat._

<details>
<summary>Vihje</summary>

Lennart märkas, et ülesandes on vaja tuvastada sarnaseid muudatusi nagu seda teeb `git diff` käsk koodierinevuste tuvastamiseks ja mõtles, et kas äkki saaks rakendada sama algoritmi mida `git diff`, kuid ühe väikese muudatusega, et arvestada sõnumi ärakatkemist.

</details>

## Sisendi formaat

- Esimene rida: saadetud sõnum.
- Teine rida: vastu võetud sõnum.

Mõlemad sõnumid koosnevad suurtest ladina tähtedest ega ole tühjad.

Kumbki sõnum on kuni 1 000 000 märki pikk. Vastus on kuni 1500.

## Väljundi formaat

Väljasta üks täisarv — vähim lisamiste ja kustutamiste arv.

## Näide

**Sisend:**
```
APPIKAHEKORRUSEGAMAJA
APPIKAEKORRUSEGA
```

**Väljund:**
```
1
```

## Selgitus

Sõnast `KAHE` on kadunud `H`, mis annab ühe kustutamise. Vastuvõtt katkes pärast osa `KORRUSEGA`, nii et lõpus puuduvat `MAJA` veaks ei loeta.
