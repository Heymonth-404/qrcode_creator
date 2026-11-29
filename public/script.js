const generateBtn = document.getElementById("generateBtn");
const qrType = document.getElementById("qrType");
const qrText = document.getElementById("qrText");
const qrImage = document.getElementById("qrImage");
const placeholder = document.getElementById("placeholder");
const downloadBtn = document.getElementById("downloadBtn");
const message = document.getElementById("message");

const fields = {
    text: document.getElementById("textFields"),
    wifi: document.getElementById("wifiFields"),
    contact: document.getElementById("contactFields")
};

qrType.addEventListener("change", () => {
    Object.entries(fields).forEach(([type, element]) => {
        element.hidden = type !== qrType.value;
    });
});

function showMessage(text, isError = true) {
    message.textContent = text;
    message.style.color = isError ? "red" : "green";
}

generateBtn.addEventListener("click", async () => {
    const type = qrType.value;
    const body = {
        type,
        foreground: document.getElementById("foreground").value,
        background: document.getElementById("background").value,
        size: document.getElementById("size").value,
        correction: document.getElementById("correction").value
    };

    if (type === "text") {
        body.text = qrText.value.trim();
    } else if (type === "wifi") {
        body.ssid = document.getElementById("wifiSsid").value;
        body.security = document.getElementById("wifiSecurity").value;
        body.password = document.getElementById("wifiPassword").value;
    } else {
        body.name = document.getElementById("contactName").value;
        body.phone = document.getElementById("contactPhone").value;
        body.email = document.getElementById("contactEmail").value;
    }

    generateBtn.disabled = true;
    generateBtn.textContent = "Generating...";
    showMessage("Creating your QR code...", false);

    try {
        const response = await fetch("/api/", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(body)
        });

        if (!response.ok) {
            const contentType = response.headers.get("content-type") || "";
            if (contentType.includes("application/json")) {
                const error = await response.json();
                throw new Error(error.error || "QR generation failed");
            }
            throw new Error(`Server error (${response.status})`);
        }

        const blob = await response.blob();
        const imageURL = URL.createObjectURL(blob);

        qrImage.src = imageURL;
        qrImage.hidden = false;
        placeholder.hidden = true;
        downloadBtn.href = imageURL;
        downloadBtn.hidden = false;

        showMessage("QR code generated successfully!", false);
    } catch (error) {
        showMessage(error.message);
    } finally {
        generateBtn.disabled = false;
        generateBtn.textContent = "Generate QR Code";
    }
});
