document.getElementById("formMutuelle").addEventListener("submit", async function(e) {
  e.preventDefault();

  const formData = new FormData(this);

  try {
    const response = await fetch('/calculer', {
      method: 'POST',
      body: formData
    });

    if (!response.ok) {
      throw new Error("Erreur serveur " + response.status);
    }

    const data = await response.json();

    const resultDiv = document.getElementById("result");
    const messageP = document.getElementById("message");
    const detailP = document.getElementById("detail");

    messageP.textContent = `Montant estimé des mensualités : ${data.mensualite} €`;
    detailP.textContent = data.detail || "";

    resultDiv.classList.add("show");
    resultDiv.scrollIntoView({ behavior: "smooth" });

  } catch (error) {
    console.error("Erreur:", error);
    alert("Une erreur est survenue lors du calcul.\nVérifiez la console pour plus de détails.");
  }
});