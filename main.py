from flask import Flask, render_template

app = Flask("Weather API", template_folder="templates")
print(app.root_path)

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/api/v1/{station}/{date}")
def weather_api(station, date):
    temperature
    return {"station": station,
            "date": date,
            "temperature": float(request.args.get("temperature")) }

app.run(debug=True)