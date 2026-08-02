import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

# ----------------------------
# Input Variables
# ----------------------------

age = ctrl.Antecedent(np.arange(0, 101, 1), "age")
sugar = ctrl.Antecedent(np.arange(70, 301, 1), "sugar")
bmi = ctrl.Antecedent(np.arange(10, 51, 1), "bmi")
bp = ctrl.Antecedent(np.arange(80, 201, 1), "bp")

# Output
risk = ctrl.Consequent(np.arange(0, 101, 1), "risk")

# ----------------------------
# Membership Functions
# ----------------------------

age.automf(3, names=["young", "middle", "old"])
sugar.automf(3, names=["low", "normal", "high"])
bmi.automf(3, names=["normal", "overweight", "obese"])
bp.automf(3, names=["normal", "high", "very_high"])

risk["low"] = fuzz.trimf(risk.universe, [0, 0, 40])
risk["medium"] = fuzz.trimf(risk.universe, [30, 50, 70])
risk["high"] = fuzz.trimf(risk.universe, [60, 100, 100])

# ----------------------------
# Rules
# ----------------------------

rules = [

    ctrl.Rule(age["young"] & sugar["low"], risk["low"]),

    ctrl.Rule(age["young"] & bmi["normal"], risk["low"]),

    ctrl.Rule(age["middle"] & sugar["normal"], risk["medium"]),

    ctrl.Rule(age["middle"] & bp["high"], risk["medium"]),

    ctrl.Rule(bmi["overweight"], risk["medium"]),

    ctrl.Rule(age["old"], risk["high"]),

    ctrl.Rule(sugar["high"], risk["high"]),

    ctrl.Rule(bp["very_high"], risk["high"]),

    ctrl.Rule(bmi["obese"], risk["high"]),

]

system = ctrl.ControlSystem(rules)


def predict_risk(a, s, b, p):

    simulation = ctrl.ControlSystemSimulation(system)

    simulation.input["age"] = a
    simulation.input["sugar"] = s
    simulation.input["bmi"] = b
    simulation.input["bp"] = p

    try:

        simulation.compute()

        score = round(float(simulation.output["risk"]), 2)

    except Exception:

        score = 50.0

    if score < 40:

        level = "Low Risk"

        suggestion = (
            "Maintain a healthy diet, exercise regularly, "
            "sleep well, and continue routine health checkups."
        )

    elif score < 70:

        level = "Medium Risk"

        suggestion = (
            "Monitor your blood sugar, blood pressure and BMI. "
            "Exercise regularly and consult your doctor if needed."
        )

    else:

        level = "High Risk"

        suggestion = (
            "High disease risk detected. "
            "Please consult a healthcare professional immediately."
        )

    return {
        "risk": level,
        "score": score,
        "suggestion": suggestion
    }