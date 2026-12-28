"use strict";
/*
 * Muse Math — interactive batch grid.
 * Every number has a job: batch count, batch size, action cap,
 * checkpoint interval, pacing rate, candidates checked, surplus held.
 * Default plan is the 2026-12-28 order: 25 batches of 5 = 125 candidates,
 * cap 100 actions, surplus 25, checkpoints 50 and 100,
 * rate 5 per 5 minutes = 1 per minute, 100 pacing minutes.
 */

const DEFAULTS = { batches: 25, batchSize: 5, cap: 100, interval: 50, rateActions: 5, rateMinutes: 5 };

function buildPlan({ batches, batchSize, cap, interval, rateActions, rateMinutes }) {
  const candidates = batches * batchSize;
  const actions = Math.min(cap, candidates);
  const surplus = candidates - actions;
  const checkpoints = [];
  for (let mark = interval; mark <= actions; mark += interval) checkpoints.push(mark);
  if (actions > 0 && actions % interval !== 0) checkpoints.push(actions);
  const ratePerMinute = rateActions / rateMinutes;
  const pacingMinutes = actions / ratePerMinute;
  return { candidates, actions, surplus, checkpoints, ratePerMinute, pacingMinutes };
}

function fmt(value) {
  return Number.isInteger(value) ? String(value) : String(Math.round(value * 100) / 100);
}

function readControls() {
  return {
    batches: Number(document.getElementById("in-batches").value),
    batchSize: Number(document.getElementById("in-batch-size").value),
    cap: Number(document.getElementById("in-cap").value),
    interval: Number(document.getElementById("in-interval").value),
    rateActions: Number(document.getElementById("in-rate").value),
    rateMinutes: DEFAULTS.rateMinutes,
  };
}

function render() {
  const input = readControls();
  const plan = buildPlan(input);
  const checkpointSet = new Set(plan.checkpoints);

  document.getElementById("out-batches").textContent = input.batches;
  document.getElementById("out-batch-size").textContent = input.batchSize;
  document.getElementById("out-cap").textContent = input.cap;
  document.getElementById("out-interval").textContent = input.interval;
  document.getElementById("out-rate").textContent = input.rateActions;

  document.getElementById("stat-candidates").textContent = plan.candidates;
  document.getElementById("stat-actions").textContent = plan.actions;
  document.getElementById("stat-surplus").textContent = plan.surplus;
  document.getElementById("stat-checkpoints").textContent =
    plan.checkpoints.length ? plan.checkpoints.join(", ") : "none";
  document.getElementById("stat-pacing").textContent = fmt(plan.pacingMinutes) + " min";

  const grid = document.getElementById("grid");
  grid.setAttribute(
    "aria-label",
    `${input.batches} batches of ${input.batchSize} candidates: ` +
    `${plan.actions} lit as actions, ${plan.surplus} dim as surplus, ` +
    `checkpoints at ${plan.checkpoints.join(" and ") || "none"}`
  );
  grid.textContent = "";

  let candidateNumber = 0;
  for (let batch = 1; batch <= input.batches; batch += 1) {
    const row = document.createElement("div");
    row.className = "batch";
    row.style.setProperty("--cols", input.batchSize);
    const label = document.createElement("span");
    label.className = "batch-label";
    label.textContent = "Batch " + batch;
    row.appendChild(label);

    for (let slot = 1; slot <= input.batchSize; slot += 1) {
      candidateNumber += 1;
      const cell = document.createElement("div");
      const isAction = candidateNumber <= plan.actions;
      cell.className = "cell " + (isAction ? "action" : "surplus");
      cell.textContent = candidateNumber;
      if (isAction && checkpointSet.has(candidateNumber)) {
        cell.classList.add("checkpoint");
        cell.dataset.action = candidateNumber;
        cell.title = "Checkpoint at " + candidateNumber + ": stop and count";
      } else if (!isAction) {
        cell.title = "Surplus candidate " + candidateNumber + ": held, skipped, or carried";
      }
      row.appendChild(cell);
    }
    grid.appendChild(row);
  }

  document.getElementById("equation").textContent =
    `${input.batches} batches × ${input.batchSize} = ${plan.candidates} candidates = ` +
    `${plan.actions} actions + ${plan.surplus} surplus · ` +
    `${input.rateActions} per ${input.rateMinutes} minutes = ${fmt(plan.ratePerMinute)} per minute · ` +
    `${plan.actions} actions = ${fmt(plan.pacingMinutes)} pacing minutes`;
}

for (const id of ["in-batches", "in-batch-size", "in-cap", "in-interval", "in-rate"]) {
  document.getElementById(id).addEventListener("input", render);
}

document.getElementById("reset").addEventListener("click", () => {
  document.getElementById("in-batches").value = DEFAULTS.batches;
  document.getElementById("in-batch-size").value = DEFAULTS.batchSize;
  document.getElementById("in-cap").value = DEFAULTS.cap;
  document.getElementById("in-interval").value = DEFAULTS.interval;
  document.getElementById("in-rate").value = DEFAULTS.rateActions;
  render();
});

render();
