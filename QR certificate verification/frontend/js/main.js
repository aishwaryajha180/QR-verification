// main.js

function displayResult(text) {
  const result = document.getElementById("result");
  const resultText = document.getElementById("result-text");
  resultText.textContent = text;
  result.classList.remove("hidden");
}

document.addEventListener("DOMContentLoaded", () => {
  document.getElementById("start-scan").addEventListener("click", () => {
    startQRScanner();
  });

  document.getElementById("stop-scan").addEventListener("click", () => {
    stopQRScanner();
  });

  document.getElementById("certificate-file").addEventListener("change", (e) => {
    const file = e.target.files[0];
    if (file) {
      handleCertificateUpload(file);
    }
  });
});
