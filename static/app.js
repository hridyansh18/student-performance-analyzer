const form = document.getElementById("studentForm");
const statusMsg = document.getElementById("statusMsg");
const cancelEditBtn = document.getElementById("cancelEditBtn");

function setStatus(msg, isError = false) {
  statusMsg.textContent = msg;
  statusMsg.style.color = isError ? "#f87171" : "#38bdf8";
}

async function loadStudents(query = "") {
  const url = query ? `/api/students?q=${encodeURIComponent(query)}` : "/api/students";
  const res = await fetch(url);
  const data = await res.json();
  const body = document.getElementById("studentsBody");
  if (!res.ok) {
    body.innerHTML = `<tr><td colspan="8">${data.error || "Failed to load"}</td></tr>`;
    return;
  }
  body.innerHTML = data.map(s => `
    <tr>
      <td>${s.student_id}</td>
      <td>${s.name}</td>
      <td>${s.email}</td>
      <td>${s.age}</td>
      <td>${s.course}</td>
      <td>${s.marks}</td>
      <td>${s.grade}</td>
      <td>
        <button class="btn secondary" onclick='startEdit(${JSON.stringify(s)})'>Edit</button>
        <button class="btn danger" onclick="deleteStudent(${s.student_id})">Delete</button>
      </td>
    </tr>
  `).join("") || `<tr><td colspan="8">No matching students found.</td></tr>`;
}

const searchInput = document.getElementById("searchInput");
document.getElementById("searchBtn").addEventListener("click", () => {
  loadStudents(searchInput.value.trim());
});
searchInput.addEventListener("keydown", (e) => {
  if (e.key === "Enter") {
    e.preventDefault();
    loadStudents(searchInput.value.trim());
  }
});
document.getElementById("clearSearchBtn").addEventListener("click", () => {
  searchInput.value = "";
  loadStudents();
});

function startEdit(s) {
  document.getElementById("formTitle").textContent = `Edit Student #${s.student_id}`;
  document.getElementById("studentId").value = s.student_id;
  document.getElementById("name").value = s.name;
  document.getElementById("email").value = s.email;
  document.getElementById("age").value = s.age;
  document.getElementById("course").value = s.course;
  document.getElementById("marks").value = s.marks;
  cancelEditBtn.hidden = false;
}

function resetForm() {
  form.reset();
  document.getElementById("studentId").value = "";
  document.getElementById("formTitle").textContent = "Add Student (MySQL)";
  cancelEditBtn.hidden = true;
}

cancelEditBtn.addEventListener("click", resetForm);

form.addEventListener("submit", async (e) => {
  e.preventDefault();
  const id = document.getElementById("studentId").value;
  const payload = {
    name: document.getElementById("name").value,
    email: document.getElementById("email").value,
    age: Number(document.getElementById("age").value),
    course: document.getElementById("course").value,
    marks: Number(document.getElementById("marks").value),
  };
  const url = id ? `/api/students/${id}` : "/api/students";
  const method = id ? "PUT" : "POST";
  const res = await fetch(url, {
    method,
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  const data = await res.json();
  if (!res.ok) return setStatus(data.error || "Save failed", true);
  setStatus(id ? "Student updated!" : "Student added!");
  resetForm();
  loadStudents();
});

async function deleteStudent(id) {
  if (!confirm("Delete this student?")) return;
  const res = await fetch(`/api/students/${id}`, { method: "DELETE" });
  const data = await res.json();
  if (!res.ok) return setStatus(data.error || "Delete failed", true);
  setStatus("Student deleted!");
  loadStudents();
}

async function loadCsvReport() {
  const res = await fetch("/api/csv-report");
  const cards = document.getElementById("summaryCards");
  const meta = document.getElementById("csvSummary");
  const body = document.getElementById("csvBody");
  if (!res.ok) {
    meta.textContent = "student.csv report unavailable.";
    return;
  }
  const d = await res.json();
  cards.innerHTML = `
    <div class="card"><h3>CSV Students</h3><p>${d.total_students}</p></div>
    <div class="card"><h3>Pass Rate</h3><p>${d.pass_rate}%</p></div>
    <div class="card"><h3>Topper</h3><p>${d.topper.name || "-"}</p></div>
    <div class="card"><h3>Highest %</h3><p>${d.topper.percentage ?? 0}%</p></div>
  `;
  meta.innerHTML = `
    <span>Python Avg: <strong>${d.averages.Python ?? 0}</strong></span>
    <span>DBMS Avg: <strong>${d.averages.DBMS ?? 0}</strong></span>
    <span>Maths Avg: <strong>${d.averages.Maths ?? 0}</strong></span>
  `;
  body.innerHTML = d.records.map(r => `
    <tr>
      <td>${r.name}</td><td>${r.python}</td><td>${r.dbms}</td><td>${r.maths}</td>
      <td>${r.percentage}%</td><td>${r.grade}</td><td>${r.status}</td>
    </tr>
  `).join("");
}

document.getElementById("refreshBtn").addEventListener("click", () => {
  loadStudents();
  loadCsvReport();
});

loadStudents();
loadCsvReport();