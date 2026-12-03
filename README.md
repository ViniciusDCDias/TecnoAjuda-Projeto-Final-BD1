# Projeto Final - Banco de Dados I
## TecnoAjuda
- ## Integrantes:
-  - Vinicius Duarte Cenzi Dias 
- - Samuel Guimarães Amorim
-  - Matheus Augusto da Silva Nascimento 
- ### Tema: Sistema para pedidos de sistemas com o intuito de resolver problemas do dia a dia tanto pessoal quanto no trabalho


## Arquitetura do projeto

O TecnoAjuda é uma aplicação web monolítica, com renderização de páginas no servidor (SSR). O Flask recebe as requisições HTTP, executa as regras da aplicação, consulta o MySQL quando necessário e utiliza o Jinja2 para gerar as páginas HTML enviadas ao navegador.

### Tecnologias utilizadas

| Tecnologia | Responsabilidade |
| --- | --- |
| Python | Linguagem do backend |
| Flask | Rotas HTTP, sessões e renderização de páginas |
| Jinja2 | Templates HTML e renderização de dados dinâmicos |
| HTML, CSS e JavaScript | Interface, estilização e interações no navegador |
| MySQL | Armazenamento de usuários e pedidos |
| PyMySQL | Comunicação entre o Python e o MySQL |
| python-dotenv | Carregamento das variáveis de ambiente |
| Google Fonts e Font Awesome | Fontes e ícones da interface |

### Estrutura de diretórios

```text
TecnoAjuda-Projeto-Final-BD1/
├── app.py                     # Rotas, autenticação e acesso ao banco
├── .env                       # Configuração local do banco de dados
├── .gitignore                 # Arquivos ignorados pelo Git
├── README.md                  # Documentação do projeto
├── database/
│   └── Database.sql           # Criação do banco e das tabelas
├── static/
│   ├── css/
│   │   ├── global.css         # Estilos compartilhados
│   │   ├── index.css
│   │   ├── login.css
│   │   ├── criarUser.css
│   │   ├── pedidos.css
│   │   ├── criarPedido.css
│   │   └── contatos.css
│   └── imgs/                  # Imagens utilizadas pelo projeto
└── templates/
    ├── base.html              # Estrutura compartilhada das páginas
    ├── index.html
    ├── loginUser.html
    ├── criarUser.html
    ├── pedidos.html
    ├── criarPedido.html
    └── contato.html
```

A árvore destaca os arquivos relevantes para a execução; diretórios de ambiente virtual, IDE e diretórios vazios foram omitidos.

### Fluxo de comunicação

```mermaid
flowchart LR
    A[Navegador] -->|Requisições HTTP| B[Flask - app.py]
    B -->|Consultas SQL via PyMySQL| C[(MySQL)]
    C -->|Resultados| B
    B -->|Dados| D[Templates Jinja2]
    D -->|HTML renderizado| A
    B -->|Arquivos estáticos e redirecionamentos| A
```

### Rotas da aplicação

| Método | Rota | Funcionalidade | Acesso |
| --- | --- | --- | --- |
| GET | `/` | Página inicial | Público |
| GET, POST | `/usuario/criar` | Cadastro de usuários | Público |
| GET, POST | `/login` | Autenticação de usuários | Público |
| GET | `/pedidos` | Listagem de pedidos e seus solicitantes | Público |
| GET, POST | `/pedido/criar` | Cadastro de pedidos | Autenticado |
| GET | `/contato` | Página de contato | Público |
| POST | `/logout` | Limpeza da sessão e redirecionamento para o login | Sem exigência de sessão ativa |

### Autenticação

Após validar o e-mail e a senha no banco, o Flask armazena o identificador do usuário em `session["usu_id"]`. A rota de criação de pedidos verifica essa informação antes de permitir o cadastro. O template `base.html` exibe o botão de logout quando existe uma sessão autenticada. A rota `/logout` utiliza `session.clear()` para limpar a sessão e redireciona o usuário à página de login.

### Banco de dados

O banco `TecnoAjuda` contém duas tabelas relacionadas:

```mermaid
erDiagram
    usuarios ||--o{ pedidos : solicita
    usuarios {
        int usu_id PK
        varchar usu_nome
        varchar usu_email
        varchar usu_senha
    }
    pedidos {
        int ped_id PK
        varchar ped_nome
        text ped_descricao
        int ped_id_user FK
    }
```

Cada usuário pode cadastrar vários pedidos, e cada pedido pertence a um único usuário. A chave estrangeira `ped_id_user` referencia `usuarios.usu_id`.

## Como executar

### 1. Pré-requisitos

- Python 3.10 ou superior (compatível com Flask 3.1).
- MySQL Server instalado e em execução.
- Terminal ou prompt de comando.
- Conexão com a internet para instalar dependências e carregar as fontes e ícones externos da interface.

### 2. Acessar o diretório do projeto

Extraia o arquivo do projeto ou obtenha uma cópia do repositório. Abra o terminal na pasta que contém o arquivo `app.py`.

```bash
cd TecnoAjuda-Projeto-Final-BD1
```

### 3. Criar e ativar o ambiente virtual

Recomenda-se criar um ambiente virtual novo, pois ambientes copiados de outro computador podem conter caminhos incompatíveis.

**Windows (PowerShell):**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Windows (CMD):**

```bat
python -m venv .venv
.venv\Scripts\activate.bat
```

**Linux ou macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Se preferir utilizar o nome `venv`, já previsto no `.gitignore`, substitua `.venv` por `venv` nos comandos (recrie o ambiente caso exista uma cópia antiga). Se utilizar `.venv`, não inclua esse diretório em commits.

### 4. Instalar as dependências

```bash
python -m pip install Flask PyMySQL python-dotenv
```

A versão enviada não possui um arquivo `requirements.txt`; por isso, as dependências diretas são instaladas explicitamente. O ambiente virtual original inclui Flask 3.1.3, PyMySQL 1.2.4 e python-dotenv 1.2.4.

### 5. Configurar o banco de dados

Com o MySQL Server em execução, abra o MySQL Workbench ou outro cliente SQL e execute todo o conteúdo do arquivo:

```text
database/Database.sql
```

O script cria o banco `TecnoAjuda` e as tabelas `usuarios` e `pedidos`, caso ainda não existam. Alternativamente, em um cliente de linha de comando MySQL, execute a partir da raiz do projeto:

```bash
mysql -u root -p
```

No console do MySQL:

```sql
SOURCE database/Database.sql;
```

Utilize uma conta que tenha permissão para criar o banco e as tabelas. O usuário configurado para a aplicação precisa de permissões para consultar e inserir registros.

### 6. Configurar as variáveis de ambiente

Crie ou ajuste o arquivo `.env` na mesma pasta de `app.py`. Utilize os nomes em letras minúsculas, exatamente como são lidos pela função `conectar_banco()`:

```dotenv
host=localhost
user=root
password=SUA_SENHA_DO_MYSQL
database=TecnoAjuda
```

Substitua os valores de exemplo pelas credenciais locais do MySQL. A porta utilizada pela aplicação é `3306`, definida em `app.py`. O arquivo `.env` não deve ser publicado no repositório.

### 7. Iniciar a aplicação

Com o ambiente virtual ativado e o MySQL em execução:

```bash
python app.py
```

Abra o navegador no endereço:

<http://127.0.0.1:5000/>

Para interromper o servidor, pressione `Ctrl+C` no terminal.

### 8. Testar o funcionamento

1. Acesse a página inicial.
2. Cadastre um usuário na opção **Criar Usuário**.
3. Realize o login com o e-mail e a senha cadastrados.
4. Acesse **Pedidos** e cadastre um novo pedido.
5. Verifique se o pedido aparece na listagem.
6. Clique no ícone de logout e confirme que a criação de pedidos passa a exigir uma nova autenticação.

### Solução de problemas

| Problema | O que verificar |
| --- | --- |
| `ModuleNotFoundError` | Ambiente virtual ativo e dependências instaladas |
| Erro de conexão com MySQL | Serviço em execução, host e porta 3306 |
| `Access denied` | Usuário, senha e permissões do MySQL |
| `Unknown database` ou tabela inexistente | Execução do arquivo `database/Database.sql` |
| Ícones ou fontes não carregam | Conexão com a internet e disponibilidade dos serviços externos |

## Observações de segurança

A versão atual é destinada ao desenvolvimento e uso acadêmico. O servidor utiliza o modo de depuração do Flask, a chave secreta está definida diretamente no código e as senhas são armazenadas sem hashing. Antes de uma implantação em produção, é necessário desativar a depuração, proteger a chave secreta, implementar hashing de senhas e proteção CSRF nos formulários. Essas melhorias não fazem parte das alterações deste README.

> Este README foi gerado com o auxílio de inteligência artificial (IA).
