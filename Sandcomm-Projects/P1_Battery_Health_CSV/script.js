let csvData = [];

/* ================================
   CSV FILE UPLOAD HANDLER
================================ */
document.getElementById("csvFile").addEventListener("change", function (event) {
  const file = event.target.files[0];
  if (!file) return;

  const reader = new FileReader();
  reader.onload = function (e) {
    parseCSV(e.target.result);
  };
  reader.readAsText(file);
});

/* ================================
   CSV PARSING (SAFE VERSION)
================================ */
function parseCSV(data) {

  // Remove BOM if present
  data = data.replace(/^\uFEFF/, "");

  const lines = data.split(/\r?\n/);
  csvData = [];

  for (let i = 1; i < lines.length; i++) {

    if (!lines[i].trim()) continue; // skip empty lines

    const values = lines[i].split(",").map(v => v.trim());

    if (values.length < 3) continue;

    const cycles  = parseFloat(values[0]);
    const temp    = parseFloat(values[1]);
    const voltage = parseFloat(values[2]);

    if (isNaN(cycles) || isNaN(temp) || isNaN(voltage)) {
      continue;
    }

    csvData.push({
      cycles,
      temp,
      voltage
    });
  }

  populateDropdown();
}


/* ================================
   DROPDOWN POPULATION
================================ */
function populateDropdown() {
  const select = document.getElementById("rowSelect");
  select.innerHTML = "";

  if (csvData.length === 0) {
    const option = document.createElement("option");
    option.text = "No valid records found";
    select.appendChild(option);
    return;
  }

  csvData.forEach((_, index) => {
    const option = document.createElement("option");
    option.value = index;
    option.text = `Record ${index + 1}`;
    select.appendChild(option);
  });
}

/* ================================
   PROCESS SELECTED CSV ROW
================================ */
function processCSV() {
  const select = document.getElementById("rowSelect");
  const index = select.value;
  const record = csvData[index];

  if (!record) {
    alert("Please select a valid record");
    return;
  }

  predictBatteryHealth(
    record.cycles,
    record.temp,
    record.voltage
  );
}

/* ================================
   BATTERY HEALTH PREDICTION LOGIC
================================ */
function predictBatteryHealth(c, t, v) {

  let health =
    100
    - (c * 0.03)
    - (t - 25) * 0.8
    + (v - 350) * 0.1;

  // Clamp health value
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

  const result = document.getElementById("result");
  result.style.background = color;
  result.innerHTML = `
    Battery Health: <b>${health.toFixed(1)}%</b><br>
    Status: <b>${status}</b>
  `;
}
