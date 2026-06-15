from extensions import db


class Trkac(db.Model):
    __tablename__ = "trkaci"

    id = db.Column(db.Integer, primary_key=True)
    ime = db.Column(db.String(30), nullable=False)
    prezime = db.Column(db.String(30), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    klub = db.Column(db.String(50), nullable=True)

    utrke = db.relationship("Utrka", backref="organizator", lazy=True)
    termini = db.relationship("Termin", backref="trkac", lazy=True)

    def to_dict(self):
        return {
            "id": self.id,
            "ime": self.ime,
            "prezime": self.prezime,
            "email": self.email,
            "klub": self.klub,
        }


class Utrka(db.Model):
    __tablename__ = "utrke"

    id = db.Column(db.Integer, primary_key=True)
    naziv = db.Column(db.String(60), nullable=False)
    udaljenost_km = db.Column(db.Integer, nullable=False)
    sezona = db.Column(db.Integer, nullable=True)
    organizator_id = db.Column(db.Integer, db.ForeignKey("trkaci.id"), nullable=True)

    termini = db.relationship("Termin", backref="utrka", lazy=True)

    def to_dict(self):
        return {
            "id": self.id,
            "naziv": self.naziv,
            "udaljenost_km": self.udaljenost_km,
            "sezona": self.sezona,
            "organizator_id": self.organizator_id,
            "organizator_ime_prezime": (
                f"{self.organizator.ime} {self.organizator.prezime}"
                if self.organizator
                else ""
            ),
        }


class Staza(db.Model):
    __tablename__ = "staze"

    id = db.Column(db.Integer, primary_key=True)
    oznaka = db.Column(db.String(80), nullable=False)
    tip_terena = db.Column(db.String(30), nullable=True)
    kapacitet = db.Column(db.Integer, nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "oznaka": self.oznaka,
            "tip_terena": self.tip_terena,
            "kapacitet": self.kapacitet,
        }


class Termin(db.Model):
    __tablename__ = "termini"

    id = db.Column(db.Integer, primary_key=True)
    dan_u_tjednu = db.Column(db.String(10), nullable=False)
    vrijeme_pocetka = db.Column(db.String(10), nullable=False)
    trajanje = db.Column(db.Integer, nullable=False)
    trkac_id = db.Column(db.Integer, db.ForeignKey("trkaci.id"), nullable=True)
    utrka_id = db.Column(db.Integer, db.ForeignKey("utrke.id"), nullable=True)

    def to_dict(self):
        return {
            "id": self.id,
            "dan_u_tjednu": self.dan_u_tjednu,
            "vrijeme_pocetka": self.vrijeme_pocetka,
            "trajanje": self.trajanje,
            "trkac_id": self.trkac_id,
            "utrka_id": self.utrka_id,
            "trkac_ime_prezime": (
                f"{self.trkac.ime} {self.trkac.prezime}" if self.trkac else ""
            ),
            "utrka_naziv": self.utrka.naziv if self.utrka else "",
        }
