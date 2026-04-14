let allPaintings = [];

fetch('/paintings')
    .then(res => res.json())
    .then(data => {
        allPaintings = data;
        displayPaintings(data);
    });

function displayPaintings(paintings) {
    const gallery = document.getElementById("gallery");
    gallery.innerHTML = "";

    paintings.forEach(p => {
        const card = document.createElement("div");
        card.className = `card ${p.style}`;

        card.innerHTML = `
            <img src="${p.image}">
            <p>${p.title}</p>
        `;

        card.onclick = () => openModal(p);

        gallery.appendChild(card);
    });
}

function filterSelection(category) {
    if (category === "all") {
        displayPaintings(allPaintings);
    } else {
        displayPaintings(allPaintings.filter(p => p.style === category));
    }
}

function openModal(p) {
    document.getElementById("modal-img").src = p.image;
    document.getElementById("modal-text").innerText = p.title + " — " + p.artist;
    document.getElementById("modal").style.display = "block";
}

function closeModal() {
    document.getElementById("modal").style.display = "none";
}