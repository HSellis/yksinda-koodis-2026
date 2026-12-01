
## Kas õues on külm?

## Ülesande kirjeldus

Lennarti pere valmistub jõulureisiks New Yorki. Lennart pole juba kaks ööd korralikult maganud: peas keerlevad pilvelõhkujad, jõulutuled ja kõik muu, mida ta seal näha loodab. Lennujaama tuleb sõita homme varahommikul, kuid kohver on veel pakkimata.

Lennart tahab otsustada, kas paks jope tuleb kaasa võtta. Ta avab telefoni ilmaäpi, kuid see näitab talle pikka nimekirja New Yorgi detsembri temperatuuridest iga minuti kohta.

Aita Lennartil kokku lugeda, mitmel minutil jääb temperatuur **rangelt alla etteantud piirtemperatuuri**. Piirtemperatuuriga võrdseid näite arvesse ei võeta.

## Sisendi formaat

Üks rida tühikutega eraldatud arve. Esimene arv on piirtemperatuur `T` – täisarv, `-15 ≤ T ≤ 5`. Sellele järgnevad minutite temperatuurid Celsiuse kraadides, igaüks ühe komakohaga ja vahemikus `-30.0` kuni `10.0`.

Temperatuure on kuni 50 000.

## Väljundi formaat

Väljasta üks täisarv – mitmel minutil oli temperatuur rangelt väiksem kui `T`.

## Näide

**Sisend:**
```
-5 -3.2 -5.0 -7.1 -4.9 -6.3 -5.5 -2.0
```

**Väljund:**
```
3
```

## Selgitus

Piirtemperatuur on `-5` °C. Temperatuurid, mis on sellest rangelt madalamad, on `-7.1`, `-6.3` ja `-5.5`, kokku 3.

Teine temperatuur, `-5.0`, ei sobi, sest see on võrdne piirtemperatuuriga ja võrratus on range.
