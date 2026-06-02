function getCookie(n) {
    const v = ("; " + document.cookie).split("; " + n + "=");
    if (v.length === 2) return v.pop().split(";").shift();
    return "";
}

function textoCurtidas(n) {
    return `${n} curtida${Number(n) === 1 ? "" : "s"}`;
}

async function toggleLikeDetalhe(btn) {
    const id = btn.getAttribute("data-aula-id");
    const fd = new FormData();
    const csrf = getCookie("csrftoken");
    if (csrf) fd.append("csrfmiddlewaretoken", csrf);
    try {
        const res = await fetch("/aulas/" + id + "/like/", {
            method: "POST",
            body: fd,
            headers: { "X-Requested-With": "XMLHttpRequest" },
            credentials: "same-origin",
        });
        const json = await res.json();
        if (!res.ok || !json.ok) {
            alert(json.msg || "Erro");
            return;
        }
        btn.classList.toggle("ativo", json.liked);
        btn.title = json.liked ? "Remover curtida" : "Curtir esta aula";
        document.getElementById("likeCountDetalhe").textContent =
            textoCurtidas(json.likes_count ?? 0);
        const lb = btn.querySelector(".likeLabel");
        if (lb) lb.textContent = json.liked ? "Curtiu" : "Curtir";
    } catch {
        alert("Erro de conexão.");
    }
}

function controlarYoutubeAula(funcao) {
    const iframe = document.getElementById("playerYoutubeAula");
    if (!iframe || !iframe.contentWindow) return;
    iframe.contentWindow.postMessage(
        JSON.stringify({ event: "command", func: funcao, args: [] }),
        "*",
    );
}

function abrirDenunciaAula() {
    const modal = document.getElementById("modalDenunciaAula");
    if (!modal) return;
    const fb = document.getElementById("feedbackDenunciaAula");
    if (fb) fb.textContent = "";
    modal.classList.add("ativo");
    modal.style.display = "flex";
}

function fecharDenunciaAula() {
    const modal = document.getElementById("modalDenunciaAula");
    if (!modal) return;
    modal.classList.remove("ativo");
    modal.style.display = "none";
}

document
    .getElementById("formularioDenunciaAula")
    ?.addEventListener("submit", async (event) => {
        event.preventDefault();
        const form = event.currentTarget;
        const feedback = document.getElementById("feedbackDenunciaAula");
        if (feedback) feedback.textContent = "";
        const fd = new FormData(form);
        const csrf = getCookie("csrftoken");
        if (csrf) fd.append("csrfmiddlewaretoken", csrf);
        try {
            const res = await fetch("{% url 'denunciar' %}", {
                method: "POST",
                body: fd,
                headers: { "X-Requested-With": "XMLHttpRequest" },
                credentials: "same-origin",
            });
            const json = await res.json().catch(() => ({}));
            if (!res.ok || !json.ok) {
                if (feedback) {
                    feedback.textContent =
                        json.mensagem ||
                        json.msg ||
                        "Não foi possível registrar a denúncia.";
                }
                return;
            }
            form.reset();
            fecharDenunciaAula();
            const gf = document.getElementById("feedbackAulaGlobal");
            if (gf) {
                gf.textContent =
                    json.mensagem || "Denúncia registrada com sucesso.";
            }
        } catch {
            if (feedback) feedback.textContent = "Erro ao enviar denúncia.";
        }
    });

document.addEventListener("click", (e) => {
    if (e.target?.id === "modalDenunciaAula") fecharDenunciaAula();
});

document.addEventListener("keydown", (e) => {
    if (e.key === "Escape") fecharDenunciaAula();
});

window.toggleLikeDetalhe = toggleLikeDetalhe;
window.controlarYoutubeAula = controlarYoutubeAula;
window.abrirDenunciaAula = abrirDenunciaAula;
window.fecharDenunciaAula = fecharDenunciaAula;