const API = "/api/v1";
const $ = (selector) => document.querySelector(selector);
const state = { resumes: [], analyses: [] };

async function request(path, options = {}) {
  const response = await fetch(`${API}${path}`, options);
  if (!response.ok) {
    let message = `Request failed (${response.status})`;
    try { const body = await response.json(); message = body.detail || body.error?.message || message; } catch (_) { /* response was not JSON */ }
    throw new Error(message);
  }
  if (response.status === 204) return null;
  return response.json();
}

function toast(message, isError = false) {
  const node = $("#toast");
  node.textContent = message;
  node.classList.toggle("error", isError);
  node.classList.add("visible");
  window.clearTimeout(toast.timer);
  toast.timer = window.setTimeout(() => node.classList.remove("visible"), 3200);
}

function setStatus(message, isError = false) {
  const node = $("#status-line");
  node.textContent = message;
  node.classList.toggle("error-text", isError);
}

function renderResumes() {
  const select = $("#resume-select");
  select.replaceChildren();
  if (!state.resumes.length) {
    select.add(new Option("Upload a resume first", ""));
    $("#analyze-button").disabled = true;
  } else {
    select.add(new Option("Choose a resume…", ""));
    state.resumes.forEach((resume) => select.add(new Option(`${resume.original_filename} · #${resume.id}`, resume.id)));
    $("#analyze-button").disabled = false;
  }
  $("#resume-count").textContent = state.resumes.length;
}

function renderHistory() {
  const body = $("#history-body");
  body.replaceChildren();
  if (!state.analyses.length) {
    const row = body.insertRow();
    const cell = row.insertCell(); cell.colSpan = 4; cell.className = "empty-cell"; cell.textContent = "No analysis records yet.";
  } else {
    state.analyses.forEach((item) => {
      const row = body.insertRow();
      [`#${item.id}`, `#${item.resume_id}`, `${item.coverage_score}%`, new Date(item.created_at).toLocaleString()].forEach((value) => {
        const cell = row.insertCell(); cell.textContent = value;
      });
    });
  }
  $("#analysis-count").textContent = state.analyses.length;
  $("#latest-score").textContent = state.analyses.length ? `${state.analyses[0].coverage_score}%` : "—";
}

function renderSkills(selector, items, positive) {
  const container = $(selector);
  container.replaceChildren();
  if (!items.length) {
    const empty = document.createElement("p"); empty.className = "skill-empty";
    empty.textContent = positive ? "No configured skills detected." : "All configured skills were detected.";
    container.append(empty); return;
  }
  items.forEach((item) => {
    const chip = document.createElement("span"); chip.className = `skill-chip ${positive ? "positive" : "neutral"}`;
    const name = document.createElement("strong"); name.textContent = item.skill;
    const weight = document.createElement("small"); weight.textContent = `${item.weight} pts`;
    chip.append(name, weight); container.append(chip);
  });
}

function renderResult(result) {
  $("#latest-result").hidden = false;
  $("#result-title").textContent = `Analysis #${result.id} · Resume #${result.resume_id}`;
  $("#result-score").textContent = result.coverage_score;
  $("#score-ring").style.setProperty("--score", `${result.coverage_score * 3.6}deg`);
  $("#matched-count").textContent = result.matched_skills.length;
  $("#missing-count").textContent = result.missing_skills.length;
  renderSkills("#matched-skills", result.matched_skills, true);
  renderSkills("#missing-skills", result.missing_skills, false);
  $("#latest-result").scrollIntoView({ behavior: "smooth", block: "start" });
}

async function refresh() {
  try {
    const [resumes, analyses] = await Promise.all([request("/resumes?limit=100"), request("/analyses?limit=50")]);
    state.resumes = resumes; state.analyses = analyses;
    renderResumes(); renderHistory();
  } catch (error) { toast(error.message, true); }
}

$("#resume-file").addEventListener("change", (event) => {
  $("#file-name").textContent = event.target.files[0]?.name || "No file selected";
});

$("#upload-form").addEventListener("submit", async (event) => {
  event.preventDefault();
  const file = $("#resume-file").files[0];
  if (!file) return toast("Choose a file first.", true);
  const form = new FormData(); form.append("file", file);
  setStatus("Uploading and extracting document text…");
  try {
    const resume = await request("/resumes", { method: "POST", body: form });
    toast(`Uploaded ${resume.original_filename}`); setStatus(`Resume #${resume.id} is ready for analysis.`);
    event.target.reset(); $("#file-name").textContent = "No file selected"; await refresh(); $("#resume-select").value = String(resume.id);
  } catch (error) { setStatus(error.message, true); toast(error.message, true); }
});

$("#analyze-button").addEventListener("click", async () => {
  const resumeId = Number($("#resume-select").value);
  if (!resumeId) return setStatus("Select a resume before analyzing.", true);
  $("#analyze-button").disabled = true; setStatus("Calculating transparent keyword coverage…");
  try {
    const result = await request("/analyses", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ resume_id: resumeId }) });
    renderResult(result); setStatus(`Analysis #${result.id} completed.`); toast("Analysis completed."); await refresh();
  } catch (error) { setStatus(error.message, true); toast(error.message, true); }
  finally { $("#analyze-button").disabled = !state.resumes.length; }
});

$("#refresh-button").addEventListener("click", refresh);
refresh();
