function predictRisk() {

    const age = document.getElementById("age").value;
    const sugar = document.getElementById("sugar").value;
    const bmi = document.getElementById("bmi").value;
    const bp = document.getElementById("bp").value;

    if (age === "" || sugar === "" || bmi === "" || bp === "") {
        alert("Please fill in all patient details.");
        return;
    }

    fetch("/predict", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            age: age,
            sugar: sugar,
            bmi: bmi,
            bp: bp
        })
    })
    .then(response => response.json())
    .then(data => {

        console.log("Response from Flask:", data);

        if (data.error) {
            alert(data.error);
            return;
        }

        document.getElementById("emptyMessage").style.display = "none";
        document.getElementById("resultCard").classList.remove("d-none");

        document.getElementById("riskLevel").textContent = data.risk;
        document.getElementById("riskScore").textContent = data.score;
        document.getElementById("suggestion").textContent = data.suggestion;

        const bar = document.getElementById("riskBar");
        bar.style.width = data.score + "%";
        bar.textContent = data.score + "%";

        if (data.score < 40) {
            bar.className = "progress-bar bg-success";
        } else if (data.score < 70) {
            bar.className = "progress-bar bg-warning text-dark";
        } else {
            bar.className = "progress-bar bg-danger";
        }

    })
    .catch(error => {
        console.error(error);
        alert("Error while predicting disease risk.");
    });

}