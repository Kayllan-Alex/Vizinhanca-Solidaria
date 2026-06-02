function alternarTema() {
	if (window.alternarTemaGlobal) return window.alternarTemaGlobal();
}
function inicializarTema() {
	if (window.inicializarTemaGlobal) return window.inicializarTemaGlobal();
}

function marcarAbaVisual(aba) {
	document.querySelectorAll(".abas .aba").forEach((a) => {
		a.classList.toggle("ativa", a.getAttribute("data-aba") === aba);
	});
}

function mostrarFormulario(aba) {
	const formularioEntrar    = document.getElementById("formulario-entrar");
	const formularioCadastrar = document.getElementById("formulario-cadastrar");
	[formularioEntrar, formularioCadastrar].forEach((f) => {
		if (!f) return;
		f.classList.remove("ativo", "ativa");
	});
	if (aba === "entrar") {
		formularioEntrar?.classList.add("ativo");
	} else {
		formularioCadastrar?.classList.add("ativo");
	}
}

function mudarAba(aba) {
	marcarAbaVisual(aba);
	mostrarFormulario(aba);
}

const _CORES_FORCA = ["#e74c3c", "#e67e22", "#f1c40f", "#7aad6e"];

function _calcularForcaSenha(v) {
	let p = 0;
	if (v.length >= 6) p++;
	if (v.length >= 10) p++;
	if (/[A-Z]/.test(v) && /[0-9]/.test(v)) p++;
	if (/[^A-Za-z0-9]/.test(v)) p++;
	return p;
}

function _calcularForcaChave(v) {
	let p = 0;
	if (v.length >= 3) p++;
	if (v.length >= 6) p++;
	if (v.length >= 10) p++;
	if (v.length >= 14 || (v.length >= 8 && /\s/.test(v))) p++;
	return p;
}

function _aplicarBarra(prefixo, pontuacao) {
	for (let i = 1; i <= 4; i++) {
		const seg = document.getElementById(`${prefixo}-s${i}`);
		if (!seg) continue;
		seg.style.background =
			i <= pontuacao
				? _CORES_FORCA[Math.max(0, pontuacao - 1)]
				: "var(--borda-entrada)";
	}
}

function _setTexto(id, texto, cor) {
	const el = document.getElementById(id);
	if (!el) return;
	el.textContent = texto;
	el.style.color  = cor || "";
}

function _validarSenha() {
	const val = document.getElementById("entradaSenha")?.value ?? "";
	const p   = _calcularForcaSenha(val);

	_aplicarBarra("senha", val ? p : 0);

	const rotulos = ["Muito fraca", "Fraca", "Média", "Forte"];
	_setTexto(
		"senhaTexto",
		val ? (rotulos[p - 1] ?? "Muito fraca") : "",
		val ? _CORES_FORCA[Math.max(0, p - 1)] : ""
	);

	_validarConfirmacao();
	_atualizarBotao();
}

function _validarConfirmacao() {
	const senha    = document.getElementById("entradaSenha")?.value ?? "";
	const confirma = document.getElementById("id_password2")?.value ?? "";

	if (!confirma) {
		_aplicarBarra("confirm", 0);
		_setTexto("confirmTexto", "", "");
		_atualizarBotao();
		return false;
	}

	if (confirma === senha) {
		_aplicarBarra("confirm", 4);
		_setTexto("confirmTexto", "Senhas coincidem ✓", "#7aad6e");
		_atualizarBotao();
		return true;
	}

	let match = 0;
	for (let i = 0; i < confirma.length; i++) {
		if (confirma[i] === senha[i]) match++;
		else break;
	}

	const segs = senha.length > 0
		? Math.min(3, Math.floor((match / senha.length) * 4))
		: 0;

	for (let i = 1; i <= 4; i++) {
		const seg = document.getElementById(`confirm-s${i}`);
		if (!seg) continue;
		seg.style.background = i <= segs ? "#e74c3c" : "var(--borda-entrada)";
	}
	_setTexto("confirmTexto", "Senhas não coincidem", "#e74c3c");
	_atualizarBotao();
	return false;
}

function _validarChave() {
	const val = document.getElementById("id_chave_recuperacao")?.value ?? "";
	const p   = _calcularForcaChave(val);

	_aplicarBarra("chave", val ? p : 0);

	const rotulos = ["Muito curta", "Curta", "Razoável", "Boa"];
	_setTexto(
		"chaveTexto",
		val ? (rotulos[p - 1] ?? "Muito curta") : "",
		val ? _CORES_FORCA[Math.max(0, p - 1)] : ""
	);

	_atualizarBotao();
}

function _atualizarBotao() {
	const btn = document.getElementById("btnCadastrar");
	if (!btn) return;

	const senhaVal   = document.getElementById("entradaSenha")?.value          ?? "";
	const confirmVal = document.getElementById("id_password2")?.value          ?? "";
	const chaveVal   = document.getElementById("id_chave_recuperacao")?.value  ?? "";

	const senhaForte    = _calcularForcaSenha(senhaVal) >= 4;
	const confirmOk     = confirmVal === senhaVal && confirmVal.length > 0;
	const chaveRazoavel = _calcularForcaChave(chaveVal) >= 3;

	btn.disabled = !(senhaForte && confirmOk && chaveRazoavel);
}

function verificarForca(valor) {
	_aplicarBarra("senha", valor ? _calcularForcaSenha(valor) : 0);
}

function getCookie(name) {
	const v = `; ${document.cookie}`.split(`; ${name}=`);
	if (v.length === 2) return v.pop().split(";").shift();
	return "";
}

function initPreviewCadastro() {
	const input = document.getElementById("id_foto_perfil");
	const wrap  = document.getElementById("previewCadastroWrap");
	const img   = document.getElementById("previewCadastroImg");
	const btn   = document.getElementById("previewCadastroRemover");
	if (!input || !wrap || !img) return;

	input.addEventListener("change", () => {
		if (input.files && input.files[0]) {
			img.src     = URL.createObjectURL(input.files[0]);
			wrap.hidden = false;
		}
	});
	btn?.addEventListener("click", () => {
		input.value = "";
		img.removeAttribute("src");
		wrap.hidden = true;
	});
}

function initModalRecuperar() {
	const modal      = document.getElementById("modalRecuperar");
	const abrir      = document.getElementById("abrirModalRecuperar");
	const recErro    = document.getElementById("recErro");
	const recOk      = document.getElementById("recOk");
	const passoNova  = document.getElementById("passoNovaSenha");
	const btnValidar = document.getElementById("recBtnValidar");
	const btnSalvar  = document.getElementById("recBtnSalvar");
	const recLogin   = document.getElementById("rec_login");
	const recChave   = document.getElementById("rec_chave");
	const recP1      = document.getElementById("rec_p1");
	const recP2      = document.getElementById("rec_p2");

	function limparMsgs() {
		if (recErro) { recErro.hidden = true; recErro.textContent = ""; }
		if (recOk)   { recOk.hidden   = true; recOk.textContent   = ""; }
	}

	function fechar() {
		if (!modal) return;
		modal.hidden = true;
		limparMsgs();
		if (passoNova)  passoNova.hidden  = true;
		if (btnSalvar)  btnSalvar.hidden  = true;
		if (btnValidar) btnValidar.hidden = false;
		if (recLogin)   recLogin.value    = "";
		if (recChave)   recChave.value    = "";
		if (recP1)      recP1.value       = "";
		if (recP2)      recP2.value       = "";
	}

	function abrirModal() {
		if (!modal) return;
		modal.hidden = false;
		limparMsgs();
		if (passoNova)  passoNova.hidden  = true;
		if (btnSalvar)  btnSalvar.hidden  = true;
		if (btnValidar) btnValidar.hidden = false;
	}

	abrir?.addEventListener("click", abrirModal);
	modal?.querySelector(".modal-recuperar-backdrop")?.addEventListener("click", fechar);
	modal?.querySelectorAll("button[data-fecha-modal]").forEach((el) => {
		el.addEventListener("click", () => fechar());
	});

	btnValidar?.addEventListener("click", async () => {
		limparMsgs();
		const fd   = new FormData();
		const csrf = getCookie("csrftoken");
		if (csrf) fd.append("csrfmiddlewaretoken", csrf);
		fd.append("login", (recLogin?.value || "").trim());
		fd.append("chave", (recChave?.value || "").trim());
		try {
			const res  = await fetch("/conta/recuperar/validar/", {
				method: "POST",
				body: fd,
				headers: {
					"X-Requested-With": "XMLHttpRequest",
					"X-CSRFToken": csrf,
				},
				credentials: "same-origin",
			});
			const json = await res.json().catch(() => ({}));
			if (!json.ok) {
				if (recErro) { recErro.textContent = json.msg || "Não foi possível validar."; recErro.hidden = false; }
				return;
			}
			if (passoNova)  passoNova.hidden  = false;
			if (btnSalvar)  btnSalvar.hidden  = false;
			if (btnValidar) btnValidar.hidden = true;
			if (recOk)      { recOk.textContent = "Chave confirmada. Defina a nova senha abaixo."; recOk.hidden = false; }
		} catch {
			if (recErro) { recErro.textContent = "Erro de conexão."; recErro.hidden = false; }
		}
	});

	btnSalvar?.addEventListener("click", async () => {
		limparMsgs();
		const p1 = recP1?.value || "";
		const p2 = recP2?.value || "";
		if (p1 !== p2) {
			if (recErro) { recErro.textContent = "As senhas não coincidem."; recErro.hidden = false; }
			return;
		}
		const fd   = new FormData();
		const csrf = getCookie("csrftoken");
		if (csrf) fd.append("csrfmiddlewaretoken", csrf);
		fd.append("login",     (recLogin?.value || "").trim());
		fd.append("chave",     (recChave?.value || "").trim());
		fd.append("password1", p1);
		fd.append("password2", p2);
		try {
			const res  = await fetch("/conta/recuperar/redefinir/", {
				method: "POST",
				body: fd,
				headers: { "X-Requested-With": "XMLHttpRequest" },
				credentials: "same-origin",
			});
			const json = await res.json().catch(() => ({}));
			if (!json.ok) {
				if (recErro) { recErro.textContent = json.msg || "Erro ao redefinir."; recErro.hidden = false; }
				return;
			}
			if (recOk) { recOk.textContent = json.msg || "Senha alterada."; recOk.hidden = false; }
			setTimeout(() => { fechar(); mudarAba("entrar"); }, 2000);
		} catch {
			if (recErro) { recErro.textContent = "Erro de conexão."; recErro.hidden = false; }
		}
	});
}

document.addEventListener("DOMContentLoaded", () => {
	inicializarTema();

	let initial = "entrar";
	try {
		if (window.__VS_INITIAL_TAB__ === "cadastrar") initial = "cadastrar";
	} catch (e) {}
	mudarAba(initial);

	document.querySelectorAll(".abas .aba").forEach((b) => {
		b.addEventListener("click", () => {
			const aba = b.getAttribute("data-aba");
			if (aba) mudarAba(aba);
		});
	});

	document.getElementById("entradaSenha")?.addEventListener("input", _validarSenha);
	document.getElementById("id_password2")?.addEventListener("input", _validarConfirmacao);
	document.getElementById("id_chave_recuperacao")?.addEventListener("input", _validarChave);

	initPreviewCadastro();
	initModalRecuperar();
});

window.matchMedia("(prefers-color-scheme: dark)").addEventListener("change", (evento) => {
	const html  = document.documentElement;
	const botao = document.getElementById("botaoTema");
	if (!localStorage.getItem("tema")) {
		html.dataset.theme = evento.matches ? "dark" : "light";
		if (botao) botao.textContent = evento.matches ? "🌙" : "🌑";
	}
});

const telefoneInput = document.getElementById("id_telefone");
if (telefoneInput) {
	telefoneInput.addEventListener("input", function (e) {
		let valor = e.target.value.replace(/\D/g, "");
		if (valor.length > 11) valor = valor.slice(0, 11);
		if (valor.length > 2) {
			const ddd    = valor.slice(0, 2);
			const numero = valor.slice(2);
			valor = numero.length > 5
				? `${ddd} ${numero.slice(0, 5)}-${numero.slice(5)}`
				: `${ddd} ${numero}`;
		}
		e.target.value = valor;
	});
}

window.alternarTema   = alternarTema;
window.mudarAba       = mudarAba;
window.verificarForca = verificarForca;