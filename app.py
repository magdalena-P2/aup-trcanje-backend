from flask import Flask, jsonify, request
from flask_cors import CORS
from sqlalchemy import func

from extensions import db, migrate
from models import Trkac, Utrka, Staza, Termin

app = Flask(__name__)
CORS(app)

app.config["SQLALCHEMY_DATABASE_URI"] = "mysql+pymysql://root:@localhost/aup1_trcanje"
db.init_app(app)
migrate.init_app(app, db)


@app.route("/")
def index():
    return "Upravljanje utrkama - backend"


@app.route("/dashboard", methods=["GET"])
def dashboard():
    broj_trkaca = Trkac.query.count()
    broj_utraka = Utrka.query.count()
    broj_staza = Staza.query.count()
    broj_termina = Termin.query.count()
    prosjecna_udaljenost = db.session.query(func.avg(Utrka.udaljenost_km)).scalar()

    return jsonify({
        "broj_trkaca": broj_trkaca,
        "broj_utraka": broj_utraka,
        "broj_staza": broj_staza,
        "broj_termina": broj_termina,
        "prosjecna_udaljenost_km": round(float(prosjecna_udaljenost or 0), 2),
    })


@app.route("/trkaci", methods=["GET"])
def trkaci():
    trkaci_lista = Trkac.query.order_by(Trkac.id).all()
    return jsonify([trkac.to_dict() for trkac in trkaci_lista])


@app.route("/trkaci-dropdown", methods=["GET"])
def trkaci_dropdown():
    trkaci_lista = Trkac.query.order_by(Trkac.prezime).all()
    return jsonify([
        {"title": f"{trkac.ime} {trkac.prezime}", "value": trkac.id}
        for trkac in trkaci_lista
    ])


@app.route("/trkaci/<int:id>", methods=["GET"])
def trkac(id):
    trkac_obj = Trkac.query.filter_by(id=id).first_or_404()
    return jsonify(trkac_obj.to_dict())


@app.route("/trkaci", methods=["POST"])
def novi_trkac():
    data = request.get_json()

    trkac_obj = Trkac(
        ime=data.get("ime"),
        prezime=data.get("prezime"),
        email=data.get("email"),
        klub=data.get("klub"),
    )

    db.session.add(trkac_obj)
    db.session.commit()

    return jsonify({"poruka": "Uspješno dodano."})


@app.route("/trkaci/<int:id>", methods=["PUT"])
def uredi_trkaca(id):
    trkac_obj = Trkac.query.filter_by(id=id).first_or_404()
    data = request.get_json()

    trkac_obj.ime = data.get("ime")
    trkac_obj.prezime = data.get("prezime")
    trkac_obj.email = data.get("email")
    trkac_obj.klub = data.get("klub")

    db.session.commit()

    return jsonify({"poruka": "Napravljene promjene."})


@app.route("/trkaci/<int:id>", methods=["DELETE"])
def izbrisi_trkaca(id):
    trkac_obj = Trkac.query.filter_by(id=id).first_or_404()

    db.session.delete(trkac_obj)
    db.session.commit()

    return jsonify({"poruka": "Izbrisano."})


@app.route("/utrke", methods=["GET"])
def utrke():
    utrke_lista = Utrka.query.order_by(Utrka.id).all()
    return jsonify([utrka.to_dict() for utrka in utrke_lista])


@app.route("/utrke-dropdown", methods=["GET"])
def utrke_dropdown():
    utrke_lista = Utrka.query.order_by(Utrka.naziv).all()
    return jsonify([
        {"title": utrka.naziv, "value": utrka.id}
        for utrka in utrke_lista
    ])


@app.route("/utrke/<int:id>", methods=["GET"])
def utrka(id):
    utrka_obj = Utrka.query.filter_by(id=id).first_or_404()
    return jsonify(utrka_obj.to_dict())


@app.route("/utrke", methods=["POST"])
def nova_utrka():
    data = request.get_json()

    utrka_obj = Utrka(
        naziv=data.get("naziv"),
        udaljenost_km=data.get("udaljenost_km"),
        sezona=data.get("sezona"),
        organizator_id=data.get("organizator_id"),
    )

    db.session.add(utrka_obj)
    db.session.commit()

    return jsonify({"poruka": "Uspješno dodano."})


@app.route("/utrke/<int:id>", methods=["PUT"])
def uredi_utrku(id):
    utrka_obj = Utrka.query.filter_by(id=id).first_or_404()
    data = request.get_json()

    utrka_obj.naziv = data.get("naziv")
    utrka_obj.udaljenost_km = data.get("udaljenost_km")
    utrka_obj.sezona = data.get("sezona")
    utrka_obj.organizator_id = data.get("organizator_id")

    db.session.commit()

    return jsonify({"poruka": "Napravljene promjene."})


@app.route("/utrke/<int:id>", methods=["DELETE"])
def izbrisi_utrku(id):
    utrka_obj = Utrka.query.filter_by(id=id).first_or_404()

    db.session.delete(utrka_obj)
    db.session.commit()

    return jsonify({"poruka": "Izbrisano."})


@app.route("/staze", methods=["GET"])
def staze():
    staze_lista = Staza.query.order_by(Staza.id).all()
    return jsonify([staza.to_dict() for staza in staze_lista])


@app.route("/staze/<int:id>", methods=["GET"])
def staza(id):
    staza_obj = Staza.query.filter_by(id=id).first_or_404()
    return jsonify(staza_obj.to_dict())


@app.route("/staze", methods=["POST"])
def nova_staza():
    data = request.get_json()

    staza_obj = Staza(
        oznaka=data.get("oznaka"),
        tip_terena=data.get("tip_terena"),
        kapacitet=data.get("kapacitet"),
    )

    db.session.add(staza_obj)
    db.session.commit()

    return jsonify({"poruka": "Uspješno dodano."})


@app.route("/staze/<int:id>", methods=["PUT"])
def uredi_stazu(id):
    staza_obj = Staza.query.filter_by(id=id).first_or_404()
    data = request.get_json()

    staza_obj.oznaka = data.get("oznaka")
    staza_obj.tip_terena = data.get("tip_terena")
    staza_obj.kapacitet = data.get("kapacitet")

    db.session.commit()

    return jsonify({"poruka": "Napravljene promjene."})


@app.route("/staze/<int:id>", methods=["DELETE"])
def izbrisi_stazu(id):
    staza_obj = Staza.query.filter_by(id=id).first_or_404()

    db.session.delete(staza_obj)
    db.session.commit()

    return jsonify({"poruka": "Izbrisano."})


@app.route("/termini", methods=["GET"])
def termini():
    termini_lista = Termin.query.order_by(Termin.id).all()
    return jsonify([termin.to_dict() for termin in termini_lista])


@app.route("/termini/<int:id>", methods=["GET"])
def termin(id):
    termin_obj = Termin.query.filter_by(id=id).first_or_404()
    return jsonify(termin_obj.to_dict())


@app.route("/termini", methods=["POST"])
def novi_termin():
    data = request.get_json()

    termin_obj = Termin(
        dan_u_tjednu=data.get("dan_u_tjednu"),
        vrijeme_pocetka=data.get("vrijeme_pocetka"),
        trajanje=data.get("trajanje"),
        trkac_id=data.get("trkac_id"),
        utrka_id=data.get("utrka_id"),
    )

    db.session.add(termin_obj)
    db.session.commit()

    return jsonify({"poruka": "Uspješno dodano."})


@app.route("/termini/<int:id>", methods=["PUT"])
def uredi_termin(id):
    termin_obj = Termin.query.filter_by(id=id).first_or_404()
    data = request.get_json()

    termin_obj.dan_u_tjednu = data.get("dan_u_tjednu")
    termin_obj.vrijeme_pocetka = data.get("vrijeme_pocetka")
    termin_obj.trajanje = data.get("trajanje")
    termin_obj.trkac_id = data.get("trkac_id")
    termin_obj.utrka_id = data.get("utrka_id")

    db.session.commit()

    return jsonify({"poruka": "Napravljene promjene."})


@app.route("/termini/<int:id>", methods=["DELETE"])
def izbrisi_termin(id):
    termin_obj = Termin.query.filter_by(id=id).first_or_404()

    db.session.delete(termin_obj)
    db.session.commit()

    return jsonify({"poruka": "Izbrisano."})


if __name__ == "__main__":
    app.run(debug=True, port=5000)
