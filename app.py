import os, secrets, uuid
from datetime import timedelta
from flask import Flask, render_template, request, jsonify, session
import calculations as C, database as D, excel_log
app = Flask(__name__); D.init()
_kf = os.path.join(os.path.dirname(__file__), "database", "secret.key")
if not os.path.exists(_kf): open(_kf, "w").write(secrets.token_hex(32))
app.secret_key = open(_kf).read().strip()
app.permanent_session_lifetime = timedelta(days=365)
@app.before_request
def ensure_user():
    """Each browser gets a private random ID; users only see their own records."""
    if "uid" not in session: session["uid"] = uuid.uuid4().hex
    session.permanent = True
app.jinja_env.filters["inr"] = C.inr
@app.route("/")
def home(): return render_template("index.html", industries=C.INDUSTRIES, recent=D.history(session["uid"])[:5])
@app.route("/api/calculate", methods=["POST"])
def calc():
    d = request.get_json(force=True, silent=True) or {}
    try: r = C.calculate(d.get("industry"), d.get("consent"), d.get("kva"), d.get("acts"), d.get("years"))
    except C.ValidationError as e: return jsonify(error=str(e)), 400
    D.save(r, session["uid"]); excel_log.append(r, session["uid"]); r["formatted"] = {k: C.inr(r[k]) for k in ("cf", "water", "air", "total")}
    return jsonify(r)
@app.route("/history")
def hist():
    return render_template("history.html", rows=D.history(session["uid"], request.args.get("q", ""), request.args.get("consent", "")))
@app.route("/analytics")
def analytics(): return render_template("analytics.html")
@app.route("/api/stats")
def stats():
    rows = D.history(session["uid"])
    def count(key):
        out = {}
        for r in rows: out[key(r)] = out.get(key(r), 0) + 1
        return out
    slab = lambda r: {0: "Below 250 KVA", 1000: "250-500 KVA", 2000: "501-1000 KVA", 5000: "Above 1000 KVA"}[r["cf"]]
    days = {}
    for r in rows:
        d = r["created"][:10]; days[d] = days.get(d, 0) + 1
    return jsonify(n=len(rows), total=sum(r["total"] for r in rows), consent=count(lambda r: r["consent"]),
                   slab=count(slab), days=dict(sorted(days.items())),
                   water=sum(r["water"] for r in rows), air=sum(r["air"] for r in rows))
if __name__ == "__main__": app.run(debug=True)
