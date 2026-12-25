const pad = document.getElementById("pad");
const screen = document.getElementById("screen");

const labels = [
    "AC", "DEL", "%", "/",
    "7", "8", "9", "*",
    "4", "5", "6", "-",
    "1", "2", "3", "+",
    "0", ".", "="
];

labels.forEach(l => {
    const b = document.createElement("button");
    b.textContent = l;
    pad.appendChild(b);
});

let expr = "";

pad.onclick = e => {
    if (e.target.tagName !== "BUTTON") return;

    const k = e.target.textContent;

    if (k === "AC") {
        expr = "";
    }
    else if (k === "DEL") {
        expr = expr.slice(0, -1);
    }
    else if (k === "=") {
        try {
            expr = String(eval(expr));
        } catch {
            expr = "";
            screen.textContent = "Error";
            return;
        }
    }
    else {
        expr += k;
    }

    screen.textContent = expr || "0";
};