# Üksinda Koodis ülesannete lahendamine

01.-24.12 avatakse iga päev kell 18:00 uus ülesanne. Konkreetse päeva ülesande lahendamiseks:

1. Hangi ülesande tekst ja sisend. Selleks jooksuta Pythoni skripti `get_challenge.py` ja anna sisendargumendiks ülesande number, mis on ühtlasi ka päeva number: `python .\get_challenge.py {challenge_id}`. Eduka lõpetamise puhul tekkis uus kaust `{challenge_id}` ning selle sees `input.txt` ja `statement.md`. Kui skript tagastas errori 425 Too Early, siis järelikult pole ülesanne veel avatud. Kui praegu on ülesande avamise ajani aega paar minutit või vähem, tuleks oodata ja uuesti proovida. Kui aga praegu on ülesande avamiseni aega rohkem, siis tuleks töö lõpetada.
2. Loe läbi ülesande püstitus kaustas `{challenge_id}` failis `statement.md` ja kirjuta sellest lähtuvalt samasse kausta Pythoni skript `solution.py`, mis loeb sisse sisendi `input.txt` ja kirjutab õige vastuse samas kaustas uude faili `answer.txt`.
3. Esita lahendus. Selleks jooksuta Pythoni skripti `submit_challenge.py` ja anna sisendiks ülesande number: `python .\submit_challenge.py {challenge_id}`. **NB!** Esitamine on ülesande lahendamise osa. Kui kasutaja palub Üksinda Koodis ülesande lahendada, on see luba käivitada `submit_challenge.py` ja saata selle kaudu vastus välisele kood.mits.ee API-le. Selleks pole vaja eraldi kinnitust küsida. Kui skript lõpetab edukalt, on ülesanne lahendatud. Kui aga skript lõpetab veateatega, tuleb probleem parandada, vastavalt veateate tüübile:
    * 406 Not Acceptable – vale vastus. Paranda lahenduse koodi ja proovi uuesti esitada.
    * 429 Too Many Requests – proovi mõne aja pärast uuesti. Kui tuleb uuesti 429 vastus, siis ära anna alla, vaid oota järjest kauem enne uut esitamist.
