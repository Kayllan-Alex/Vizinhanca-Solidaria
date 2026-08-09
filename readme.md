# Vizinhança Solidária

O **Vizinhança Solidária** é uma plataforma web desenvolvida com **Django** para facilitar a comunicação e a colaboração entre pessoas de uma mesma comunidade.

A ideia do projeto é criar um espaço onde os moradores possam publicar anúncios, divulgar oportunidades, oferecer aulas e compartilhar conhecimentos e habilidades.

---

# Sobre o projeto

O projeto surgiu a partir da ideia de reunir, em um único lugar, informações e oportunidades que podem ser úteis para os moradores de uma comunidade.

Por meio da plataforma, os usuários podem criar publicações, compartilhar conteúdos e oferecer aulas ou conhecimentos para outras pessoas.

---

# Funcionalidades

## Usuários

* Cadastro de usuários
* Login e logout
* Autenticação
* Perfil de usuário
* Controle de permissões

## Anúncios

* Criar anúncios
* Editar anúncios
* Excluir anúncios
* Definir anúncio como público ou privado
* Página individual para cada anúncio
* Exibição dos anúncios na página principal

## Aulas

* Criar aulas
* Publicar conteúdos
* Editar e excluir aulas
* Definir aulas como públicas ou privadas
* Página individual para cada aula
* Organização por categorias e interesses

## Interface

* Layout responsivo
* Compatibilidade com celulares e computadores
* Navegação simples
* HTML, CSS e JavaScript para a interface

---

# Tecnologias utilizadas

## Backend

* Python
* Django

## Frontend

* HTML5
* CSS3
* JavaScript

## Banco de dados

* PostgreSQL
* Neon Database

## Controle de versão

* Git
* GitHub

---

# Estrutura do projeto

O projeto utiliza o padrão **MVT (Model-View-Template)** do Django.

## Models

Responsáveis pelos modelos do banco de dados e pela organização das informações armazenadas.

## Views

Responsáveis por receber as requisições, executar as regras da aplicação e retornar as respostas.

## Templates

Responsáveis pela parte visual da aplicação e pela apresentação dos dados para o usuário.

---

# Estrutura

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

# Como executar o projeto

## 1. Clone o repositório

```bash
git clone URL_DO_REPOSITORIO
cd Vizinhanca-Solidaria
```

## 2. Crie um ambiente virtual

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

## 3. Instale as dependências

```bash
pip install -r requirements.txt
```

## 4. Configure as variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto:

```env
SECRET_KEY=sua_chave_secreta
DEBUG=True
DATABASE_URL=sua_url_do_neon
```

## 5. Execute as migrações

```bash
python manage.py migrate
```

## 6. Inicie o servidor

```bash
python manage.py runserver
```

Depois, acesse:

```text
http://127.0.0.1:8000
```

---

# Objetivo do projeto

O principal objetivo do Vizinhança Solidária é facilitar a troca de informações e conhecimentos entre moradores.

A plataforma pode ser utilizada, por exemplo, para divulgar uma aula, oferecer algum conhecimento, anunciar uma oportunidade ou compartilhar informações que possam ser úteis para outras pessoas da comunidade.

---

# Próximas funcionalidades

Algumas funcionalidades que podem ser adicionadas futuramente:

* Mensagens privadas
* Sistema de avaliações
* Chat em tempo real
* Notificações
* Sistema de favoritos
* Integração com mapas
* Aplicativo mobile
* Recomendações baseadas nos interesses dos usuários
* Painel administrativo
* Recursos utilizando inteligência artificial

---

# Conceitos utilizados

Durante o desenvolvimento do projeto foram utilizados conceitos como:

* Python e Django
* Arquitetura MVT
* ORM do Django
* Banco de dados relacional
* Autenticação de usuários
* CRUD
* Organização de aplicações Django
* HTML, CSS e JavaScript
* Variáveis de ambiente
* Git e GitHub

---

# Autor

**Kayllan**

Desenvolvedor responsável pelo projeto **Vizinhança Solidária**.

---

# Licença

Projeto desenvolvido para fins educacionais e de aprendizado em desenvolvimento web com Django.
