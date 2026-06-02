function alternarTema() {
	if (window.alternarTemaGlobal) return window.alternarTemaGlobal();
}

function inicializarTema() {
	if (window.inicializarTemaGlobal) return window.inicializarTemaGlobal();
}

const observadorRevelacao = new IntersectionObserver(
	(entries) => {
		entries.forEach((entry, indice) => {
			if (entry.isIntersecting) {
				setTimeout(() => {
					entry.target.classList.add("visivel");
				}, indice * 80);
			}
		});
	},
	{
		threshold: 0.1,
		rootMargin: "0px 0px -50px 0px",
	},
);

document.addEventListener("DOMContentLoaded", () => {
	inicializarTema();

	document
		.querySelectorAll(".reveal, .item-passo, .cartao-categoria")
		.forEach((elemento) => {
			observadorRevelacao.observe(elemento);
		});
});

if (document.readyState === "loading") {
	document.addEventListener("DOMContentLoaded", inicializarTema);
} else {
	inicializarTema();
}

window
	.matchMedia("(prefers-color-scheme: dark)")
	.addEventListener("change", (evento) => {
		const html = document.documentElement;
		const botao = document.getElementById("botaoTema");

		if (!localStorage.getItem("tema")) {
			html.dataset.theme = evento.matches ? "dark" : "light";
			botao.textContent = evento.matches ? "🌙" : "🌑";
		}
	});

window.alternarTema = alternarTema;
