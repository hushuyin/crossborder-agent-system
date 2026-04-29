const form = document.querySelector("#mission-form");
const missionId = document.querySelector("#mission-id");
const summary = document.querySelector("#summary");
const strategy = document.querySelector("#strategy");
const signals = document.querySelector("#signals");
const kpis = document.querySelector("#kpis");

function formPayload() {
  const data = new FormData(form);
  return {
    marketplace: data.get("marketplace"),
    category: data.get("category"),
    objective: data.get("objective"),
    budget_usd: Number(data.get("budget_usd")),
    risk_level: data.get("risk_level"),
  };
}

function render(result) {
  missionId.textContent = result.mission_id;
  summary.textContent = result.executive_summary;
  strategy.innerHTML = result.strategy.map((item) => `<div>${item}</div>`).join("");
  signals.innerHTML = result.signals
    .map(
      (signal) => `
      <article>
        <h3>${signal.agent}</h3>
        <small>${signal.role}</small>
        <p>${signal.insight}</p>
        <p>${signal.action}</p>
        <span class="confidence">${Math.round(signal.confidence * 100)}% confidence</span>
      </article>`
    )
    .join("");
  kpis.innerHTML = Object.entries(result.kpis)
    .map(([name, value]) => `<div><strong>${name}</strong><span>${value}</span></div>`)
    .join("");
}

async function runMission(event) {
  event.preventDefault();
  const response = await fetch("/api/operate", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(formPayload()),
  });
  render(await response.json());
}

form.addEventListener("submit", runMission);
form.dispatchEvent(new Event("submit", { cancelable: true }));
