const battery = document.getElementById("battery");
const speed   = document.getElementById("speed");

const batteryVal = document.getElementById("batteryVal");
const speedVal   = document.getElementById("speedVal");

battery.oninput = () => batteryVal.innerText = battery.value;
speed.oninput   = () => speedVal.innerText   = speed.value;

function predictRange() {

  const b = Number(battery.value);
  const s = Number(speed.value);
  const mode = document.getElementById("mode").value;
  const load = Number(document.getElementById("load").value);

  // Base range assumption (km per % battery)
  let baseRange = b * 3;

  // Speed penalty
  let speedPenalty = (s - 40) * 0.5;

  // Load penalty
  let loadPenalty = (load - 1) * 10;

  // Mode factor
  let modeFactor = 1;
  if (mode === "eco") modeFactor = 1.1;
  if (mode === "sport") modeFactor = 0.85;

  let estimatedRange =
    (baseRange - speedPenalty - loadPenalty) * modeFactor;

  estimatedRange = Math.max(20, Math.round(estimatedRange));

  const result = document.getElementById("result");
  result.innerHTML =
    `Estimated Driving Range: <b>${estimatedRange} km</b>`;
}
