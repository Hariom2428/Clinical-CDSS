
from flask import Flask, render_template, request, jsonify
from fuzzy_logic import predict_risk

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    try:
        data = request.get_json()

        age = float(data["age"])
        sugar = float(data["sugar"])
        bmi = float(data["bmi"])
        bp = float(data["bp"])

        result = predict_risk(age, sugar, bmi, bp)

        return jsonify(result)

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500


if __name__ == "__main__":
    app.run(debug=True)