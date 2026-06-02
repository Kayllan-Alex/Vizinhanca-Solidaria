function inicializarTemaGlobal() {
	const html = document.documentElement;
	const temaSalvo = localStorage.getItem("tema");

	if (temaSalvo) {
		html.dataset.theme = temaSalvo;
	} else {
		const prefereDark = window.matchMedia(
			"(prefers-color-scheme: dark)",
		).matches;
		html.dataset.theme = prefereDark ? "dark" : "light";
		localStorage.setItem("tema", prefereDark ? "dark" : "light");
	}

	atualizarBotaoTema();

	document
		.querySelectorAll(
			".containerAlertas .alerta, .bloco-mensagens-login .mensagem-alerta",
		)
		.forEach((el) => {
			setTimeout(() => {
				try {
					el.remove();
				} catch (e) {}
			}, 3000);
		});
}

function atualizarBotaoTema() {
	const botao = document.getElementById("botaoTema");
	if (botao) {
		const tema = document.documentElement.dataset.theme || "dark";
		botao.textContent = tema === "light" ? "🌑" : "🌙";
		botao.setAttribute(
			"aria-label",
			tema === "light" ? "Ativar modo escuro" : "Ativar modo claro",
		);
	}
}

function alternarTemaGlobal() {
	const html = document.documentElement;
	const tema = html.dataset.theme || "dark";
	const novoTema = tema === "dark" ? "light" : "dark";
	html.dataset.theme = novoTema;
	localStorage.setItem("tema", novoTema);
	atualizarBotaoTema();
}

if (document.readyState === "loading") {
	document.addEventListener("DOMContentLoaded", inicializarTemaGlobal);
} else {
	inicializarTemaGlobal();
}

window
	.matchMedia("(prefers-color-scheme: dark)")
	.addEventListener("change", (evento) => {
		if (!localStorage.getItem("tema")) {
			document.documentElement.dataset.theme = evento.matches
				? "dark"
				: "light";
			atualizarBotaoTema();
		}
	});

window.alternarTemaGlobal = alternarTemaGlobal;
