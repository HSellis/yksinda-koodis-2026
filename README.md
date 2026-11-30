# Üksinda Koodis ülesannete lahendamine

01.-24.12 avatakse iga päev kell 18:00 uus ülesanne. Konkreetse päeva ülesande lahendamiseks:

1. Hangi ülesande tekst ja sisend. Selleks jooksuta Pythoni skripti `get_challenge.py` ja anna sisendargumendiks ülesande number, mis on samas ka päeva number: `python3 .\get_challenge.py {challenge_id}`. Eduka lõpetamise puhul tekkis uus kaust `{challenge_id}` ning selle sees `input.txt` ja `statement.txt`. Kui skript viskas vea 425 Too Early, siis järelikult pole ülesanne veel avatud. Kui praegu on ülesande avamise ajani aega paar minutit või vähem, tuleks oodata ja uuesti proovida. Kui aga praegu on ülesande avamiseni aega rohkem, siis tuleks töö lõpetada.
2. Kirjuta `{challenge_id}` kausta Pythoni skript `solution.py`, mis loeb sisse sisendi samas kaustas failist `input.txt` ja kirjutab õige vastuse samas kaustas uude faili `answer.txt`.
3. Esita lahendus. Selleks jooksuta Pythoni skripti `submit_challenge.py` ja anna sisendiks ülesande number: `python3 .\submit_challenge.py {challenge_id}`. Kui skript lõpetab edukalt, on ülesanne lahendatud. Kui aga skript lõpetab veateatega, tuleb probleem parandada, vastavalt veateate tüübile. (406 Not Acceptable tähendab valet vastust.)
