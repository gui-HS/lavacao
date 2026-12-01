# Sistema de Lavação

Sistema web para gerenciar o contexto de uma lavação integrado a loja de conveniência, pet shop e oficina mecânica.

## Funcionalidades

- Cadastro de pessoas, clientes e funcionários.
- Gestão de carros e lavações.
- Gestão de animais e atendimentos pet com serviços realizados.
- Tipos de serviço e serviços.
- Produtos, estoque, abastecimentos, locais de venda e vendas.
- Ordens de serviço mecânica, produtos adquiridos e serviços realizados.
- CRUD completo (consultar, criar, atualizar e excluir) para todas as entidades.

## Tecnologias

- Python 3.12
- Streamlit
- SQLAlchemy
- SQLite para desenvolvimento local
- MySQL/PyMySQL para produção
- uv para gerenciamento de ambiente e dependências

## Execução local

O SQLite é usado por padrão:

```bash
uv sync
uv run streamlit run src/app.py
```

A aplicação cria automaticamente o banco `lavacao.db` e suas tabelas.

## Configuração do MySQL

Configure as variáveis de ambiente antes de iniciar a aplicação:

```bash
export APP_ENV=mysql
export MYSQL_HOST=localhost
export MYSQL_PORT=3306
export MYSQL_DATABASE=lavacao_2026
export MYSQL_USER=usuario
export MYSQL_PASSWORD=senha
uv run streamlit run src/app.py
```

As mesmas configurações podem ser adicionadas ao Streamlit Community Cloud ou a um arquivo `.env` local.

Para MySQL, importe primeiro o esquema disponível em `lavacao.sql` e os dados de exemplo em `dadosLavacao.sql`.

## Deploy no Streamlit Community Cloud

1. Publique o projeto em um repositório Git.
2. Crie um aplicativo em https://share.streamlit.io/.
3. Selecione o repositório e use `src/app.py` como arquivo principal.
4. Configure `APP_ENV=mysql` e as demais variáveis MySQL em Secrets.