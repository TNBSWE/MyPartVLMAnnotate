const form = document.getElementById("login-form");
const errorLine = document.getElementById("error");

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  errorLine.textContent = "";

  const email = document.getElementById("email").value.trim();
  const password = document.getElementById("password").value;

  // Later this becomes: fetch("/api/v1/auth/login", ...)
  // For now, a fake check so the page works before the backend exists:
  if (email === "tariq@test.dev" && password === "testpass123") {
    alert("Signed in! (backend comes in the next stage)");
  } else {
    errorLine.textContent = "Email or password is not correct.";
  }
});
