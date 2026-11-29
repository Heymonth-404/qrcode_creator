
const generateBtn = document.getElementById("generateBtn");
const qrText = document.getElementById("qrText");
const qrImage = document.getElementById("qrImage");
const placeholder = document.getElementById("placeholder");
const downloadBtn = document.getElementById("downloadBtn");
const message = document.getElementById("message");

generateBtn.addEventListener("click", async () => {

    const text = qrText.value.trim();

    if (!text) {
        message.textContent = "Please enter some text!";
        message.style.color = "red";
        return;
    }

    generateBtn.disabled = true;
    generateBtn.textContent = "Generating...";
    message.textContent = "Creating your QR code...";

    try {

        const response = await fetch("/api/", {
            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                text: text,
                foreground: document.getElementById("foreground").value,
                background: document.getElementById("background").value,
                size: document.getElementById("size").value,
                correction: document.getElementById("correction").value
            })
        });

        if (!response.ok) {
            const contentType = response.headers.get("content-type") || "";

if (contentType.includes("application/json")) {
    const error = await response.json();
    throw new Error(error.error || "QR generation failed");
}

const errorText = await response.text();

throw new Error(
    "Server error (" + response.status + "). Please check Vercel logs."
);        }

        const blob = await response.blob();
        const imageURL = URL.createObjectURL(blob);

        qrImage.src = imageURL;
        qrImage.hidden = false;
        placeholder.hidden = true;

        downloadBtn.href = imageURL;
        downloadBtn.hidden = false;

        message.textContent = "QR Code generated successfully!";
        message.style.color = "green";

    } catch (error) {

        message.textContent = error.message;
        message.style.color = "red";

    } finally {

        generateBtn.disabled = false;
        generateBtn.textContent = "Generate QR Code";

    }

});
