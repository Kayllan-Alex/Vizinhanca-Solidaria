const botaoTema = document.getElementById("botaoTema");

const VS_TIPOS_ANUNCIO = [
	{ v: "doacao", l: "Doação" },
	{ v: "emprestimo", l: "Empréstimo" },
];

function popularSelectTipo() {
	const cat = document.getElementById("categoria")?.value || "";
	const sel = document.getElementById("tipo");
	if (!sel) return;
	const prev = sel.value;
	const permitidos = ["doacao", "emprestimo"];
	sel.innerHTML =
		'<option value="">Selecione</option>' +
		VS_TIPOS_ANUNCIO.filter((t) => permitidos.includes(t.v))
			.map((t) => `<option value="${t.v}">${t.l}</option>`)
			.join("");
	if (permitidos.includes(prev)) sel.value = prev;
	else sel.value = "";
}

function trocarSecao(nomeDaSecao) {
	document.querySelectorAll(".secao").forEach((secao) => {
		secao.classList.remove("ativa");
		secao.style.display = "none";
	});

	const secaoAlvo = document.querySelector(
		`section[data-secao="${nomeDaSecao}"]`,
	);
	if (secaoAlvo) {
		secaoAlvo.style.display = "block";
		secaoAlvo.classList.add("ativa");
	}

	try {
		sessionStorage.setItem("secaoPrincipal", nomeDaSecao);
	} catch {}

	atualizarBotoesNav(nomeDaSecao);
	window.scrollTo({ top: 0, behavior: "smooth" });
}

function atualizarBotoesNav(nomeDaSecao) {
	document.querySelectorAll(".botaoNav, .botaoNavMobile").forEach((btn) => {
		btn.classList.toggle(
			"ativo",
			btn.getAttribute("data-secao") === nomeDaSecao,
		);
	});
}

document.addEventListener("DOMContentLoaded", () => {
	inicializarTemaGlobal();

	document.querySelectorAll(".botaoNav, .botaoNavMobile").forEach((btn) => {
		btn.addEventListener("click", function (e) {
			e.preventDefault();
			trocarSecao(this.getAttribute("data-secao"));
		});
	});

	const params = new URLSearchParams(window.location.search);
	const secaoUrl = params.get("secao");
	let secaoInicial = secaoUrl;
	if (!secaoInicial) {
		try {
			secaoInicial = sessionStorage.getItem("secaoPrincipal");
		} catch {
			secaoInicial = null;
		}
	}
	if (
		secaoInicial &&
		document.querySelector(`section[data-secao="${secaoInicial}"]`)
	) {
		trocarSecao(secaoInicial);
	} else {
		const secaoInicio = document.querySelector('section[data-secao="inicio"]');
		if (secaoInicio) {
			secaoInicio.style.display = "block";
			secaoInicio.classList.add("ativa");
		}
		document.querySelector(".botaoNav")?.classList.add("ativo");
		document.querySelector(".botaoNavMobile")?.classList.add("ativo");
	}

	inicializarFormularioEdicao();
	inicializarFormularioEdicaoAula();
	inicializarFormularioDenuncia();
	initAbasPublicar();
	const catSel = document.getElementById("categoria");
	const tipoSel = document.getElementById("tipo");
	document.querySelectorAll(".botaoCategoria").forEach((btn) => {
		btn.addEventListener("click", (e) => {
			document
				.querySelectorAll(".botaoCategoria")
				.forEach((b) => b.classList.remove("ativo"));
			btn.classList.add("ativo");
			if (catSel) catSel.value = btn.getAttribute("data-cat") || "";
			popularSelectTipo();
			atualizarCampos();
		});
	});
	if (catSel) {
		catSel.addEventListener("change", () => {
			popularSelectTipo();
			atualizarCampos();
		});
	}
	if (tipoSel) tipoSel.addEventListener("change", atualizarCampos);
	popularSelectTipo();
	atualizarCampos();

	document.querySelectorAll(".containerAlertas .alerta").forEach((a) => {
		setTimeout(() => {
			try {
				a.remove();
			} catch {}
		}, 3000);
	});
});

function initAbasPublicar() {
	document.querySelectorAll(".botaoAbaPublicar").forEach((btn) => {
		btn.addEventListener("click", () => {
			const tipo = btn.getAttribute("data-publicar");
			document.querySelectorAll(".botaoAbaPublicar").forEach((b) => {
				const ativo = b === btn;
				b.classList.toggle("ativo", ativo);
				b.setAttribute("aria-selected", ativo ? "true" : "false");
			});
			const pa = document.getElementById("painelPublicarAnuncio");
			const pl = document.getElementById("painelPublicarAula");
			if (pa) pa.hidden = tipo !== "anuncio";
			if (pl) pl.hidden = tipo !== "aula";
		});
	});
}

function trocarAba(nomeDaAba, elemento) {
	const secaoPai = elemento.closest(".secao");
	if (!secaoPai) return;

	secaoPai.querySelectorAll(".conteudoAba").forEach((aba) => {
		aba.classList.remove("ativo");
		aba.style.display = "none";
	});

	const abaAlvo = secaoPai.querySelector(`#aba-${nomeDaAba}`);
	if (abaAlvo) {
		abaAlvo.style.display = "block";
		abaAlvo.classList.add("ativo");
	}

	secaoPai.querySelectorAll(".botaoAba").forEach((btn) => {
		btn.classList.toggle("ativo", btn === elemento);
	});
}

const MODAL_IDS = {
	CONTATO: "modalContato",
	DELETAR: "modalDeletar",
	EDICAO: "modalEdicao",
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

function abrirModalDeletar(idDoAnuncio, titulo) {
	const modal = document.getElementById("modalDeletar");
	if (!modal) return;
	document.getElementById("deleteModalHeading").textContent = "Deletar Anúncio";
	document.getElementById("tituloDelete").textContent = titulo;
	document.getElementById("formularioDeletar").action =
		`/anuncio/${idDoAnuncio}/deletar/`;
	abrirModal(MODAL_IDS.DELETAR);
}

function fecharModalDeletar() {
	fecharModal(MODAL_IDS.DELETAR);
}

function abrirModalDeletarAula(idDaAula, titulo) {
	const modal = document.getElementById("modalDeletar");
	if (!modal) return;
	document.getElementById("deleteModalHeading").textContent = "Deletar Aula";
	document.getElementById("tituloDelete").textContent = titulo;
	document.getElementById("formularioDeletar").action =
		`/aulas/${idDaAula}/deletar/`;
	abrirModal(MODAL_IDS.DELETAR);
}

function fecharModalEdicaoAula() {
	fecharModal("modalEdicaoAula");
}

function abrirModalEdicaoAula(idAula) {
	fetch(`/aulas/${idAula}/dados/`)
		.then((res) => {
			if (!res.ok) throw new Error(`Erro HTTP: ${res.status}`);
			return res.json();
		})
		.then((dados) => {
			const form = document.getElementById("formularioEdicaoAula");
			if (!form) return;
			form.dataset.aulaId = idAula;
			document.getElementById("edicaoAulaTitulo").value = dados.titulo || "";
			document.getElementById("edicaoAulaDescricao").value =
				dados.descricao || "";
			document.getElementById("edicaoAulaCategoria").value =
				dados.categoria || "";
			document.getElementById("edicaoAulaConteudo").value =
				dados.conteudo || "";
			document.getElementById("edicaoAulaUrlVideo").value =
				dados.url_video || "";
			document.getElementById("edicaoAulaLocalizacao").value =
				dados.localizacao || "";
			document.getElementById("edicaoAulaHorario").value = dados.horario || "";
			abrirModal("modalEdicaoAula");
		})
		.catch(() =>
			mostrarErro("Erro ao carregar dados da aula. Tente novamente."),
		);
}

function inicializarFormularioEdicaoAula() {
	const form = document.getElementById("formularioEdicaoAula");
	if (!form) return;
	form.addEventListener("submit", async (e) => {
		e.preventDefault();
		const aulaId = form.dataset.aulaId;
		const formData = new FormData(form);
		try {
			const res = await fetch(`/aulas/${aulaId}/editar/`, {
				method: "POST",
				body: formData,
				headers: { "X-Requested-With": "XMLHttpRequest" },
				credentials: "same-origin",
			});
			const json = await res.json().catch(() => ({}));
			if (json.ok) {
				fecharModalEdicaoAula();
				mostrarNotificacao(json.mensagem || "Aula atualizada.", "success");
				const titulo = formData.get("titulo");
				document.querySelectorAll(".itemAula").forEach((item) => {
					const btnEditar = item.querySelector(
						`[onclick*="abrirModalEdicaoAula(${aulaId})"]`,
					);
					if (btnEditar) {
						item.querySelector("h3").textContent = titulo;
					}
				});
			} else {
				mostrarErro(json.mensagem || "Erro ao salvar a aula.");
			}
		} catch {
			mostrarErro("Erro de conexão. Tente novamente.");
		}
	});
}

function togglePrivacidadeAula(id) {
	if (!id) return;
	const fd = new FormData();
	const csrf = getCookie("csrftoken");
	if (csrf) fd.append("csrfmiddlewaretoken", csrf);
	fetch(`/aulas/${id}/toggle-privacidade/`, {
		method: "POST",
		body: fd,
		headers: { "X-Requested-With": "XMLHttpRequest" },
		credentials: "same-origin",
	})
		.then((res) => res.json().catch(() => ({})))
		.then((json) => {
			if (!json.ok) {
				mostrarErro(json.msg || "Não foi possível atualizar a aula.");
				return;
			}
			mostrarNotificacao("Privacidade da aula atualizada.", "success");
			setTimeout(() => location.reload(), 400);
		})
		.catch(() => mostrarErro("Erro de conexão."));
}

function togglePrivacidadeAnuncio(id) {
	if (!id) return;
	const fd = new FormData();
	const csrf = getCookie("csrftoken");
	if (csrf) fd.append("csrfmiddlewaretoken", csrf);
	fetch(`/anuncio/${id}/toggle-privacidade/`, {
		method: "POST",
		body: fd,
		headers: { "X-Requested-With": "XMLHttpRequest" },
		credentials: "same-origin",
	})
		.then((res) => res.json().catch(() => ({})))
		.then((json) => {
			if (!json.ok) {
				mostrarErro(json.msg || "Não foi possível atualizar o anúncio.");
				return;
			}
			mostrarNotificacao("Privacidade do anúncio atualizada.", "success");
			setTimeout(() => location.reload(), 400);
		})
		.catch(() => mostrarErro("Erro de conexão."));
}

window.togglePrivacidadeAnuncio = togglePrivacidadeAnuncio;

function abrirModalEdicao(idDoAnuncio, tipoKey, categoriaKey) {
	fetch(`/anuncio/${idDoAnuncio}/dados/`)
		.then((res) => {
			if (!res.ok) throw new Error(`Erro HTTP: ${res.status}`);
			return res.json();
		})
		.then((dados) => {
			const inputCat = document.getElementById("edicaoCategoria");
			const inputTipo = document.getElementById("edicaoTipo");
			if (inputCat) inputCat.value = dados.categoria || categoriaKey || "";
			if (inputTipo) inputTipo.value = dados.tipo || tipoKey || "";
			document.getElementById("edicaoTitulo").value = dados.titulo || "";
			document.getElementById("edicaoDescricao").value = dados.descricao || "";
			document.getElementById("edicaoLocalizacao").value =
				dados.localizacao || "";
			document.getElementById("edicaoTelefone").value =
				dados.telefone_contato || "";

			const form = document.getElementById("formularioEdicao");
			form.dataset.anuncioId = idDoAnuncio;

			const container = document.getElementById("camposDinamicosEdicao");
			container.innerHTML = "";

			const cat = (categoriaKey || dados.categoria || "").toLowerCase();
			const tipo = (tipoKey || dados.tipo || "").toLowerCase();

			if (cat === "alimento") {
				adicionarCampoEdicao(
					container,
					"data_validade",
					"Data de Validade",
					"date",
					dados.data_validade || "",
				);
				adicionarCampoEdicao(
					container,
					"marca_alimento",
					"Marca do Alimento",
					"text",
					dados.marca_alimento || "",
				);
			}
			if (cat === "roupa") {
				adicionarCampoEdicao(
					container,
					"tamanho_roupa",
					"Tamanho",
					"text",
					dados.tamanho_roupa || "",
				);
				adicionarCampoEdicao(
					container,
					"tecido_roupa",
					"Tecido / composição",
					"text",
					dados.tecido_roupa || "",
				);
				adicionarCampoEdicao(
					container,
					"marca_roupa",
					"Marca",
					"text",
					dados.marca_roupa || "",
				);
				adicionarCampoEdicao(
					container,
					"nivel_desgaste_roupa",
					"Nível de desgaste",
					"text",
					dados.extra_campos?.nivel_desgaste || "",
				);
			}
			if (cat === "aula") {
				adicionarCampoEdicao(
					container,
					"url_material",
					"Link (vídeo ou material)",
					"url",
					dados.url_material || "",
				);
			}
			if (tipo === "emprestimo") {
				adicionarCampoEdicao(
					container,
					"dias_emprestimo",
					"Dias de Empréstimo",
					"number",
					dados.dias_emprestimo || "",
				);
			}

			if (cat === "ferramenta") {
				adicionarCampoEdicao(
					container,
					"marca_ferramenta",
					"Marca",
					"text",
					dados.extra_campos?.marca || "",
				);
				adicionarCampoEdicao(
					container,
					"desgaste_ferramenta",
					"Desgaste",
					"text",
					dados.extra_campos?.desgaste || "",
				);
				adicionarCampoEdicao(
					container,
					"condicao_ferramenta",
					"Condição",
					"text",
					dados.extra_campos?.condicao || "",
				);
			}

			if (cat === "livro") {
				adicionarCampoEdicao(
					container,
					"autor_livro",
					"Autor",
					"text",
					dados.extra_campos?.autor || "",
				);
				adicionarCampoEdicao(
					container,
					"estado_livro",
					"Estado",
					"text",
					dados.extra_campos?.estado || "",
				);
				adicionarCampoEdicao(
					container,
					"edicao_livro",
					"Edição",
					"text",
					dados.extra_campos?.edicao || "",
				);
			}

			if (cat === "eletronico") {
				adicionarCampoEdicao(
					container,
					"marca_eletronico",
					"Marca",
					"text",
					dados.extra_campos?.marca || "",
				);
				adicionarCampoEdicao(
					container,
					"estado_funcionamento",
					"Estado de funcionamento",
					"text",
					dados.extra_campos?.estado_funcionamento || "",
				);
				adicionarCampoEdicao(
					container,
					"acessorios_eletronico",
					"Acessórios",
					"text",
					dados.extra_campos?.acessorios || "",
				);
			}

			if (cat === "outro") {
				adicionarCampoEdicao(
					container,
					"campo_outro_1",
					"Detalhe",
					"text",
					dados.extra_campos?.detalhe || "",
				);
			}

			form.dataset.anuncioAtivo = dados.ativo ? "1" : "0";
			const btnPriv = document.getElementById("btnPrivadoToggle");
			if (btnPriv)
				btnPriv.textContent = dados.ativo ? "Privado" : "Tornar público";

			abrirModal(MODAL_IDS.EDICAO);
		})
		.catch(() =>
			mostrarErro("Erro ao carregar dados do anúncio. Tente novamente."),
		);
}

function adicionarCampoEdicao(container, nome, label, tipo, valor) {
	const div = document.createElement("div");
	div.className = "grupoFormulario";
	const id = `edicao_${nome}`;
	let extra = "";
	if (tipo === "number") extra = ' step="0.01" min="0"';
	const v = String(valor ?? "").replace(/"/g, "&quot;");
	div.innerHTML = `<label for="${id}">${label}</label><input type="${tipo}" id="${id}" name="${nome}" value="${v}"${extra}>`;
	container.appendChild(div);
}

function inicializarFormularioEdicao() {
	const form = document.getElementById("formularioEdicao");
	if (!form) return;

	form.addEventListener("submit", async (e) => {
		e.preventDefault();
		const anuncioId = form.dataset.anuncioId;
		const formData = new FormData(form);

		try {
			const res = await fetch(`/anuncio/${anuncioId}/editar/`, {
				method: "POST",
				body: formData,
				headers: { "X-Requested-With": "XMLHttpRequest" },
				credentials: "same-origin",
			});
			const raw = await res.text();
			let json;
			try {
				json = JSON.parse(raw);
			} catch {
				mostrarErro(
					"Resposta inesperada do servidor. Tente recarregar a página.",
				);
				return;
			}

			if (json.status === "ok") {
				fecharModal(MODAL_IDS.EDICAO);
				mostrarNotificacao(json.mensagem, "success");
				const titulo = formData.get("titulo");
				document.querySelectorAll(".itemAnuncio").forEach((item) => {
					const btnEditar = item.querySelector(
						`[onclick*="abrirModalEdicao(${anuncioId},"]`,
					);
					if (btnEditar) {
						item.querySelector("h3").textContent = titulo;
					}
				});
			} else {
				const errMsg = json.mensagem || "Erro ao salvar.";
				if (json.errors) {
					try {
						const errs = json.errors;
						const parts = [];
						for (const field in errs) {
							const v = errs[field];
							if (Array.isArray(v)) parts.push(`${field}: ${v.join(", ")}`);
							else parts.push(`${field}: ${v}`);
						}
						const text = parts.join(" | ") || errMsg;
						console.error("Erros no formulário de edição:", errs);
						mostrarErro(text);
					} catch (e) {
						mostrarErro(errMsg);
					}
				} else {
					mostrarErro(errMsg);
				}
			}
		} catch {
			mostrarErro("Erro de conexão. Tente novamente.");
		}
	});
}

function fecharModalEdicao() {
	fecharModal(MODAL_IDS.EDICAO);
}

function filtrarAnuncios(categoria, botao) {
	document
		.querySelectorAll(".botaoFiltro")
		.forEach((btn) => btn.classList.remove("ativo"));
	if (botao) botao.classList.add("ativo");

	document.querySelectorAll("[data-categoria]").forEach((card) => {
		const deveExibir =
			categoria === "tudo" || card.getAttribute("data-categoria") === categoria;
		card.style.display = deveExibir ? "flex" : "none";
		card.style.opacity = deveExibir ? "1" : "0";
	});
}

function visualizarImagem(input) {
	const preview = document.getElementById("previewImagem");
	const wrap = document.getElementById("wrapPreviewAnuncio");
	if (!preview) return;
	preview.innerHTML = "";
	if (wrap) wrap.classList.remove("mostrar-preview");
	if (input.files && input.files[0]) {
		const reader = new FileReader();
		reader.onload = (e) => {
			const img = document.createElement("img");
			img.src = e.target.result;
			img.alt = "Preview";
			preview.appendChild(img);
			if (wrap) wrap.classList.add("mostrar-preview");
		};
		reader.readAsDataURL(input.files[0]);
	}
}

function visualizarFotoPerfil(input) {
	const container = input
		.closest(".grupoFormulario")
		?.querySelector(".containerFotoPerfil");
	if (!container) return;
	if (input.files && input.files[0]) {
		const reader = new FileReader();
		reader.onload = (e) => {
			container.innerHTML = `<img src="${e.target.result}" alt="Foto de perfil" class="fotoPerfilPreview">`;
		};
		reader.readAsDataURL(input.files[0]);
	}
}

function removerImagem() {
	const input = document.getElementById("foto");
	const preview = document.getElementById("previewImagem");
	const wrap = document.getElementById("wrapPreviewAnuncio");
	if (input) input.value = "";
	if (preview) preview.innerHTML = "";
	if (wrap) wrap.classList.remove("mostrar-preview");
}

function atualizarCampos() {
	const categoria = document.getElementById("categoria")?.value || "";
	const tipo = document.getElementById("tipo")?.value || "";
	const container = document.getElementById("camposDinamicos");
	if (!container) return;
	container.innerHTML = "";

	if (categoria === "alimento") {
		adicionarCampo(
			container,
			"data_validade",
			"Data de validade *",
			"date",
			true,
		);
		adicionarCampo(
			container,
			"marca_alimento",
			"Marca ou fabricante",
			"text",
			false,
		);
		const av = document.createElement("p");
		av.className = "avisoCampoCondicional";
		av.textContent = "Alimentos não podem ser empréstimo: use doação.";
		container.appendChild(av);
	}
	if (categoria === "roupa") {
		adicionarCampo(container, "tamanho_roupa", "Tamanho", "text");
		adicionarCampo(container, "tecido_roupa", "Tecido ou composição", "text");
		adicionarCampo(container, "marca_roupa", "Marca", "text");
		adicionarCampo(
			container,
			"nivel_desgaste_roupa",
			"Nível de desgaste",
			"text",
		);
	}
	if (categoria === "aula") {
		adicionarCampo(
			container,
			"url_material",
			"Link (YouTube ou material online)",
			"url",
			false,
		);
		adicionarCampoArquivo(
			container,
			"arquivo_material",
			"Arquivo (PDF, ZIP, MP4 ou WebM, máx. 25MB)",
		);
		const av2 = document.createElement("p");
		av2.className = "avisoCampoCondicional";
		av2.textContent = "Prefira um link público; o arquivo é opcional.";
		container.appendChild(av2);
	}
	if (tipo === "emprestimo") {
		adicionarCampo(
			container,
			"dias_emprestimo",
			"Dias de empréstimo",
			"number",
		);
	}

	if (categoria === "ferramenta") {
		adicionarCampo(container, "marca_ferramenta", "Marca", "text");
		adicionarCampo(container, "desgaste_ferramenta", "Desgaste", "text");
		adicionarCampo(container, "condicao_ferramenta", "Condição", "text");
	}

	if (categoria === "livro") {
		adicionarCampo(container, "autor_livro", "Autor", "text");
		adicionarCampo(container, "estado_livro", "Estado", "text");
		adicionarCampo(container, "edicao_livro", "Edição", "text");
	}

	if (categoria === "eletronico") {
		adicionarCampo(container, "marca_eletronico", "Marca", "text");
		adicionarCampo(
			container,
			"estado_funcionamento",
			"Estado de funcionamento",
			"text",
		);
		adicionarCampo(container, "acessorios_eletronico", "Acessórios", "text");
	}

	if (categoria === "outro") {
		adicionarCampo(container, "campo_outro_1", "Detalhe", "text");
	}
}

function adicionarCampoArquivo(container, nome, label) {
	const div = document.createElement("div");
	div.className = "grupoFormulario";
	const id = `campo_${nome}`;
	div.innerHTML = `<label for="${id}">${label}</label><input type="file" id="${id}" name="${nome}" accept=".pdf,.zip,.mp4,.webm,application/pdf,application/zip,video/mp4,video/webm">`;
	container.appendChild(div);
}

function adicionarCampo(container, nome, label, tipo, obrigatorio) {
	const div = document.createElement("div");
	div.className = "grupoFormulario";
	const req = obrigatorio ? " required" : "";
	div.innerHTML = `<label for="${nome}">${label}</label><input type="${tipo}" id="${nome}" name="${nome}" step="0.01" min="0"${req}>`;
	if (tipo === "date" || tipo === "url") {
		const inp = div.querySelector("input");
		if (inp) {
			inp.removeAttribute("step");
			inp.removeAttribute("min");
		}
	}
	container.appendChild(div);
}

let contatoAtual = { nome: "", email: "", telefone: "" };

function abrirModalContato(idDoAnuncio, nome, email, telefone) {
	contatoAtual = {
		nome: nome || "",
		email: email || "",
		telefone: telefone || "",
	};

	const botaoWhatsapp = document.getElementById("botaoWhatsapp");
	const botaoEmail = document.getElementById("botaoEmail");
	if (botaoEmail) botaoEmail.style.display = email ? "flex" : "none";
	if (botaoWhatsapp) botaoWhatsapp.style.display = telefone ? "flex" : "none";

	abrirModal(MODAL_IDS.CONTATO);
}

function fecharModalContato() {
	fecharModal(MODAL_IDS.CONTATO);
}

function abrirWhatsapp() {
	if (!contatoAtual.telefone) return;
	const numero = contatoAtual.telefone.replace(/\D/g, "");
	const numeroFinal = numero.startsWith("55") ? numero : `55${numero}`;
	if (numero.length < 10 || numero.length > 13) {
		mostrarErro("Número inválido");
		return;
	}
	const mensagem =
		"Olá, encontrei seu anúncio no Vizinhança Solidária e gostaria de entrar em contato!";
	window.open(
		`https://wa.me/55${numero}?text=${encodeURIComponent(mensagem)}`,
		"_blank",
	);
	fecharModalContato();
}

function abrirEmail() {
	if (!contatoAtual.email) return;

	const email = contatoAtual.email.trim();

	const assunto = "Contato via Vizinhança Solidária";
	const corpo =
		`Olá ${contatoAtual.nome || ""},\n\n` +
		`Quero falar sobre seu anúncio.\n\n` +
		`Atenciosamente`;

	const url =
		`mailto:${email}` +
		`?subject=${encodeURIComponent(assunto)}` +
		`&body=${encodeURIComponent(corpo)}`;

	window.open(url, "_self");
	fecharModalContato();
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

function inicializarFormularioDenuncia() {
	const form = document.getElementById("formularioDenuncia");
	if (!form) return;

	form.addEventListener("submit", async (e) => {
		e.preventDefault();
		const formData = new FormData(form);
		const csrf = getCookie("csrftoken");
		if (csrf) formData.append("csrfmiddlewaretoken", csrf);
		try {
			const res = await fetch("/denunciar/", {
				method: "POST",
				body: formData,
				headers: { "X-Requested-With": "XMLHttpRequest" },
				credentials: "same-origin",
			});
			let json;
			try {
				json = await res.json();
			} catch {
				mostrarErro("Resposta inválida do servidor.");
				return;
			}
			fecharModalDenuncia();
			if (json.status === "ok") {
				mostrarNotificacao(json.mensagem, "success");
			} else {
				mostrarErro(json.mensagem || "Não foi possível registrar a denúncia.");
			}
		} catch {
			mostrarErro("Erro ao enviar denúncia.");
		}
	});
}

function mostrarErro(mensagem) {
	const modal = document.getElementById("modalErro");
	if (modal) {
		document.getElementById("textoErro").textContent = mensagem;
		abrirModal(MODAL_IDS.ERRO);
	}
}

function fecharModalErro() {
	fecharModal(MODAL_IDS.ERRO);
}

function mostrarNotificacao(mensagem, tipo = "success") {
	const container =
		document.querySelector(".containerAlertas") ||
		(() => {
			const div = document.createElement("div");
			div.className = "containerAlertas";
			document.querySelector(".containerPrincipal").prepend(div);
			return div;
		})();

	const alerta = document.createElement("div");
	alerta.className = `alerta alerta-${tipo}`;
	alerta.innerHTML = `
		<span class="iconeAlerta">${tipo === "success" ? "✓" : "✕"}</span>
		<span class="mensagemAlerta">${mensagem}</span>
		<button class="fecharAlerta" onclick="this.parentElement.remove()">×</button>
	`;
	container.prepend(alerta);
	setTimeout(() => alerta.remove(), 3000);
}
function marcarPrivadoEditar() {
	const form = document.getElementById("formularioEdicao");
	if (!form) return;
	const anuncioId = form.dataset.anuncioId;
	const fd = new FormData(form);
	const csrf = getCookie("csrftoken");
	if (csrf) fd.append("csrfmiddlewaretoken", csrf);
	fd.set("ativo", "off");
	fetch(`/anuncio/${anuncioId}/editar/`, {
		method: "POST",
		body: fd,
		headers: { "X-Requested-With": "XMLHttpRequest" },
		credentials: "same-origin",
	})
		.then((res) => res.json().catch(() => ({})))
		.then((json) => {
			if (json.status === "ok") {
				fecharModal(MODAL_IDS.EDICAO);
				mostrarNotificacao(json.mensagem, "success");
				setTimeout(() => location.reload(), 500);
			} else {
				mostrarErro(json.mensagem || "Erro ao marcar como privado.");
			}
		})
		.catch(() => mostrarErro("Erro de conexão."));
}

window.marcarPrivadoEditar = marcarPrivadoEditar;

function marcarPublicoEditar() {
	const form = document.getElementById("formularioEdicao");
	if (!form) return;
	const anuncioId = form.dataset.anuncioId;
	const fd = new FormData(form);
	const csrf = getCookie("csrftoken");
	if (csrf) fd.append("csrfmiddlewaretoken", csrf);
	fd.set("ativo", "on");
	fetch(`/anuncio/${anuncioId}/editar/`, {
		method: "POST",
		body: fd,
		headers: { "X-Requested-With": "XMLHttpRequest" },
		credentials: "same-origin",
	})
		.then((res) => res.json().catch(() => ({})))
		.then((json) => {
			if (json.status === "ok") {
				fecharModal(MODAL_IDS.EDICAO);
				mostrarNotificacao(json.mensagem, "success");
				setTimeout(() => location.reload(), 500);
			} else {
				mostrarErro(json.mensagem || "Erro ao tornar público.");
			}
		})
		.catch(() => mostrarErro("Erro de conexão."));
}

function togglePrivacidadeEditar() {
	const form = document.getElementById("formularioEdicao");
	if (!form) return;
	const ativo = form.dataset.anuncioAtivo === "1";
	if (ativo) marcarPrivadoEditar();
	else marcarPublicoEditar();
}

window.togglePrivacidadeEditar = togglePrivacidadeEditar;

document.addEventListener("click", (e) => {
	if (e.target.classList.contains("modal")) {
		e.target.classList.remove("ativo");
		e.target.style.display = "none";
	}
});

document.addEventListener("keydown", (e) => {
	if (e.key === "Escape") {
		Object.values(MODAL_IDS).forEach((id) => fecharModal(id));
	}
});

function getCookie(name) {
	const v = `; ${document.cookie}`.split(`; ${name}=`);
	if (v.length === 2) return v.pop().split(";").shift();
	return "";
}

async function toggleLikeAula(btn) {
	const id = btn.getAttribute("data-aula-id");
	if (!id) return;
	const fd = new FormData();
	const csrf = getCookie("csrftoken");
	if (csrf) fd.append("csrfmiddlewaretoken", csrf);
	try {
		const res = await fetch(`/aulas/${id}/like/`, {
			method: "POST",
			body: fd,
			headers: { "X-Requested-With": "XMLHttpRequest" },
			credentials: "same-origin",
		});
		const json = await res.json().catch(() => ({}));
		if (!res.ok || !json.ok) {
			mostrarErro(json.msg || "Não foi possível atualizar a curtida.");
			return;
		}
		btn.dataset.liked = json.liked ? "1" : "0";
		btn.classList.toggle("ativo", json.liked);
		const label = btn.querySelector(".likeLabel");
		if (label) label.textContent = json.liked ? "Curtiu" : "Curtir";
		document.querySelectorAll(`[data-aula-likes="${id}"]`).forEach((el) => {
			const n = json.likes_count ?? 0;
			el.textContent = `${n} curtida${n === 1 ? "" : "s"}`;
		});
	} catch {
		mostrarErro("Erro de conexão.");
	}
}

function toggleSenha(idCampo, botao) {
	const campo = document.getElementById(idCampo);

	if (!campo) return;

	if (campo.type === "password") {
		campo.type = "text";
		botao.textContent = "🙈";
	} else {
		campo.type = "password";
		botao.textContent = "👁";
	}
}
document.documentElement.style.scrollBehavior = "smooth";
window.toggleLikeAula = toggleLikeAula;
window.togglePrivacidadeAula = togglePrivacidadeAula;
