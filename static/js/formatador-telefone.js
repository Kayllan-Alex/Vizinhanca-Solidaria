
function formatarTelefone(valor) {
	if (!valor) return "";

	let apenas_numeros = valor.replace(/\D/g, "");

	apenas_numeros = apenas_numeros.substring(0, 11);

	if (apenas_numeros.length < 2) {
		return apenas_numeros;
	}

	if (apenas_numeros.length < 7) {
		return `(${apenas_numeros.substring(0, 2)}) ${apenas_numeros.substring(2)}`;
	}

	return `(${apenas_numeros.substring(0, 2)}) ${apenas_numeros.substring(2, 7)}-${apenas_numeros.substring(7)}`;
}

function inicializarFormatadorTelefone() {
	const inputsTelefone = document.querySelectorAll(
		'input[type="tel"], input[name="telefone"], input[name="telefone_contato"], input[id$="telefone"]',
	);

	inputsTelefone.forEach((input) => {
		if (input.value) {
			input.value = formatarTelefone(input.value);
		}
		input.addEventListener("input", function (e) {
			const posicaoCursor = this.selectionStart;

			const valorFormatado = formatarTelefone(this.value);
			this.value = valorFormatado;

			if (
				posicaoCursor === this.value.length - 1 ||
				posicaoCursor === this.value.length
			) {
				this.selectionStart = this.selectionEnd = this.value.length;
			}
		});

		input.addEventListener("keypress", function (e) {
			if (!/[0-9]/.test(e.key)) {
				e.preventDefault();
			}
		});

		input.addEventListener("keydown", function (e) {
			const chavePermitidas = [
				"Backspace",
				"Delete",
				"ArrowLeft",
				"ArrowRight",
				"Tab",
			];
			if (!chavePermitidas.includes(e.key)) {
				if (!/[0-9]/.test(e.key) && !e.ctrlKey && !e.metaKey) {
					e.preventDefault();
				}
			}
		});
	});
}

if (document.readyState === "loading") {
	document.addEventListener("DOMContentLoaded", inicializarFormatadorTelefone);
} else {
	inicializarFormatadorTelefone();
}

const observer = new MutationObserver(function (mutations) {
	inicializarFormatadorTelefone();
});

observer.observe(document.body, {
	childList: true,
	subtree: true,
});
