
## Vargad kaadris

## Ülesande kirjeldus

Õues on pimedaks läinud. Lennart kuuleb värava juurest kolinat ja vaatab aknast välja. Kaks kuju seisavad aia taga ning uurivad maja. Riidenagi isa mantliga pole neid ilmselt ära petnud.

Lennart avab telefonis koduse valvekaamera pildid. Ta tahab neid järjest sirvida, et näha, kust vargad tulid ja kuhu nad liiguvad. Äpp hoiab korraga mälus kindla arvu järjestikuseid pilte. Edasi liikudes eemaldatakse vanim pilt ja laaditakse järgmine.

Pildid on eri suurusega ja telefoni mälu on piiratud. Aita Lennartil leida **suurim korraga mälus hoitavate järjestikuste piltide arv**, mille korral ei saa mälu üheski sirvimise etapis otsa.

## Arvutamise reeglid

Antud on maksimaalne mälukasutus ja piltide suurused nende sirvimise järjekorras. Leia suurim täisarv `K`, mille korral iga `K` järjestikuse pildi suuruste summa on maksimaalsest mälukasutusest väiksem või sellega võrdne.

Ainult ühe sobiva lõigu leidmisest ei piisa: kõik `K` pikkusega lõigud peavad mällu mahtuma.

On garanteeritud, et iga pilt mahub üksinda mällu, seega vastus on vähemalt `1`. Kui kõik pildid mahuvad korraga mällu, on vastus piltide arv.

_Kui jääd lahendamisega hätta, saad avada vihje. Vihje kasutamine ei mõjuta punktisummat._

<details>
<summary>Vihje</summary>

Lennart sai aru, et kui k-pikkusega lõik mahub mällu, siis mahub iga k-st väiksem lõik samuti. Seega kui mingi pakutud k väärtus sobib, ei pea sellest väiksemaid kontrollima ja tuleb vaid uurida, kas leidub suuremaid. 

</details>

## Sisendi formaat

- Esimene rida: `maksimaalne mälukasutus: M`.
- Teine rida: `piltide suurused: ` ja seejärel tühikutega eraldatud positiivsed täisarvud — piltide suurused sirvimise järjekorras.

## Väljundi formaat

Väljasta üks täisarv — suurim sobiv `K`.

## Näide

**Sisend:**
```
maksimaalne mälukasutus: 10
piltide suurused: 4 2 1 7 3 1 1 5
```

**Väljund:**
```
2
```

## Selgitus

- `K = 2`: kahe järjestikuse pildi summad on 4+2=6, 2+1=3, 1+7=8, 7+3=10, 3+1=4, 1+1=2, 1+5=6. Suurim on 10, mis mahub.
- `K = 3` korral leidub alamjärjend 1 + 7 + 3 = 11 > 10, seega mälu saab otsa ja `K = 3` ei ole võimalik.

Seega on suurim sobiv `K` võrdne 2-ga.
