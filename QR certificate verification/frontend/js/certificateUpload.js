// certificateUpload.js

function handleCertificateUpload(file) {
  const reader = new FileReader();
  reader.onload = (event) => {
    try {
      const json = JSON.parse(event.target.result);

      // simple checks
      if (!json.id || !json.name || !json.issue_date) {
        displayResult("❌ Invalid Certificate JSON structure!");
        return;
      }

      // expiry check
      const expiry = new Date(json.expiry_date);
      const now = new Date();
      if (now > expiry) {
        displayResult("⚠️ Certificate Expired\n" + JSON.stringify(json, null, 2));
        return;
      }

      displayResult("✅ Valid Certificate\n" + JSON.stringify(json, null, 2));
    } catch (err) {
      displayResult("❌ Error reading certificate: " + err.message);
    }
  };
  reader.readAsText(file);
}
