let csvData = [];

/* ================================
   CSV FILE UPLOAD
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
   CSV PARSING
================================ */
function parseCSV(data) {

  // Remove BOM if present
  data = data.replace(/^\uFEFF/, "");

  const lines = data.split(/\r?\n/);
  csvData = [];

  for (let i = 1; i < lines.length; i++) {

    if (!lines[i].trim()) continue;

    const values = lines[i].split(",").map(v => v.trim());
    if (values.length < 4) continue;

    const battery = Number(values[0]);
    const speed   = Number(values[1]);
    const mode    = values[2].toLowerCase();
    const load    = Number(values[3]);

    if (isNaN(battery) || isNaN(speed) || isNaN(load)) continue;

    csvData.push({
      battery,
      speed,
      mode,
      load
    });
  }

  populateDropdown();
}

/* ================================
   DROPDOWN
================================ */
function populateDropdown() {
  const select = document.getElementById("rowSelect");
  select.innerHTML = "";

  if (csvData.length === 0) {
    const opt = document.createElement("option");
    opt.text = "No valid records";
    select.appendChild(opt);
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
   PROCESS CSV RECORD
================================ */
function processCSV() {
  const index = document.getElementById("rowSelect").value;
  const record = csvData[index];

  if (!record) {
    alert("Please select a valid record");
    return;
  }

  predictRange(
    record.battery,
    record.speed,
    record.mode,
    record.load
  );
}

/* ================================
   RANGE PREDICTION LOGIC
================================ */
function predictRange(b, s, mode, load) {

  let baseRange = b * 3;
  let speedPenalty = (s - 40) * 0.5;
  let loadPenalty = (load - 1) * 10;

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
