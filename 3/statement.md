
## Lennart Unwrapped

## Ülesande kirjeldus

Kohver on lõpuks pakitud. Lennart istub trepil ja tema ümber käib sagimine: üks pereliige tassib alla kohvrit, teine jookseb laadijat otsima ja kolmas küsib, ega keegi tema lennupiletit näinud ole.

Lennart lootis, et sel aastal läheb pakkimine rahulikumalt. Ta on ehitanud perele tehisintellektil põhineva häälassistendi, mis koostab pakkimisnimekirju ja tuletab meelde, mida veel kaasa võtta. Kui isa küsis, kas kõik vajalik on olemas, luges assistent nimekirja ette. Isa küsis uuesti. Assistent luges uuesti. Nüüd nad vaidlevad köögis.

Idee sai Lennart Tartu Ülikooli arvutiteaduse instituudi õppimisvõimalusi uurides. ATI-s saab õppida programmeerimist, tarkvaraarendust, tehisintellekti ja küberturvalisust. Just selliseid teadmisi tahaks Lennart oma järgmiste projektide jaoks juurde saada.

Assistendi ehitamise kõrvalt on ta vaadanud hulga õppevideoid. Enne reisi tahab ta vaatamisajaloost kokku arvutada, kui palju aega nendele kulus. Kestused on kirjas kujul `m:ss` või `h:mm:ss`. Aita Lennartil leida kõigi vaatamiskordade kestuste summa.

## Sisendi formaat

Igal real on ühe õppevideo vaatamiskorra kestus ühel kahest kujul:

- `m:ss` (minutid ja sekundid), näiteks `3:45`. Minutid on kirjas ilma ees oleva nullita (`0` kuni `59`), sekundid on alati kahekohalised.
- `h:mm:ss` (tunnid, minutid ja sekundid), näiteks `1:02:15`. Seda kuju kasutatakse ainult siis, kui kestus on vähemalt 1 tund.

Ridu on kuni 20 000.

## Väljundi formaat

Kogu vaatamisaeg kujul `H:MM:SS`, kus:

- tunnid on kirjas ilma ees oleva nullita ning neid võib olla rohkem kui 24,
- minutid ja sekundid on alati kahekohalised (näiteks `5` asemel `05`).

## Näide

**Sisend:**
```
3:45
1:02:15
0:58
12:07
```

**Väljund:**
```
1:19:05
```

## Selgitus

| Kestus | Sekundites |
|:---|---:|
| 3:45 | 225 |
| 1:02:15 | 3735 |
| 0:58 | 58 |
| 12:07 | 727 |
| **Kokku** | **4745** |

4745 sekundit on 1 tund, 19 minutit ja 5 sekundit, seega on vastus `1:19:05`.

---

**Kas tahaksid samuti ise tarkvara luua?** Tutvu [Tartu Ülikooli informaatikaõppega](https://ut.ee/et/oppekavad/informaatika).
