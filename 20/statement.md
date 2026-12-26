
## Mälukoristaja

## Ülesande kirjeldus

Lennart avab uuesti kaameraäpi, kuid uue pildi asemel ilmub ekraanile teade: **„Mälu otsas.”** Vargad ei kavatse seni viisakalt värava taga oodata.

Äpi mälus on objektid, mis sisaldavad pildiandmeid ja muud vajalikku. Objektid võivad viidata teistele objektidele. Osa neist on aga pärast piltide sulgemist kasutuks jäänud ja võtavad endiselt ruumi.

Mälukoristaja saab vabastada need objektid, milleni ei pääse ühestki programmi muutujast viiteid mööda liikudes. Kõik otse või teiste objektide kaudu kättesaadavad objektid peavad alles jääma.

Aita Lennartil leida, **mitu baiti mälu saab vabastada**.

## Arvutamise reeglid

On antud programmi objektid ja nende suurused baitides ning viited objektide vahel. Viide `a b` tähendab, et objekt `a` viitab objektile `b`. Viited on ühesuunalised ja objekt võib viidata ka iseendale.

Lisaks on antud programmi muutujad, millest igaüks viitab otse ühele objektile. Objekt on kättesaadav, kui mõni muutuja viitab sellele otse või kui sinna jõuab mõnest muutujast viiteid mööda liikudes. Mälukoristaja vabastab kõik objektid, mis ei ole kättesaadavad.

Leia vabastatavate objektide suuruste summa.

## Sisendi formaat

- Rida `objektid:`, millele järgnevad read kujul `id suurus` — objekti number ja selle suurus baitides.
- Rida `viited:`, millele järgnevad read kujul `a b` — objekt `a` viitab objektile `b`.
- Rida `muutujad:`, millele järgnevad read kujul `nimi id` — muutuja `nimi` viitab objektile `id`.

Iga objekt on kirjeldatud täpselt ühel real. Viidetes ja muutujates esinevad ainult kirjeldatud objektid. Mitu muutujat võivad viidata samale objektile.

## Väljundi formaat

Väljasta üks täisarv — mitu baiti mälu saab vabastada.

## Näide

**Sisend:**
```
objektid:
1 10
2 30
3 5
4 128
viited:
1 2
3 2
4 3
muutujad:
lugeja 1
suurendaja 2
```

**Väljund:**
```
133
```

## Selgitus

On 4 objekti: objekt 1 suurusega 10 baiti, objekt 2 suurusega 30 baiti, objekt 3 suurusega 5 baiti ja objekt 4 suurusega 128 baiti. Objekt 1 viitab objektile 2, objekt 3 viitab objektile 2 ja objekt 4 viitab objektile 3.

Programmis on kaks muutujat: `lugeja` viitab objektile 1 ja `suurendaja` objektile 2. Objektid 3 ja 4 ei ole ühestki muutujast kättesaadavad. See, et objekt 3 viitab objektile 2, ei loe, sest viide on vales suunas.

Seega vabastatakse 128 + 5 = 133 baiti mälu.
