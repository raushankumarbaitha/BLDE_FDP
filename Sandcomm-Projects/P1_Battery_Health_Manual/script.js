const cycles = document.getElementById("cycles");
const temp   = document.getElementById("temp");
const volt   = document.getElementById("volt");

const cyclesVal = document.getElementById("cyclesVal");
const tempVal   = document.getElementById("tempVal");
const voltVal   = document.getElementById("voltVal");

const result = document.getElementById("result");

// Live slider value display
cycles.oninput = () => cyclesVal.innerText = cycles.value;
temp.oninput   = () => tempVal.innerText   = temp.value;
volt.oninput   = () => voltVal.innerText   = volt.value;

function predictBatteryHealth() {

  let c = Number(cycles.value);
  let t = Number(temp.value);
  let v = Number(volt.value);

  // Simplified AI-style scoring logic
  let health =
    100
    - (c * 0.03)
    - (t - 25) * 0.8
    + (v - 350) * 0.1;

  health = Math.max(10, Math.min(100, health));

  let status, color;

  if (health > 70) {
    status = "🟢 GOOD";
    color = "#d4f7d4";
  } else if (health > 40) {
    status = "🟡 MEDIUM";
    color = "#fff4c2";
  } else {
    status = "🔴 REPLACE";
    color = "#f7d4d4";
  }

  result.style.background = color;
  result.innerHTML = `
    Battery Health: <b>${health.toFixed(1)}%</b><br>
    Status: <b>${status}</b>
  `;
}
