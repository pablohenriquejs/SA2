# Projeto Pokeplus - Avaliação Fullstack Django

## 📖 Sobre o Projeto
Este sistema foi desenvolvido como parte da Situação de Aprendizagem da unidade curricular de Desenvolvimento de Sistemas Web, do curso Técnico em Informática para Internet. O projeto simula o teste prático de um processo seletivo para uma vaga de Desenvolvedor Fullstack Django.

## 🚀 Funcionalidades Implementadas
Conforme os requisitos técnicos exigidos, o sistema `pokeplus` conta com:
* **Autenticação:** Página de login com bloqueio de rotas para usuários não autenticados.
* **Área Restrita:** 3 páginas web protegidas, acessíveis apenas com login.
* **Banco de Dados:** Modelagem de dados através de 3 *Models* diferentes.
* **Painel Administrativo:** CRUD completo operando via interface web.
* **API REST:** Rotas separadas para acesso aos dados, com retorno estruturado em JSON usando `ModelSerializer` e *Status Codes* HTTP adequados.
* **Feedback:** Mensagens visuais informando sucesso ou falha nas operações.
* **Interface Responsiva:** Páginas construídas utilizando herança de templates (`base.html`) para manter a consistência visual do projeto.

## 🛠️ Tecnologias e Ferramentas
* **Linguagem:** Python 3
* **Framework Web:** Django
* **API:** Django REST Framework (DRF)
* **Frontend:** HTML, CSS, e JavaScript
* **Versionamento:** Git e GitHub

---

## ⚙️ Como Instalar e Rodar o Projeto

Siga o passo a passo abaixo para baixar, configurar e executar a aplicação no seu ambiente de desenvolvimento.

### 1. Pré-requisitos
Certifique-se de ter o Python e o Git instalados na sua máquina.

### 2. Clonar o repositório
Abra o seu terminal e clone o projeto:
`bash
git clone https://github.com/pablohenriquejs/teste
cd teste
`

### 3. Criar e ativar o Ambiente Virtual
É altamente recomendado rodar o projeto dentro de um ambiente virtual para isolar as dependências.
* **No Windows:**
`bash
python -m venv venv
venv\Scripts\activate
`
* **No Linux/Mac:**
`bash
python3 -m venv venv
source venv/bin/activate
`

### 4. Instalar as dependências
Com o ambiente ativado, instale o Django e o Django REST Framework:
`bash
pip install django djangorestframework
`
*(Nota: Se houver um arquivo `requirements.txt` no projeto futuramente, utilize `pip install -r requirements.txt`)*

### 5. Configurar o Banco de Dados (Migrações)
Execute as migrações para criar e estruturar as tabelas do banco de dados baseadas nos *Models* do sistema:
`bash
python manage.py makemigrations
python manage.py migrate
`

### 6. Criar o Superusuário
Para conseguir acessar a área administrativa (onde está a interface de CRUD do sistema), crie um usuário administrador:
`bash
python manage.py createsuperuser
`
*(Siga as instruções na tela preenchendo usuário, e-mail e senha)*

### 7. Iniciar o Servidor
Com tudo configurado, rode o servidor de desenvolvimento:
`bash
python manage.py runserver
`

### 8. Acessando as Páginas
Abra o seu navegador e acesse as seguintes rotas:
* **Página Inicial:** `http://127.0.0.1:8000/`
* **Área Administrativa (CRUD):** `http://127.0.0.1:8000/admin/`
* **Rotas da API:** `
