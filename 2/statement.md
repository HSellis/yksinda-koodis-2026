
## Saapad või mitte saapad

## Ülesande kirjeldus

Lennarti kohver ei taha enam kinni minna. Jope on pakitud, aga talvesaapad seisavad veel voodi kõrval. Koridoris veeretatakse kohvreid, keegi otsib oma passi ja altkorruselt hüütakse juba kolmandat korda, et igaüks vastutab oma pagasi eest.

Lennart proovib saapaid kohvrisse suruda, kuid siis ei mahu enam midagi muud kaasa. Enne kui ta pooled riided välja tõstab, tahab ta teada, kas New Yorgis üldse nii palju lund on, et saapaid vaja läheks.

Ilmaennustus näitab iga detsembri minuti prognoositud temperatuuri ja selle minuti jooksul oodatava lumesaju kogust. Lennartil tuleb arvestada mõlemaga: külmaga koguneb lund juurde, soojaga sulab seda vähemaks.

## Arvutamise reeglid

Iga minuti kohta on antud temperatuur ja sadanud lume kogus millimeetrites. Alguses on lumepaksus 0 mm.

- Kui temperatuur on miinustes või täpselt 0, liidetakse sadanud lume kogus senisele lumepaksusele.
- Kui temperatuur `T` on plussis, on lumesaju kogus 0 ning minuti jooksul sulab `2 × T` mm lund.
- Lumepaksus ei saa olla negatiivne: kui sulamine viiks selle alla nulli, jääb maha 0 mm lund.

Aita Lennartil välja arvutada, kui paks lumekiht jääb alles pärast kõiki antud minuteid.

## Sisendi formaat

Iga minuti kohta on üks rida, minutid on antud ajalises järjekorras. Igal real on kaks tühikuga eraldatud täisarvu: temperatuur `T` (`-20 ≤ T ≤ 10`) ja lumesadu `S` millimeetrites (`0 ≤ S ≤ 10`). Kui `T > 0`, siis `S = 0`.

Ridu on kuni 50 000.

## Väljundi formaat

Väljasta üks täisarv – lumepaksus millimeetrites pärast viimast minutit.

## Näide

**Sisend:**
```
-2 3
-1 2
1 0
3 0
-4 6
```

**Väljund:**
```
6
```

## Selgitus

| Minut | Temperatuur | Lumesadu | Sulab | Arvutus | Lumepaksus |
|---:|---:|---:|---:|---:|---:|
| 1 | -2 | 3 | 0 (külm) | 0 + 3 − 0 | **3** |
| 2 | -1 | 2 | 0 (külm) | 3 + 2 − 0 | **5** |
| 3 | 1 | 0 | 2 × 1 = 2 | 5 + 0 − 2 | **3** |
| 4 | 3 | 0 | 2 × 3 = 6 | 3 + 0 − 6 = −3 → 0 | **0** |
| 5 | -4 | 6 | 0 (külm) | 0 + 6 − 0 | **6** |

Pärast viimast minutit on maas 6 mm lund.
