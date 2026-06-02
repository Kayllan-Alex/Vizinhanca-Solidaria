# 🏘️ Vizinhança Solidária

O **Vizinhança Solidária** é uma plataforma web desenvolvida com Django que tem como objetivo aproximar pessoas de uma mesma comunidade por meio do compartilhamento de conhecimento, divulgação de oportunidades e fortalecimento da colaboração entre vizinhos.

A plataforma foi criada para servir como um ambiente digital onde qualquer pessoa pode publicar anúncios, oferecer aulas, compartilhar habilidades e contribuir para o desenvolvimento coletivo da comunidade.

---

# 📖 Visão Geral

Em muitas comunidades existem pessoas que desejam ensinar, ajudar ou divulgar oportunidades, mas não possuem um espaço adequado para isso.

O Vizinhança Solidária busca resolver esse problema oferecendo uma plataforma centralizada que conecta moradores, facilitando a troca de conhecimento, serviços e informações relevantes.

A proposta é transformar a tecnologia em uma ferramenta de inclusão, aprendizado e cooperação social.

---

# ✨ Funcionalidades

## 👤 Sistema de Usuários

* Cadastro de contas
* Login seguro
* Autenticação de usuários
* Gerenciamento de perfil
* Controle de permissões

## 📢 Sistema de Anúncios

* Publicação de anúncios
* Edição de anúncios
* Exclusão de anúncios
* Controle de visibilidade (Público/Privado)
* Página individual para cada anúncio
* Exibição organizada na página principal

## 🎓 Sistema de Aulas

* Criação de aulas
* Publicação de conteúdos educacionais
* Edição e exclusão de aulas
* Controle de visibilidade (Público/Privado)
* Página exclusiva para cada aula
* Organização por categorias e interesses

## 🎨 Interface Moderna

* Design responsivo
* Compatível com dispositivos móveis
* Navegação intuitiva
* Estrutura otimizada para experiência do usuário
* Componentes visuais desenvolvidos com HTML, CSS e JavaScript

---

# 🛠️ Tecnologias Utilizadas

## Backend

* Python
* Django

## Frontend

* HTML5
* CSS3
* JavaScript

## Banco de Dados

* PostgreSQL
* Neon Database

## Controle de Versão

* Git
* GitHub

---

# 🏗️ Arquitetura

O sistema utiliza a arquitetura **MVT (Model-View-Template)** do Django.

### Models

Responsáveis pela estrutura e persistência dos dados.

### Views

Responsáveis pelas regras de negócio e processamento das requisições.

### Templates

Responsáveis pela renderização das páginas e interação com os usuários.

Essa separação facilita a manutenção, escalabilidade e organização do código.

---

# 📂 Estrutura do Projeto

```text
Vizinhanca-Solidaria/
│
├── app/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── ...
│
├── core/
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
├── static/
│
├── templates/
│
├── manage.py
├── requirements.txt
└── .gitignore
```

---

# ⚙️ Instalação

## 1. Clonar o repositório

```bash
git clone URL_DO_REPOSITORIO
cd Vizinhanca-Solidaria
```

## 2. Criar ambiente virtual

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux/macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

## 3. Instalar dependências

```bash
pip install -r requirements.txt
```

## 4. Configurar variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto.

Exemplo:

```env
SECRET_KEY=sua_chave_secreta

DEBUG=True

DATABASE_URL=sua_url_do_neon
```

---

## 5. Aplicar migrações

```bash
python manage.py migrate
```

---

## 6. Executar o servidor

```bash
python manage.py runserver
```

Acesse:

```text
http://127.0.0.1:8000
```

---

# 🌎 Impacto Social

O Vizinhança Solidária foi idealizado para estimular:

* Cooperação comunitária
* Compartilhamento de conhecimento
* Inclusão digital
* Aprendizado colaborativo
* Divulgação de oportunidades locais
* Fortalecimento dos laços entre moradores

A plataforma demonstra como a tecnologia pode ser utilizada para gerar benefícios reais dentro de uma comunidade.

---

# 🚀 Possíveis Evoluções

* Sistema de mensagens privadas
* Sistema de avaliações
* Chat em tempo real
* Notificações instantâneas
* Sistema de favoritos
* Integração com mapas
* Aplicativo mobile
* Sistema de recomendações baseado em interesses
* Painel administrativo avançado
* Integração com inteligência artificial

---

# 📈 Objetivos Técnicos

Durante o desenvolvimento foram aplicados conceitos importantes de engenharia de software, incluindo:

* Arquitetura MVC/MVT
* Banco de dados relacional
* ORM do Django
* Autenticação de usuários
* Organização modular de aplicações
* Boas práticas de desenvolvimento web
* Controle de versão com Git

---

# 👨‍💻 Autor

**Kayllan**

Desenvolvedor responsável pelo projeto Vizinhança Solidária.

---

# 📄 Licença

Este projeto foi desenvolvido para fins educacionais, acadêmicos e de aprendizado em desenvolvimento web utilizando Django.
