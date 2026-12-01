from datetime import date, datetime, time
from decimal import Decimal
from sqlalchemy import CheckConstraint, Date, DateTime, ForeignKey, Integer, Numeric, String, Text, Time, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.db import Base


class Pessoa(Base):
    __tablename__ = "Pessoa"
    pessoa_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    nome: Mapped[str] = mapped_column(String(120))
    cpf: Mapped[str] = mapped_column(String(14), unique=True)
    endereco: Mapped[str] = mapped_column(String(200))


class Cliente(Base):
    __tablename__ = "Cliente"
    cliente_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    pessoa_id: Mapped[int] = mapped_column(ForeignKey("Pessoa.pessoa_id", ondelete="RESTRICT"), unique=True)
    pessoa: Mapped["Pessoa"] = relationship()


class Funcionario(Base):
    __tablename__ = "Funcionario"
    funcionario_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    pessoa_id: Mapped[int] = mapped_column(ForeignKey("Pessoa.pessoa_id", ondelete="RESTRICT"), unique=True)
    comissao: Mapped[Decimal] = mapped_column(Numeric(10, 2), default=0)
    pessoa: Mapped["Pessoa"] = relationship()


class TipoContato(Base):
    __tablename__ = "Tipo_Contato"
    tipo_contato_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    descricao: Mapped[str] = mapped_column(String(40), unique=True)


class ContatoPessoa(Base):
    __tablename__ = "Contato_da_Pessoa"
    contato_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    pessoa_id: Mapped[int] = mapped_column(ForeignKey("Pessoa.pessoa_id", ondelete="CASCADE"))
    tipo_contato_id: Mapped[int] = mapped_column(ForeignKey("Tipo_Contato.tipo_contato_id", ondelete="RESTRICT"))
    descricao: Mapped[str] = mapped_column(String(120))


class Carro(Base):
    __tablename__ = "Carro"
    carro_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    cliente_id: Mapped[int] = mapped_column(ForeignKey("Cliente.cliente_id", ondelete="RESTRICT"))
    placa: Mapped[str] = mapped_column(String(10), unique=True)
    modelo: Mapped[str] = mapped_column(String(100))
    cor: Mapped[str] = mapped_column(String(40))


class Lavacao(Base):
    __tablename__ = "Lavacao"
    lavacao_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    carro_id: Mapped[int] = mapped_column(ForeignKey("Carro.carro_id", ondelete="RESTRICT"))
    cliente_id: Mapped[int] = mapped_column(ForeignKey("Cliente.cliente_id", ondelete="RESTRICT"))
    data_hora_entrega: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)


class Animal(Base):
    __tablename__ = "Animal"
    animal_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    cliente_id: Mapped[int] = mapped_column(ForeignKey("Cliente.cliente_id", ondelete="RESTRICT"))
    nome: Mapped[str] = mapped_column(String(100))
    especie: Mapped[str] = mapped_column(String(50))
    raca: Mapped[str] = mapped_column(String(80))
    sexo: Mapped[str] = mapped_column(String(15))


class AtendimentoPet(Base):
    __tablename__ = "Atendimento_pet"
    id_atendimento: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    cliente_id: Mapped[int] = mapped_column(ForeignKey("Cliente.cliente_id", ondelete="RESTRICT"))
    animal_id: Mapped[int] = mapped_column(ForeignKey("Animal.animal_id", ondelete="RESTRICT"))
    hora_chegada: Mapped[datetime] = mapped_column(DateTime)
    hora_retirada: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)


class TipoServico(Base):
    __tablename__ = "Tipo_servico"
    tipo_servico_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    descricao: Mapped[str] = mapped_column(String(40), unique=True)


class Servico(Base):
    __tablename__ = "Servico"
    servico_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    tipo_servico_id: Mapped[int] = mapped_column(ForeignKey("Tipo_servico.tipo_servico_id", ondelete="RESTRICT"))
    nome_servico: Mapped[str] = mapped_column(String(100))
    descricao: Mapped[str] = mapped_column(Text)
    preco: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    __table_args__ = (CheckConstraint("preco >= 0", name="chk_servico_preco"),)


class ServicoAtendimentoPet(Base):
    __tablename__ = "Servico_no_atendimento_pet"
    id_atendimento: Mapped[int] = mapped_column(ForeignKey("Atendimento_pet.id_atendimento", ondelete="CASCADE"), primary_key=True)
    servico_id: Mapped[int] = mapped_column(ForeignKey("Servico.servico_id", ondelete="RESTRICT"), primary_key=True)
    funcionario_id: Mapped[int] = mapped_column(ForeignKey("Funcionario.funcionario_id", ondelete="RESTRICT"))
    preco_cobrado: Mapped[Decimal] = mapped_column(Numeric(10, 2))


class Produto(Base):
    __tablename__ = "Produto"
    id_produto: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    nome: Mapped[str] = mapped_column(String(100))
    preco: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    qtd_atual: Mapped[int] = mapped_column(Integer, default=0)


class LocalVenda(Base):
    __tablename__ = "Local_Venda"
    local_id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    descricao: Mapped[str] = mapped_column(String(60), unique=True)


class Venda(Base):
    __tablename__ = "Venda"
    id_venda: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    cliente_id: Mapped[int | None] = mapped_column(ForeignKey("Cliente.cliente_id", ondelete="SET NULL"), nullable=True)
    carro_id: Mapped[int | None] = mapped_column(ForeignKey("Carro.carro_id", ondelete="SET NULL"), nullable=True)
    local_id: Mapped[int] = mapped_column(ForeignKey("Local_Venda.local_id", ondelete="RESTRICT"))
    data: Mapped[date] = mapped_column(Date)
    hora: Mapped[time] = mapped_column(Time)


class ItemVenda(Base):
    __tablename__ = "Item_de_Venda"
    id_venda: Mapped[int] = mapped_column(ForeignKey("Venda.id_venda", ondelete="CASCADE"), primary_key=True)
    id_produto: Mapped[int] = mapped_column(ForeignKey("Produto.id_produto", ondelete="RESTRICT"), primary_key=True)
    quantidade: Mapped[int] = mapped_column(Integer)
    preco_unitario: Mapped[Decimal] = mapped_column(Numeric(10, 2))


class Abastecimento(Base):
    __tablename__ = "Abastecimento"
    id_entrega: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    produto_id: Mapped[int] = mapped_column(ForeignKey("Produto.id_produto", ondelete="RESTRICT"))
    qtd_produto: Mapped[int] = mapped_column(Integer)
    data_entrega: Mapped[date] = mapped_column(Date)


class OSMecanica(Base):
    __tablename__ = "OS_Mecanica"
    id_osm: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    carro_id: Mapped[int] = mapped_column(ForeignKey("Carro.carro_id", ondelete="RESTRICT"))
    cliente_id: Mapped[int] = mapped_column(ForeignKey("Cliente.cliente_id", ondelete="RESTRICT"))
    hora_entrada: Mapped[datetime] = mapped_column(DateTime)
    hora_saida: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)


class ProdutoAdquirido(Base):
    __tablename__ = "Produto_Adquirido"
    id_produto_adquirido: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    id_osm: Mapped[int] = mapped_column(ForeignKey("OS_Mecanica.id_osm", ondelete="CASCADE"))
    produto_id: Mapped[int] = mapped_column(ForeignKey("Produto.id_produto", ondelete="RESTRICT"))
    funcionario_id: Mapped[int] = mapped_column(ForeignKey("Funcionario.funcionario_id", ondelete="RESTRICT"))
    quantidade: Mapped[int] = mapped_column(Integer)
    preco: Mapped[Decimal] = mapped_column(Numeric(10, 2))


class ServicoRealizado(Base):
    __tablename__ = "Servico_Realizado"
    id_servico_realizado: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    id_osm: Mapped[int] = mapped_column(ForeignKey("OS_Mecanica.id_osm", ondelete="CASCADE"))
    funcionario_id: Mapped[int] = mapped_column(ForeignKey("Funcionario.funcionario_id", ondelete="RESTRICT"))
    servico_id: Mapped[int] = mapped_column(ForeignKey("Servico.servico_id", ondelete="RESTRICT"))
    preco: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    hora_inicio: Mapped[datetime] = mapped_column(DateTime)
    hora_fim: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
