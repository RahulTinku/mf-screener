"use strict";

const elements = {
  category: document.querySelector("#category"),
  runDate: document.querySelector("#run-date"),
  status: document.querySelector("#status"),
  report: document.querySelector("#report"),
  funds: document.querySelector("#funds"),
  details: document.querySelector("#details"),
  excluded: document.querySelector("#excluded"),
  warning: document.querySelector("#warning"),
};

let reports = [];
let activeReport = null;

function node(tag, text, className) {
  const item = document.createElement(tag);
  if (text !== undefined && text !== null) item.textContent = text;
  if (className) item.className = className;
  return item;
}

function display(value, options = {}) {
  if (value === null || value === undefined || Number.isNaN(value)) return "n/a";
  const { digits = 1, suffix = "", sign = false } = options;
  const prefix = sign && Number(value) > 0 ? "+" : "";
  return `${prefix}${Number(value).toLocaleString("en-IN", {
    minimumFractionDigits: digits,
    maximumFractionDigits: digits,
  })}${suffix}`;
}

function friendlyDate(date) {
  if (!date) return "n/a";
  return new Intl.DateTimeFormat("en-IN", { dateStyle: "medium" })
    .format(new Date(`${date}T00:00:00`));
}

function setOptions(select, options, valueKey, labelKey) {
  select.replaceChildren(...options.map((option) => {
    const item = node("option", option[labelKey]);
    item.value = option[valueKey];
    return item;
  }));
  select.disabled = options.length < 2;
}

function reportsForCategory(category) {
  return reports
    .filter((report) => report.category === category)
    .sort((a, b) => b.generated_on.localeCompare(a.generated_on));
}

function updateDates() {
  const available = reportsForCategory(elements.category.value);
  setOptions(elements.runDate, available, "file", "generated_on");
  if (available.length) loadReport(available[0].file);
}

function metric(label, value, className) {
  const wrapper = node("div", null, "metric");
  wrapper.append(node("span", label), node("strong", value, className));
  return wrapper;
}

function evidenceClass(value) {
  if (value === null || value === undefined) return "na";
  return value >= 0 ? "positive" : "negative";
}

function renderDetails(fund) {
  const risk = fund.risk;
  const facts = fund.fundamentals;
  const benchmark = fund.benchmark || {};
  const heading = node("h2", `${fund.rank}. ${fund.name}`);
  const manager = node("p", `Manager: ${facts.fund_manager || "not published"}`, "muted");
  const grid = node("div", null, "details-grid");

  const values = [
    ["Jensen’s Alpha", display(benchmark.jensen_alpha_pct, { suffix: " pp", sign: true }), evidenceClass(benchmark.jensen_alpha_pct)],
    ["Sharpe", display(risk.sharpe, { digits: 2 })],
    ["Benchmark beat rate", display(benchmark.beat_rate_pct, { digits: 0, suffix: "%" })],
    ["Naive alpha", display(benchmark.alpha_pct, { suffix: " pp", sign: true }), evidenceClass(benchmark.alpha_pct)],
    ["Beta", display(benchmark.beta, { digits: 2 })],
    ["Sortino", display(risk.sortino, { digits: 2 })],
    ["Max drawdown", display(risk.max_drawdown_pct, { suffix: "%" })],
    ["Recovery", risk.still_underwater ? "Still underwater" : display(risk.recovery_days, { digits: 0, suffix: " days" })],
    ["Worst rolling 12m", display(risk.worst_12m_pct, { suffix: "%" })],
    ["Positive rolling 12m", display(risk.rolling_12m_positive_rate, { digits: 0, suffix: `% of ${risk.rolling_windows} windows` })],
    ["AUM", display(facts.aum_cr, { digits: 0, suffix: " Cr" })],
    ["Direct expense ratio", display(facts.expense_ratio, { digits: 2, suffix: "%" })],
  ];
  values.forEach(([label, value, className]) => grid.append(metric(label, value, className)));

  elements.details.replaceChildren(heading, manager, grid);
  if (fund.flags.length) {
    const flags = node("ul", null, "flags");
    fund.flags.forEach((flag) => flags.append(node("li", flag)));
    elements.details.append(flags);
  }
  elements.details.hidden = false;
  elements.details.scrollIntoView({ behavior: "smooth", block: "start" });
}

function renderFunds(funds) {
  elements.funds.replaceChildren(...funds.map((fund) => {
    const row = node("tr");
    const nameCell = node("td");
    const button = node("button", fund.name, "fund-button");
    button.type = "button";
    button.setAttribute("aria-label", `Show details for ${fund.name}`);
    button.addEventListener("click", () => renderDetails(fund));
    nameCell.append(node("span", fund.rank, "rank"), button);

    const benchmark = fund.benchmark || {};
    const values = [
      [display(benchmark.jensen_alpha_pct, { suffix: " pp", sign: true }), evidenceClass(benchmark.jensen_alpha_pct)],
      [display(fund.risk.sharpe, { digits: 2 })],
      [display(benchmark.beat_rate_pct, { digits: 0, suffix: "%" })],
      [display(fund.score, { digits: 0 })],
      [display(fund.fundamentals.aum_cr, { digits: 0, suffix: " Cr" })],
      [display(fund.fundamentals.expense_ratio, { digits: 2, suffix: "%" })],
    ];
    row.append(nameCell, ...values.map(([value, className]) => node("td", value, className)));
    return row;
  }));
}

function renderExcluded(funds) {
  document.querySelector("#excluded-count").textContent = funds.length;
  elements.excluded.replaceChildren(...funds.map((fund) =>
    node("li", `${fund.name}: ${fund.rejected_because.join("; ") || "structural filter"}`)
  ));
}

function renderReport(report) {
  activeReport = report;
  document.querySelector("#evaluated").textContent = report.summary.evaluated;
  document.querySelector("#qualified").textContent = report.summary.qualified;
  document.querySelector("#generated").textContent = friendlyDate(report.generated_on);
  document.querySelector("#benchmark").textContent = report.summary.benchmark?.label || "Not resolved";
  elements.warning.hidden = !report.summary.short_benchmark_window;
  elements.details.hidden = true;
  renderFunds(report.funds);
  renderExcluded(report.excluded);
  elements.status.hidden = true;
  elements.report.hidden = false;
  document.title = `${report.category} | MF Screener`;
}

async function loadReport(file) {
  elements.status.hidden = false;
  elements.status.className = "status";
  elements.status.textContent = "Loading report…";
  try {
    const response = await fetch(file);
    if (!response.ok) throw new Error(`Report request failed (${response.status})`);
    const report = await response.json();
    if (report.schema_version !== 1) throw new Error("Unsupported report format");
    renderReport(report);
  } catch (error) {
    elements.report.hidden = true;
    elements.status.className = "status error";
    elements.status.textContent = `Could not load the report. ${error.message}`;
  }
}

async function initialise() {
  try {
    const response = await fetch("index.json");
    if (!response.ok) throw new Error(`Index request failed (${response.status})`);
    const manifest = await response.json();
    reports = manifest.reports || [];
    if (!reports.length) throw new Error("No JSON reports have been generated yet");

    const categories = [...new Set(reports.map((report) => report.category))]
      .sort().map((category) => ({ category }));
    setOptions(elements.category, categories, "category", "category");
    elements.category.disabled = categories.length < 2;
    updateDates();
  } catch (error) {
    elements.status.className = "status error";
    elements.status.textContent = `Could not load reports. ${error.message}. Run the screener once, then serve this directory over HTTP.`;
  }
}

elements.category.addEventListener("change", updateDates);
elements.runDate.addEventListener("change", () => loadReport(elements.runDate.value));
initialise();
