
## Programmide paigaldamine

## Ülesande kirjeldus

Raam on koos, kuid Lennart tahab, et osa lõkse käivituks nupuvajutusega. Ta leiab isa vana arvuti ja sellele kirjutatud lõksude juhtprogrammi. Isa sõnul oli see mõeldud „ainult aiapäkapikkude peletamiseks”.

Juhtprogramm vajab töötamiseks teisi programme ja need omakorda veel teisi. Lennart ei saa neid suvalises järjekorras paigaldada: enne iga programmi peavad olema paigaldatud kõik selle sõltuvused.

Aita Lennartil leida, millised programmid tuleb juhtprogrammi käivitamiseks paigaldada ja mis järjekorras seda teha. Kõrvalised programmid jäta välja. Kui sobivaid järjekordi on mitu, väljasta neist tähestikuliselt esimene. Kui vajalike programmide sõltuvused muudavad paigaldamise võimatuks, väljasta **VÕIMATU**.

## Arvutamise reeglid

On antud nimekiri programmidest ja nende sõltuvustest teistest programmidest. Kui programm A sõltub programmist B, siis enne A paigaldamist tuleb paigaldada B.

Leia, millised programmid ja mis järjekorras tuleb paigaldada, et paigaldada programm X. Paigaldada tuleb X ja kõik programmid, millest X otseselt või kaudselt sõltub — ei midagi muud.

Kui sobivaid järjekordi on mitu, väljasta tähestikuliselt esimene: võrdle järjekordi programmide kaupa vasakult paremale ja vali see, mille esimene erinev programm on tähestikus eespool. Kui vajalike programmide hulgas on tsükkel (näiteks A sõltub B-st ja B sõltub A-st), on paigaldamine võimatu ja tuleb väljastada `VÕIMATU`. Tsükkel kõrvaliste programmide hulgas vastust ei mõjuta.

_Kui jääd lahendamisega hätta, saad avada vihje. Vihje kasutamine ei mõjuta punktisummat._

<details>
<summary>Vihje 1</summary>

Lennarti ekraanile tekkis meeldetuletus kolme märksõnaga: laiuti, Kahn, kuhi.

</details>

<details>
<summary>Vihje 2</summary>

Lennart nuputas ja jõudis järeldusele, et võiks vaadata vaid juhtprogrammiga päriselt seotud programme. Need tahaks ta _topoloogiliselt sorteerida_ ning tähestikulise järjekorra hoidmiseks saaks ta kasutada kuhja, mille tipus on _vähim_ element.

</details>

## Sisendi formaat

- Esimene rida: `installitav programm: X`, kus X on paigaldatava programmi nimi.
- Iga järgnev rida kirjeldab ühte programmi kujul `nimi: s1 s2 ...` — programm `nimi` sõltub programmidest `s1`, `s2` jne. Kui programmil sõltuvusi pole, on koolonist paremal `-`.

Programmide nimed koosnevad väikestest ladina tähtedest. Iga programm on kirjeldatud täpselt ühel real.

## Väljundi formaat

Väljasta paigaldatavad programmid tühikutega eraldatult paigaldamise järjekorras või `VÕIMATU`, kui paigaldamine pole võimalik.

## Näide

**Sisend:**
```
installitav programm: app
app: http json
http: net
json: -
net: -
cli: json
game: engine
engine: game
```

**Väljund:**
```
json net http app
```

## Selgitus

`app` vajab programme `http` ja `json` ning `http` vajab programmi `net`. Seega tuleb paigaldada `app`, `http`, `json` ja `net`.

`cli` pole vajalik, seega seda ei paigaldata.

`game` ja `engine` sõltuvad teineteisest (tsükkel), aga `app` ei vaja kumbagi, seega vastus ei ole `VÕIMATU`.

Alguses saab paigaldada `json` või `net`. Tähestikuliselt esimene on `json`, siis `net`, siis `http` ja lõpuks `app`.
