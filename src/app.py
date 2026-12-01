import os
import sys
from datetime import date, datetime, time
from decimal import Decimal

import pandas as pd
import streamlit as st
from sqlalchemy import inspect
from sqlalchemy.exc import IntegrityError

ROOT = os.path.dirname(os.path.dirname(__file__))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from src.db import Base, SessionLocal, engine
from src import models


st.set_page_config(page_title="Sistema Lavação", layout="wide")
Base.metadata.create_all(engine)


def seed_demo_data() -> None:
    session = SessionLocal()
    try:
        if session.query(models.Pessoa).count():
            return
        pessoas = [
            models.Pessoa(nome="Lucas Almeida", cpf="111.222.333-44", endereco="Rua XV de Novembro, 120 - Centro"),
            models.Pessoa(nome="Mariana Souza", cpf="222.333.444-55", endereco="Av. Brasil, 450 - Jardim"),
            models.Pessoa(nome="Rafael Costa", cpf="333.444.555-66", endereco="Rua das Flores, 88 - Vila Nova"),
            models.Pessoa(nome="Fernanda Lima", cpf="444.555.666-77", endereco="Rua Paraná, 300 - Industrial"),
        ]
        session.add_all(pessoas)
        session.flush()
        clientes = [models.Cliente(pessoa_id=pessoas[0].pessoa_id), models.Cliente(pessoa_id=pessoas[1].pessoa_id)]
        funcionarios = [models.Funcionario(pessoa_id=pessoas[2].pessoa_id, comissao=Decimal("10")), models.Funcionario(pessoa_id=pessoas[3].pessoa_id, comissao=Decimal("12.50"))]
        session.add_all(clientes + funcionarios)
        tipos_contato = [models.TipoContato(descricao="telefone"), models.TipoContato(descricao="email")]
        tipos_servico = [models.TipoServico(descricao="pet shop"), models.TipoServico(descricao="mecânico"), models.TipoServico(descricao="lavação")]
        locais = [models.LocalVenda(descricao="Loja de Conveniência"), models.LocalVenda(descricao="Drive Thru")]
        produtos = [
            models.Produto(nome="Água mineral 500ml", preco=Decimal("4"), qtd_atual=50),
            models.Produto(nome="Sorvete de creme", preco=Decimal("12"), qtd_atual=30),
            models.Produto(nome="Óleo lubrificante 5W30", preco=Decimal("48"), qtd_atual=20),
        ]
        session.add_all(tipos_contato + tipos_servico + locais + produtos)
        session.commit()
    finally:
        session.close()


seed_demo_data()


def model_label(name: str) -> str:
    return name.replace("_", " ")


ENTITY_NAMES = [
    "Pessoa", "Cliente", "Funcionario", "TipoContato", "ContatoPessoa", "Carro", "Lavacao",
    "Animal", "AtendimentoPet", "TipoServico", "Servico", "ServicoAtendimentoPet", "Produto",
    "LocalVenda", "Venda", "ItemVenda", "Abastecimento", "OSMecanica", "ProdutoAdquirido", "ServicoRealizado",
]
MODELS = {name: getattr(models, name) for name in ENTITY_NAMES}


def get_target_model(table_name: str):
    for model in MODELS.values():
        if model.__tablename__ == table_name:
            return model
    return None


def record_label(row) -> str:
    model = inspect(row).mapper.class_
    table_name = model.__tablename__
    row_values = {column.key: getattr(row, column.key) for column in inspect(model).columns}

    if table_name == "Pessoa":
        return f"{row_values.get('nome')} (CPF {row_values.get('cpf')})"
    if table_name == "Cliente":
        pessoa_nome = None
        if row_values.get("pessoa_id") is not None:
            session = SessionLocal()
            try:
                pessoa_nome = session.query(models.Pessoa.nome).filter(
                    models.Pessoa.pessoa_id == row_values["pessoa_id"]
                ).scalar()
            finally:
                session.close()
        suffix = f" - {pessoa_nome}" if pessoa_nome else ""
        return f"Cliente {row_values.get('cliente_id')}{suffix}"
    if table_name == "Funcionario":
        pessoa_nome = None
        if row_values.get("pessoa_id") is not None:
            session = SessionLocal()
            try:
                pessoa_nome = session.query(models.Pessoa.nome).filter(
                    models.Pessoa.pessoa_id == row_values["pessoa_id"]
                ).scalar()
            finally:
                session.close()
        suffix = f" - {pessoa_nome}" if pessoa_nome else ""
        return f"Funcionário {row_values.get('funcionario_id')}{suffix}"
    if table_name == "Carro":
        return f"{row_values.get('placa')} - {row_values.get('modelo')} ({row_values.get('cor')})"
    if table_name == "Produto":
        return f"{row_values.get('nome')} - R$ {row_values.get('preco')}"
    if table_name == "Servico":
        return f"{row_values.get('nome_servico')} - R$ {row_values.get('preco')}"
    if table_name == "Animal":
        return f"{row_values.get('nome')} - {row_values.get('especie')} - {row_values.get('raca')}"
    if table_name == "Venda":
        return f"Venda {row_values.get('id_venda')} - {row_values.get('data')} {row_values.get('hora')}"
    if table_name == "Lavacao":
        return f"Lavação {row_values.get('lavacao_id')}"
    if table_name == "Atendimento_pet":
        return f"Atendimento {row_values.get('id_atendimento')}"
    if table_name == "OS_Mecanica":
        return f"OS {row_values.get('id_osm')}"

    for preferred in ("descricao", "nome", "placa", "nome_servico", "cpf"):
        if preferred in row_values and row_values[preferred] is not None:
            return str(row_values[preferred])

    primary_key = inspect(model).primary_key
    if primary_key:
        return f"{primary_key[0].name} {getattr(row, primary_key[0].key)}"
    return str(row)


def to_python_value(column, value):
    if value is None:
        return None
    python_type = column.type.python_type
    if python_type is Decimal:
        return Decimal(str(value))
    if python_type is date:
        return value if isinstance(value, date) else date.fromisoformat(str(value))
    if python_type is time:
        return value if isinstance(value, time) else time.fromisoformat(str(value))
    if python_type is datetime:
        if isinstance(value, datetime):
            return value
        if isinstance(value, date):
            return datetime.combine(value, time.min)
        return datetime.fromisoformat(str(value))
    return value


def input_for_column(column, key: str, current=None):
    label = column.name
    foreign_key = next(iter(column.foreign_keys), None)
    if foreign_key:
        target_model = get_target_model(foreign_key.column.table.name)
        if target_model:
            session = SessionLocal()
            target_rows = session.query(target_model).all()
            session.close()
            if not target_rows:
                st.warning(f"Cadastre primeiro um registro em {model_label(target_model.__name__)}.")
                return None
            options = {record_label(row): getattr(row, foreign_key.column.key) for row in target_rows}
            labels = list(options)
            default_label = None
            if current is not None:
                for label_text, target_id in options.items():
                    if target_id == current:
                        default_label = label_text
                        break
            index = labels.index(default_label) if default_label in labels else 0
            selected_label = st.selectbox(label, labels, index=index, key=key)
            return options[selected_label]

    python_type = column.type.python_type
    if python_type is bool:
        return st.checkbox(label, value=bool(current), key=key)
    if python_type is int:
        return st.number_input(label, value=int(current or 0), step=1, key=key)
    if python_type is Decimal:
        return st.number_input(label, value=float(current or 0), step=0.01, format="%.2f", key=key)
    if python_type is date:
        value = current if isinstance(current, date) else date.today()
        return st.date_input(label, value=value, key=key)
    if python_type is datetime:
        if isinstance(current, datetime):
            default_date, default_time = current.date(), current.time().replace(microsecond=0)
        else:
            default_date, default_time = date.today(), time(12, 0)
        c1, c2 = st.columns(2)
        d = c1.date_input(f"{label} - data", value=default_date, key=f"{key}_date")
        t = c2.time_input(f"{label} - hora", value=default_time, key=f"{key}_time")
        return datetime.combine(d, t)
    if python_type is time:
        value = current if isinstance(current, time) else time(12, 0)
        return st.time_input(label, value=value, key=key)
    return st.text_input(label, value="" if current is None else str(current), key=key)


def row_values(row):
    return {column.name: getattr(row, column.key) for column in inspect(row).mapper.columns}


st.title("Sistema de Lavação")
st.caption("Gerenciamento de clientes, veículos, atendimento pet, mecânica, vendas e estoque")
entity_name = st.sidebar.selectbox("Entidade", ENTITY_NAMES, format_func=model_label)
model = MODELS[entity_name]
table = inspect(model)

tab_list, tab_create, tab_update, tab_delete = st.tabs(["Consultar", "Criar", "Atualizar", "Excluir"])

with tab_list:
    session = SessionLocal()
    rows = session.query(model).all()
    session.close()
    if rows:
        data = [row_values(row) for row in rows]
        st.dataframe(pd.DataFrame(data), use_container_width=True, hide_index=True)
    else:
        st.info("Nenhum registro encontrado.")

editable_columns = [column for column in table.columns if not column.primary_key or not column.autoincrement]

with tab_create:
    with st.form(f"create_{entity_name}", clear_on_submit=True):
        values = {}
        for column in editable_columns:
            values[column.key] = input_for_column(column, f"create_{entity_name}_{column.key}")
        submitted = st.form_submit_button("Cadastrar")
        if submitted:
            try:
                session = SessionLocal()
                record = model(**{key: to_python_value(next(c for c in table.columns if c.key == key), value) for key, value in values.items()})
                session.add(record)
                session.commit()
                st.success("Registro criado.")
            except IntegrityError as exc:
                session.rollback()
                st.error(f"Não foi possível criar: {exc.orig}")
            finally:
                session.close()

with tab_update:
    session = SessionLocal()
    rows = session.query(model).all()
    if rows:
        options = {record_label(row): row for row in rows}
        selected = st.selectbox("Registro", list(options), key=f"update_select_{entity_name}")
        row = options[selected]
        with st.form(f"update_{entity_name}"):
            values = {}
            for column in editable_columns:
                values[column.key] = input_for_column(column, f"update_{entity_name}_{column.key}", getattr(row, column.key))
            if st.form_submit_button("Salvar alterações"):
                try:
                    for key, value in values.items():
                        column = next(c for c in table.columns if c.key == key)
                        setattr(row, key, to_python_value(column, value))
                    session.commit()
                    st.success("Registro atualizado.")
                except IntegrityError as exc:
                    session.rollback()
                    st.error(f"Não foi possível atualizar: {exc.orig}")
    else:
        st.info("Não há registros para atualizar.")
    session.close()

with tab_delete:
    session = SessionLocal()
    rows = session.query(model).all()
    if rows:
        options = {record_label(row): row for row in rows}
        selected = st.selectbox("Registro", list(options), key=f"delete_select_{entity_name}")
        if st.button("Excluir registro", key=f"delete_{entity_name}", type="secondary"):
            try:
                session.delete(options[selected])
                session.commit()
                st.success("Registro excluído.")
            except IntegrityError as exc:
                session.rollback()
                st.error(f"Não foi possível excluir: o registro está associado a outros dados.")
    else:
        st.info("Não há registros para excluir.")
    session.close()
