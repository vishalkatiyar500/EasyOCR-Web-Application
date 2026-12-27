let currentRows = [];

const output = document.getElementById("output");
const preview = document.getElementById("preview");
const summary = document.getElementById("summary");

function confidenceColor(confidence) {
    if (confidence >= 90) return "#28a745";
    if (confidence >= 70) return "#ffc107";
    return "#dc3545";
}

function createSummary(data) {

    summary.innerHTML = `
        <h3>📄 OCR Summary</h3>

        <p><b>📁 File Name:</b> ${data.file_name}</p>
        <p><b>📝 Total Words:</b> ${data.total_words}</p>
        <p><b>📊 Average Confidence:</b> ${data.average_confidence}%</p>
        <p><b>⭐ Highest Confidence:</b> ${data.highest_confidence}%</p>
        <p><b>⚠ Lowest Confidence:</b> ${data.lowest_confidence}%</p>
        <p><b>⏱ Processing Time:</b> ${data.processing_time} sec</p>
    `;
}

function createTable(rows) {

    let plainText = "";

    let html = `
        <table>
            <tr>
                <th>No.</th>
                <th>Detected Text</th>
                <th>Confidence (%)</th>
            </tr>
    `;

    rows.forEach((row, index) => {

        plainText += `${row.text} (${row.confidence}%)\n`;

        html += `
            <tr>
                <td>${index + 1}</td>
                <td>${row.text}</td>
                <td>
                    <span style="
                        background:${confidenceColor(row.confidence)};
                        color:white;
                        padding:5px 12px;
                        border-radius:15px;
                        font-weight:bold;
                        display:inline-block;
                        min-width:70px;
                        text-align:center;
                    ">
                        ${row.confidence}%
                    </span>
                </td>
            </tr>
        `;
    });

    html += "</table>";

    output.innerHTML = html;
    output.dataset.text = plainText;
}

async function uploadFile() {

    const file = document.getElementById("fileInput").files[0];

    const formData = new FormData();

    formData.append("file", file);
    formData.append(
        "language",
        document.getElementById("language").value
    );

    const response = await fetch("/upload", {
        method: "POST",
        body: formData
    });

    const data = await response.json();

    currentRows = data.rows;

    createSummary(data.summary);

    createTable(data.rows);

    preview.src = data.image + "?t=" + Date.now();
}

function copyText() {

    navigator.clipboard.writeText(
        output.dataset.text
    );

    alert("Text copied!");
}

function downloadText() {

    const blob = new Blob(
        [output.dataset.text],
        { type: "text/plain" }
    );

    const link = document.createElement("a");

    link.href = URL.createObjectURL(blob);

    link.download = "ocr_result.txt";

    link.click();
}

async function downloadExcel() {

    const response = await fetch("/download_excel", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            rows: currentRows
        })

    });

    const blob = await response.blob();

    const link = document.createElement("a");

    link.href = URL.createObjectURL(blob);

    link.download = "OCR_Result.xlsx";

    link.click();

    URL.revokeObjectURL(link.href);
}

document.getElementById("fileInput").addEventListener("change", e => {

    const file = e.target.files[0];

    if (!file) return;

    preview.src = URL.createObjectURL(file);
    preview.style.display = "block";

});

// Shows a loading screen around the existing uploadFile() in script.js
const runUpload = uploadFile;
const overlay = document.getElementById("loading");

uploadFile = async function () {
    if (!document.getElementById("fileInput").files.length) {
        alert("Please choose a file first.");
        return;
    }
    overlay.hidden = false;
    try {
        await runUpload();
    } catch (error) {
        console.error(error);
        alert("Text extraction failed. Check the terminal for details.");
    } finally {
        overlay.hidden = true;
    }
};
