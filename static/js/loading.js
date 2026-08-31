function escapeHtml(text) {
    return text
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/>/g, "&gt;");
}

function createDiff(before, after) {

    const beforeLines = before.split("\n");
    const afterLines = after.split("\n");

    let html = "";

    const max = Math.max(beforeLines.length, afterLines.length);

    for (let i = 0; i < max; i++) {

        const oldLine = beforeLines[i] || "";
        const newLine = afterLines[i] || "";

        if (oldLine === newLine) {

            html += `
            <div class="diff-line same">
                ${escapeHtml(oldLine)}
            </div>`;
        }

        else {

            if (oldLine !== "") {

                html += `
                <div class="diff-line removed">
                    - ${escapeHtml(oldLine)}
                </div>`;
            }

            if (newLine !== "") {

                html += `
                <div class="diff-line added">
                    + ${escapeHtml(newLine)}
                </div>`;
            }

        }

    }

    return html;
}