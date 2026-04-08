async function analyzeText() {
  let text = document.getElementById("inputText").value;

  if (!text) {
    alert("Enter message");
    return;
  }

  try {
    const res = await fetch("http://127.0.0.1:5000/analyze", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({ text: text })
    });

    const data = await res.json();

    document.getElementById("score").innerText = data.credibility + "/100";
document.getElementById("language").innerText = data.language;
document.getElementById("emotion").innerText = data.emotion;
document.getElementById("explanation").innerText = data.explanation;
document.getElementById("status").innerText = data.status;

// Panic meter
updateNeedle(data.panic);
    updateNeedle(data.panic);

  } catch (err) {
    console.error(err);
    alert("Backend not working!");
  }
}

function updateNeedle(panic) {
  let angle = (panic / 100) * 180 - 90;
  document.getElementById("needle").style.transform =
    `rotate(${angle}deg)`;
}

console.log(data);