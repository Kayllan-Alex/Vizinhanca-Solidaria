const MODAL_IDS = {
	AVALIACAO: "modalAvaliacao",
	DENUNCIA: "modalDenuncia",
	ERRO: "modalErro",
};

function abrirModal(modalId) {
	const modal = document.getElementById(modalId);
	if (modal) {
		modal.classList.add("ativo");
		modal.style.display = "flex";
	}
}

function fecharModal(modalId) {
	const modal = document.getElementById(modalId);
	if (modal) {
		modal.classList.remove("ativo");
		modal.style.display = "none";
	}
}

let usuarioAvaliadoUsername = null;

function abrirModalAvaliacao(username, nomeUsuario) {
	usuarioAvaliadoUsername = username;
	const nomEl = document.getElementById("nomeUsuarioAvaliacao");
	if (nomEl) nomEl.textContent = `Avaliando: ${nomeUsuario}`;
	document
		.querySelectorAll("#seletorEstrelas .estrela")
		.forEach((s) => s.classList.remove("ativa"));
	const nota = document.getElementById("notaAvaliacao");
	if (nota) nota.value = "";
	const com = document.getElementById("comentarioAvaliacao");
	if (com) com.value = "";
	abrirModal(MODAL_IDS.AVALIACAO);
}

function fecharModalAvaliacao() {
	fecharModal(MODAL_IDS.AVALIACAO);
}

function inicializarEstrelas(containerId, inputId) {
	const container = document.getElementById(containerId);
	const input = document.getElementById(inputId);
	if (!container || !input) return;
	container.querySelectorAll(".estrela").forEach((btn) => {
		btn.addEventListener("click", () => {
			const val = parseInt(btn.dataset.valor, 10);
			input.value = val;
			container.querySelectorAll(".estrela").forEach((s, i) => {
				s.classList.toggle("ativa", i < val);
			});
		});
	});
}

function mostrarErro(mensagem) {
	const el = document.getElementById("textoErro");
	if (el) el.textContent = mensagem;
	abrirModal(MODAL_IDS.ERRO);
}

function fecharModalErro() {
	fecharModal(MODAL_IDS.ERRO);
}

function abrirModalDenuncia(tipo, objetoId) {
	document.getElementById("denunciaTipo").value = tipo;
	document.getElementById("denunciaObjetoId").value = objetoId;
	document.getElementById("denunciaMotivo").value = "";
	document.getElementById("denunciaDescricao").value = "";
	abrirModal(MODAL_IDS.DENUNCIA);
}

function fecharModalDenuncia() {
	fecharModal(MODAL_IDS.DENUNCIA);
}

function getCookie(name) {
	const v = `; ${document.cookie}`.split(`; ${name}=`);
	if (v.length === 2) return v.pop().split(";").shift();
	return "";
}

document.addEventListener("DOMContentLoaded", () => {
	inicializarEstrelas("seletorEstrelas", "notaAvaliacao");

	const formAval = document.getElementById("formularioAvaliacao");
	if (formAval) {
		formAval.addEventListener("submit", async (e) => {
			e.preventDefault();
			if (!usuarioAvaliadoUsername) return;
			const formData = new FormData(formAval);
			const csrf = getCookie("csrftoken");
			if (csrf) formData.append("csrfmiddlewaretoken", csrf);
			try {
				const res = await fetch(
					`/usuario/${encodeURIComponent(usuarioAvaliadoUsername)}/avaliar/`,
					{
						method: "POST",
						body: formData,
						headers: { "X-Requested-With": "XMLHttpRequest" },
						credentials: "same-origin",
					},
				);
				const json = await res.json();
				if (json.status === "ok") {
					fecharModalAvaliacao();
					window.location.reload();
				} else {
					mostrarErro(json.mensagem || "Erro ao enviar avaliação.");
				}
			} catch {
				mostrarErro("Erro de conexão.");
			}
		});
	}

	const formDen = document.getElementById("formularioDenuncia");
	if (formDen) {
		formDen.addEventListener("submit", async (e) => {
			e.preventDefault();
			const formData = new FormData(formDen);
			const csrf = getCookie("csrftoken");
			if (csrf) formData.append("csrfmiddlewaretoken", csrf);
			try {
				const res = await fetch("/denunciar/", {
					method: "POST",
					body: formData,
					headers: { "X-Requested-With": "XMLHttpRequest" },
					credentials: "same-origin",
				});
				const json = await res.json();
				fecharModalDenuncia();
				if (json.status === "ok") {
					alert(json.mensagem);
				} else {
					mostrarErro(json.mensagem || "Não foi possível registrar.");
				}
			} catch {
				mostrarErro("Erro ao enviar denúncia.");
			}
		});
	}
});
