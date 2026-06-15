# Upravljanje utrkama - Backend

Flask REST API za studentski projekt (Algoritmi u primjeni).

## Tehnologije

- Python, Flask, Flask-SQLAlchemy, Flask-Migrate, PyMySQL
- MySQL baza: `aup1_trcanje`

## Pokretanje

1. Pokreni XAMPP (Apache + MySQL)
2. Napravi bazu `aup1_trcanje` u phpMyAdmin
3. Instaliraj pakete:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

4. Migracije:

```bash
flask --app app db upgrade
```

5. Pokreni server:

```bash
python app.py
```

Backend: http://127.0.0.1:5000

## Tablice

- trkaci
- utrke
- staze
- termini

## Frontend repozitorij

Frontend je u zasebnom GitHub repozitoriju (Vue + Vuetify).
