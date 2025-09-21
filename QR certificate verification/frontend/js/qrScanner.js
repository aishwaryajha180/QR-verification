// qrScanner.js
// Needs https://unpkg.com/jsqr for decoding QR

let videoStream;

async function startQRScanner() {
  const video = document.getElementById("qr-video");
  const videoSection = document.getElementById("video-section");
  videoSection.classList.remove("hidden");

  videoStream = await navigator.mediaDevices.getUserMedia({ video: { facingMode: "environment" } });
  video.srcObject = videoStream;

  const canvas = document.createElement("canvas");
  const ctx = canvas.getContext("2d");

  const scan = () => {
    if (video.readyState === video.HAVE_ENOUGH_DATA) {
      canvas.width = video.videoWidth;
      canvas.height = video.videoHeight;
      ctx.drawImage(video, 0, 0, canvas.width, canvas.height);
      const imageData = ctx.getImageData(0, 0, canvas.width, canvas.height);

      const code = jsQR(imageData.data, imageData.width, imageData.height);
      if (code) {
        stopQRScanner();
        displayResult("📄 QR Data:\n" + code.data);
      }
    }
    requestAnimationFrame(scan);
  };

  scan();
}

function stopQRScanner() {
  const video = document.getElementById("qr-video");
  const videoSection = document.getElementById("video-section");
  videoSection.classList.add("hidden");

  if (videoStream) {
    videoStream.getTracks().forEach(track => track.stop());
  }
}
