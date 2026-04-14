async function checkURL() {
    const url = document.getElementById('url').value;

    const response = await fetch('/check', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ url })
    });

    const data = await response.json();

    const verdict = document.getElementById('verdict');
    const score = document.getElementById('score');
    const reasons = document.getElementById('reasons');

    verdict.textContent = "Result: " + data.verdict;
    score.textContent = "Risk Score: " + data.score;

    reasons.innerHTML = "";
    data.reasons.forEach(r => {
        let li = document.createElement("li");
        li.textContent = r;
        reasons.appendChild(li);
    });

    // Color coding
    if (data.verdict === "Safe") {
        verdict.style.color = "green";
    } else if (data.verdict === "Suspicious") {
        verdict.style.color = "orange";
    } else {
        verdict.style.color = "red";
    }
}