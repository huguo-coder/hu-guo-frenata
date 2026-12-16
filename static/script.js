// script.js - manda i dati dell'auto al server e scrive lo spazio di frenata
const modulo = document.getElementById("modulo");
const risultato = document.getElementById("risultato");

modulo.addEventListener("submit", async function (evento) {
    evento.preventDefault();

    const auto = {
        velocita_kmh: Number(document.getElementById("velocita_kmh").value),
        peso_kg: Number(document.getElementById("peso_kg").value),
        eta_pneumatici_anni: Number(document.getElementById("eta_pneumatici_anni").value)
    };

    const risposta = await fetch("/previsione", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(auto)
    });

    const dati = await risposta.json();
    risultato.textContent = "Spazio di frenata: " + dati.spazio_frenata_m + " metri";
});