from flask import Flask, render_template, request, redirect, session, jsonify
import requests

app = Flask(__name__)
app.secret_key = "secret123"

# ---------------- LOGIN ----------------
@app.route("/")
def home():
    return render_template("login.html")

@app.route("/login", methods=["POST"])
def login():
    user = request.form["username"]
    pwd = request.form["password"]

    if user == "admin" and pwd == "1234":
        session["user"] = user
        return redirect("/dashboard")
    return "Invalid Login"

# ---------------- DASHBOARD ----------------
@app.route("/dashboard")
def dashboard():
    if "user" in session:
        return render_template("dashboard.html")
    return redirect("/")

# ---------------- REAL ROUTE API ----------------
@app.route("/get_route")
def get_route():
    start = request.args.get("start")
    end = request.args.get("end")
    mode = request.args.get("mode", "driving")

    # OSRM profiles
    profile_map = {
        "car": "driving",
        "bike": "cycling",
        "walk": "foot"
    }

    profile = profile_map.get(mode, "driving")

    url = f"https://router.project-osrm.org/route/v1/{profile}/{start};{end}?overview=full&geometries=geojson"

    try:
        res = requests.get(url, timeout=5).json()

        if "routes" not in res or len(res["routes"]) == 0:
            return jsonify({"error": "No route found"})

        coords = res["routes"][0]["geometry"]["coordinates"]
        route = [[c[1], c[0]] for c in coords]

        return jsonify({
            "route": route,
            "distance": res["routes"][0]["distance"],
            "duration": res["routes"][0]["duration"]
        })

    except Exception as e:
        return jsonify({"error": str(e)})
    
# ---------------- LOGOUT ----------------
@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/")

# ---------------- RUN ----------------
if __name__ == "__main__":
    app.run(debug=True)