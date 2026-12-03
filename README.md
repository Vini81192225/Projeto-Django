[README.md](https://github.com/user-attachments/files/35806072/README.md)
# 🍽️ Sistema de Pedidos para Restaurante

Sistema web de pedidos para restaurante, desenvolvido com Python e Django, com o objetivo de oferecer um cardápio digital, gerenciamento de produtos e controle de pedidos.

O projeto busca proporcionar uma experiência simples, organizada e intuitiva para os clientes, além de facilitar a administração do restaurante.

## 🚀 Tecnologias utilizadas

O projeto utiliza as seguintes tecnologias:

- **Python:** linguagem utilizada no desenvolvimento do back-end.
- **Django:** framework responsável pela estrutura e gerenciamento do sistema.
- **HTML5:** construção da estrutura das páginas.
- **CSS3:** estilização, identidade visual, responsividade e efeitos visuais.
- **SQLite:** banco de dados utilizado no desenvolvimento.
- **Visual Studio Code:** ambiente de desenvolvimento.

**Observação:** O projeto utiliza HTML e CSS no front-end, sem JavaScript.

## 📁 Estrutura do projeto


Projeto Django/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── ...
│
├── pedidos/
│   ├── migrations/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   └── ...
│
├── static/
│   └── css/
│       └── style.css
│
├── templates/
│   ├── base.html
│   ├── home.html
│   ├── cardapio.html
│   ├── carrinho.html
│   └── finalizar_pedido.html
│
├── venv/
├── db.sqlite3
├── manage.py
└── README.md
```

## ⚙️ Funcionalidades do sistema

### Funcionalidades desenvolvidas

- Configuração do ambiente Django.
- Criação da aplicação `pedidos`.
- Estruturação dos modelos do banco de dados.
- Configuração do painel administrativo.
- Criação do usuário administrador (superusuário).
- Configuração das páginas HTML.
- Configuração dos arquivos CSS.
- Desenvolvimento inicial da interface do restaurante.

### Funcionalidades planejadas

- Cadastro e gerenciamento de produtos.
- Cardápio digital.
- Organização de produtos por categorias.
- Carrinho de compras.
- Adição e remoção de produtos do pedido.
- Cálculo automático do valor total.
- Cadastro de informações do cliente.
- Finalização de pedidos.
- Histórico de vendas.
- Controle de pedidos pelo administrador.

## 🎨 Identidade visual

O projeto utiliza uma identidade visual baseada em uma proposta moderna e acolhedora.

| Cor | Código |
|---|---|
| Verde escuro | `#173D2D` |
| Dourado | `#C28B43` |
| Creme | `#FAF8F3` |
| Verde profundo | `#10291F` |
| Branco | `#FFFFFF` |

A interface utiliza tipografia moderna, cards, efeitos de hover e organização responsiva para diferentes tamanhos de tela.

## 💻 Como executar o projeto

### 1. Pré-requisitos

Antes de iniciar, é necessário ter instalado:

- Python 3.
- Visual Studio Code.
- Django.
- Git (opcional).

### 2. Clonar o projeto

Caso esteja disponível em um repositório Git:

```bash
git clone URL_DO_REPOSITORIO
```

Entre na pasta do projeto:

```bash
cd "Projeto Django"
```

### 3. Criar o ambiente virtual

No Windows:

```bash
python -m venv venv
```

### 4. Ativar o ambiente virtual

Utilizando CMD:

```cmd
venv\Scripts\activate.bat
```

### 5. Instalar o Django

```bash
pip install django
```

### 6. Aplicar as migrações

```bash
python manage.py makemigrations
```

```bash
python manage.py migrate
```

### 7. Criar o administrador

```bash
python manage.py createsuperuser
```

Preencha as informações solicitadas pelo Django.

### 8. Executar o servidor

```bash
python manage.py runserver
```

Acesse o sistema pelo navegador:

- Página inicial: http://127.0.0.1:8000/
- Cardápio: http://127.0.0.1:8000/cardapio/
- Painel administrativo: http://127.0.0.1:8000/admin/

## 🛠️ Painel administrativo

O Django Admin permite gerenciar os dados cadastrados no sistema.

O acesso é realizado pelo endereço:

```text
http://127.0.0.1:8000/admin/
```

Entre utilizando o nome de usuário e a senha definidos durante a criação do superusuário.

## 📌 Objetivo do projeto

Desenvolver um sistema web para restaurantes que permita organizar produtos, disponibilizar um cardápio digital e facilitar o gerenciamento de pedidos.

O projeto também tem como objetivo aplicar conhecimentos de desenvolvimento web, programação em Python, banco de dados, HTML e CSS.

## 📈 Status do projeto

**Em desenvolvimento.**

As próximas etapas envolvem a implementação do carrinho de compras, processamento dos pedidos, integração completa com o banco de dados e aprimoramento da interface.

---

Desenvolvido como projeto de aprendizagem em desenvolvimento web.

Feito por Evellem Carla, Vinicius Lima, Vinicius Mendes, Gabriel Menezes
