
## Kingihunnikud

Lõksud on valmis ja põgenemisnöör ootab akna juures. Õhtuni on veel aega. Lennart istub diivanile ja avab telefonis jõulumängu, kus tuleb kingihunnikuid ahnete pesukarude eest tühjaks korjata.

Igal kingil on väärtus, kuid mõne paki sees on hoopis söetükk, mis annab miinuspunkte. Lennart ja arvuti juhitud pesukarud võtavad kinke kordamööda. Oma käigul saab valida ühe hunniku ja võtta selle pealt ühe, kaks või kolm kinki.

Pesukarud oskavad alati valida endale parima käigu. Aita Lennartil sama targalt mängida ja leida, **millise punktisumma ta mängu lõpuks kogub**.

## Ülesande kirjeldus

Laual on **k** kingihunnikut. Igal kingil on väärtus. Mõni kink on tegelikult söetükk ja selle väärtus on negatiivne.

Sina ja pesukarud võtate kinke kordamööda, **sina alustad**. Oma käigul valid ühe hunniku ja võtad selle pealt **1, 2 või 3** kinki. Rohkem kinke, kui hunnikus on, võtta ei saa. Käiku vahele jätta ei saa: igal käigul tuleb vähemalt üks kink võtta. Mäng lõpeb, kui kõik hunnikud on tühjad.

Iga mängija tulemus on tema võetud kinkide väärtuste summa. Pesukarud mängivad **optimaalselt**: nad püüavad saada nii palju kui võimalik, kõike ette näha osates. Ka sina mängid optimaalselt.

**Mis on sinu lõpptulemus?**

_Kui jääd lahendamisega hätta, saad avada vihje. Vihje kasutamine ei mõjuta punktisummat._

<details>
<summary>Vihje</summary>

Kirjelda mänguseisu sellega, mitu kinki on igast hunnikust juba võetud, ning salvesta iga seisu jaoks parim saavutatav punktivahe. Igal käigul proovi võtta valitud hunnikust 1, 2 või 3 kinki ja arvesta, et pärast sind teeb parima võimaliku käigu vastane.

</details>

## Sisendi formaat

Iga rida on üks hunnik. Kinkide väärtused on tühikutega eraldatud ja **esimene arv on hunniku pealmine kink**. 

```
v1 v2 v3 ...
v1 v2 ...
...
```

Sisendis on täpselt 6 hunnikut ning igas hunnikus on 6–7 kinki. Kinkide väärtused on täisarvud vahemikus −10 kuni 10. Võimalikke mänguseise on kuni 262 144 (mänguseis näitab, mitu kinki on igast hunnikust juba võetud).

## Väljundi formaat

Sinu lõpptulemus ehk sinu võetud kinkide väärtuste summa. See võib olla ka negatiivne.

---

## Näide

**Sisend:**
```
-3 -3 5 5
3 -3 4
-5 2 4
```

**Väljund:**
```
8
```

Üks võimalik optimaalne mängukäik:

| Käik | Mängija | Hunnik | Võtab | Summa |
|------|---------|--------|-------|-------|
| 1 | Sina | 2 | `3` | 3 |
| 2 | Pesukarud | 3 | `-5` | -5 |
| 3 | Sina | 3 | `2` | 2 |
| 4 | Pesukarud | 2 | `-3` | -3 |
| 5 | Sina | 1 | `-3 -3 5` | -1 |
| 6 | Pesukarud | 1 | `5` | 5 |
| 7 | Sina | 2 | `4` | 4 |
| 8 | Pesukarud | 3 | `4` | 4 |

Sinu tulemus on 3 + 2 − 1 + 4 = **8**, pesukarude tulemus on −5 − 3 + 5 + 4 = 1.
