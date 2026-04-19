async function fetchRecommendations(){

    let userId = document.getElementById("userId").value

    let response = await fetch(`http://localhost:5000/recommend/${userId}`)

    let data = await response.json()

    let container = document.getElementById("recommendations")
    container.innerHTML = ""

    if(data.length === 0){
        container.innerHTML = "<p>No recommendations yet</p>"
        return
    }

    data.forEach(item=>{
        let card = document.createElement("div")
        card.className = "card"
        card.innerHTML =
            "Product ID: " + item.product_id +
            "<br>Score: " + item.score

        container.appendChild(card)
    })
}

async function loadEvents(){

    let container = document.getElementById("events")

    container.innerHTML =
        "Check PowerShell with: docker logs -f producer"

}