document.getElementById("greet-form").addEventListener("submit", async (e) => {
  e.preventDefault();
  const name = document.getElementById("name").value;
  const resultEl = document.getElementById("result");

  const res = await fetch("/api/greet", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ name }),
  });
  const data = await res.json();

  resultEl.textContent = res.ok ? data.message : data.error;
});