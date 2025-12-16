function checkSpam() {

    let text = document.getElementById("message").value.toLowerCase();

    if (text.trim() === "") {
        document.getElementById("result").innerHTML = "⚠️ Please enter a message";
        document.getElementById("result").style.color = "orange";
        return;
    }

    // Simple spam keywords (demo purpose)
    let spamWords = [
        "win", "winner", "free", "prize", "money",
        "offer", "credit", "loan", "urgent", "click"
    ];

    let isSpam = false;

    for (let word of spamWords) {
        if (text.includes(word)) {
            isSpam = true;
            break;
        }
    }

    if (isSpam) {
        document.getElementById("result").innerHTML = "🔴 This message is SPAM";
        document.getElementById("result").style.color = "red";
    } else {
        document.getElementById("result").innerHTML = "🟢 This message is HAM";
        document.getElementById("result").style.color = "green";
    }
}
