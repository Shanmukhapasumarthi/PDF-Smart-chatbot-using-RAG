function sendMessage(){

    let query = document.getElementById("query").value;

    fetch("/ask", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            query: query
        })
    })
    .then(res => res.json())
    .then(data => {
        document.getElementById("chat-box").innerHTML +=
        "<div class='bot'>" + data.answer + "</div>";
    });
}