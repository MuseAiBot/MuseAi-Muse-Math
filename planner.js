// Muse Math planner helpers for the interactive page.
function candidatesChecked(batches, batchSize) {
  return batches * batchSize;
}
function actionsAllowed(cap, candidates) {
  return Math.min(cap, candidates);
}
function surplusHeld(cap, batches, batchSize) {
  return candidatesChecked(batches, batchSize) - actionsAllowed(cap, candidatesChecked(batches, batchSize));
}
function checkpoints(cap, interval) {
  const points = [];
  for (let n = interval; n < cap; n += interval) points.push(n);
  points.push(cap);
  return points;
}
function pacingMinutes(actions, rateActions, rateMinutes) {
  return actions / (rateActions / rateMinutes);
}
const workedExample = {
  cap: 100, batches: 25, batchSize: 5, interval: 50,
  candidates: candidatesChecked(25, 5),
  surplus: surplusHeld(100, 25, 5),
  checkpoints: checkpoints(100, 50),
  minutes: pacingMinutes(100, 5, 5)
};
console.log(workedExample);
