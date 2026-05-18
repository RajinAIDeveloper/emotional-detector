function runEmotionAnalysis() {
    const textToAnalyze = document.getElementById("textToAnalyze").value;
    const responseArea = document.getElementById("system_response");

    responseArea.innerHTML = "Processing...";

    fetch(`/emotionDetector?textToAnalyze=${encodeURIComponent(textToAnalyze)}`)
        .then((response) => response.text())
        .then((text) => {
            responseArea.innerHTML = text;
        })
        .catch(() => {
            responseArea.innerHTML = "An error occurred. Please try again.";
        });
}