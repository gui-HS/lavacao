CREATE DATABASE IF NOT EXISTS lavacao_2026
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE lavacao_2026;

-- 04. Pessoa
CREATE TABLE Pessoa (
    pessoa_id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(120) NOT NULL,
    cpf VARCHAR(14) NOT NULL UNIQUE,
    endereco VARCHAR(200) NOT NULL
) ENGINE=InnoDB;

-- 03. Cliente
CREATE TABLE Cliente (
    cliente_id INT AUTO_INCREMENT PRIMARY KEY,
    pessoa_id INT NOT NULL UNIQUE,
    CONSTRAINT fk_cliente_pessoa
        FOREIGN KEY (pessoa_id) REFERENCES Pessoa(pessoa_id)
        ON UPDATE CASCADE ON DELETE RESTRICT
) ENGINE=InnoDB;

-- 09. Funcionario
CREATE TABLE Funcionario (
    funcionario_id INT AUTO_INCREMENT PRIMARY KEY,
    pessoa_id INT NOT NULL UNIQUE,
    comissao DECIMAL(10,2) NOT NULL DEFAULT 0.00,
    CONSTRAINT fk_funcionario_pessoa
        FOREIGN KEY (pessoa_id) REFERENCES Pessoa(pessoa_id)
        ON UPDATE CASCADE ON DELETE RESTRICT,
    CONSTRAINT chk_funcionario_comissao
        CHECK (comissao >= 0.00)
) ENGINE=InnoDB;

-- 05. Tipo_Contato
CREATE TABLE Tipo_Contato (
    tipo_contato_id INT AUTO_INCREMENT PRIMARY KEY,
    descricao VARCHAR(40) NOT NULL UNIQUE
) ENGINE=InnoDB;

-- 06. Contato_da_Pessoa
CREATE TABLE Contato_da_Pessoa (
    contato_id INT AUTO_INCREMENT PRIMARY KEY,
    pessoa_id INT NOT NULL,
    tipo_contato_id INT NOT NULL,
    descricao VARCHAR(120) NOT NULL,
    CONSTRAINT fk_contato_pessoa
        FOREIGN KEY (pessoa_id) REFERENCES Pessoa(pessoa_id)
        ON UPDATE CASCADE ON DELETE CASCADE,
    CONSTRAINT fk_contato_tipo
        FOREIGN KEY (tipo_contato_id) REFERENCES Tipo_Contato(tipo_contato_id)
        ON UPDATE CASCADE ON DELETE RESTRICT
) ENGINE=InnoDB;

-- 02. Carro
CREATE TABLE Carro (
    carro_id INT AUTO_INCREMENT PRIMARY KEY,
    cliente_id INT NOT NULL,
    placa VARCHAR(10) NOT NULL UNIQUE,
    modelo VARCHAR(100) NOT NULL,
    cor VARCHAR(40) NOT NULL,
    CONSTRAINT fk_carro_cliente
        FOREIGN KEY (cliente_id) REFERENCES Cliente(cliente_id)
        ON UPDATE CASCADE ON DELETE RESTRICT
) ENGINE=InnoDB;

-- 01. Lavacao
CREATE TABLE Lavacao (
    lavacao_id INT AUTO_INCREMENT PRIMARY KEY,
    carro_id INT NOT NULL,
    cliente_id INT NOT NULL,
    data_hora_entrega DATETIME NULL,
    CONSTRAINT fk_lavacao_carro
        FOREIGN KEY (carro_id) REFERENCES Carro(carro_id)
        ON UPDATE CASCADE ON DELETE RESTRICT,
    CONSTRAINT fk_lavacao_cliente
        FOREIGN KEY (cliente_id) REFERENCES Cliente(cliente_id)
        ON UPDATE CASCADE ON DELETE RESTRICT
) ENGINE=InnoDB;

-- 12. Animal
CREATE TABLE Animal (
    animal_id INT AUTO_INCREMENT PRIMARY KEY,
    cliente_id INT NOT NULL,
    nome VARCHAR(100) NOT NULL,
    especie VARCHAR(50) NOT NULL,
    raca VARCHAR(80) NOT NULL,
    sexo VARCHAR(15) NOT NULL,
    CONSTRAINT fk_animal_cliente
        FOREIGN KEY (cliente_id) REFERENCES Cliente(cliente_id)
        ON UPDATE CASCADE ON DELETE RESTRICT
) ENGINE=InnoDB;

-- 07. Atendimento_pet
CREATE TABLE Atendimento_pet (
    id_atendimento INT AUTO_INCREMENT PRIMARY KEY,
    cliente_id INT NOT NULL,
    animal_id INT NOT NULL,
    hora_chegada DATETIME NOT NULL,
    hora_retirada DATETIME NULL,
    CONSTRAINT fk_atendimento_pet_cliente
        FOREIGN KEY (cliente_id) REFERENCES Cliente(cliente_id)
        ON UPDATE CASCADE ON DELETE RESTRICT,
    CONSTRAINT fk_atendimento_pet_animal
        FOREIGN KEY (animal_id) REFERENCES Animal(animal_id)
        ON UPDATE CASCADE ON DELETE RESTRICT,
    CONSTRAINT chk_atendimento_pet_horarios
        CHECK (hora_retirada IS NULL OR hora_retirada >= hora_chegada)
) ENGINE=InnoDB;

-- 11. Tipo_servico
CREATE TABLE Tipo_servico (
    tipo_servico_id INT AUTO_INCREMENT PRIMARY KEY,
    descricao VARCHAR(40) NOT NULL UNIQUE
) ENGINE=InnoDB;

-- 10. Servico
CREATE TABLE Servico (
    servico_id INT AUTO_INCREMENT PRIMARY KEY,
    tipo_servico_id INT NOT NULL,
    nome_servico VARCHAR(100) NOT NULL,
    descricao TEXT NOT NULL,
    preco DECIMAL(10,2) NOT NULL,
    CONSTRAINT fk_servico_tipo
        FOREIGN KEY (tipo_servico_id) REFERENCES Tipo_servico(tipo_servico_id)
        ON UPDATE CASCADE ON DELETE RESTRICT,
    CONSTRAINT chk_servico_preco
        CHECK (preco >= 0.00)
) ENGINE=InnoDB;

-- 08. Servico_no_atendimento_pet
CREATE TABLE Servico_no_atendimento_pet (
    id_atendimento INT NOT NULL,
    servico_id INT NOT NULL,
    funcionario_id INT NOT NULL,
    preco_cobrado DECIMAL(10,2) NOT NULL,
    PRIMARY KEY (id_atendimento, servico_id),
    CONSTRAINT fk_sap_atendimento
        FOREIGN KEY (id_atendimento) REFERENCES Atendimento_pet(id_atendimento)
        ON UPDATE CASCADE ON DELETE CASCADE,
    CONSTRAINT fk_sap_servico
        FOREIGN KEY (servico_id) REFERENCES Servico(servico_id)
        ON UPDATE CASCADE ON DELETE RESTRICT,
    CONSTRAINT fk_sap_funcionario
        FOREIGN KEY (funcionario_id) REFERENCES Funcionario(funcionario_id)
        ON UPDATE CASCADE ON DELETE RESTRICT,
    CONSTRAINT chk_sap_preco
        CHECK (preco_cobrado >= 0.00)
) ENGINE=InnoDB;

-- 13. Produto
CREATE TABLE Produto (
    id_produto INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    preco DECIMAL(10,2) NOT NULL,
    qtd_atual INT NOT NULL DEFAULT 0,
    CONSTRAINT chk_produto_preco
        CHECK (preco >= 0.00),
    CONSTRAINT chk_produto_estoque
        CHECK (qtd_atual >= 0)
) ENGINE=InnoDB;

-- 16. Local_Venda
CREATE TABLE Local_Venda (
    local_id INT AUTO_INCREMENT PRIMARY KEY,
    descricao VARCHAR(60) NOT NULL UNIQUE
) ENGINE=InnoDB;

-- 14. Venda
CREATE TABLE Venda (
    id_venda INT AUTO_INCREMENT PRIMARY KEY,
    cliente_id INT NULL,
    carro_id INT NULL,
    local_id INT NOT NULL,
    data DATE NOT NULL,
    hora TIME NOT NULL,
    CONSTRAINT fk_venda_cliente
        FOREIGN KEY (cliente_id) REFERENCES Cliente(cliente_id)
        ON UPDATE CASCADE ON DELETE SET NULL,
    CONSTRAINT fk_venda_carro
        FOREIGN KEY (carro_id) REFERENCES Carro(carro_id)
        ON UPDATE CASCADE ON DELETE SET NULL,
    CONSTRAINT fk_venda_local
        FOREIGN KEY (local_id) REFERENCES Local_Venda(local_id)
        ON UPDATE CASCADE ON DELETE RESTRICT
) ENGINE=InnoDB;

-- 15. Item_de_Venda
CREATE TABLE Item_de_Venda (
    id_venda INT NOT NULL,
    id_produto INT NOT NULL,
    quantidade INT NOT NULL,
    preco_unitario DECIMAL(10,2) NOT NULL,
    PRIMARY KEY (id_venda, id_produto),
    CONSTRAINT fk_item_venda_venda
        FOREIGN KEY (id_venda) REFERENCES Venda(id_venda)
        ON UPDATE CASCADE ON DELETE CASCADE,
    CONSTRAINT fk_item_venda_produto
        FOREIGN KEY (id_produto) REFERENCES Produto(id_produto)
        ON UPDATE CASCADE ON DELETE RESTRICT,
    CONSTRAINT chk_item_venda_qtd
        CHECK (quantidade > 0),
    CONSTRAINT chk_item_venda_preco
        CHECK (preco_unitario >= 0.00)
) ENGINE=InnoDB;

-- 17. Abastecimento
CREATE TABLE Abastecimento (
    id_entrega INT AUTO_INCREMENT PRIMARY KEY,
    produto_id INT NOT NULL,
    qtd_produto INT NOT NULL,
    data_entrega DATE NOT NULL,
    CONSTRAINT fk_abastecimento_produto
        FOREIGN KEY (produto_id) REFERENCES Produto(id_produto)
        ON UPDATE CASCADE ON DELETE RESTRICT,
    CONSTRAINT chk_abastecimento_qtd
        CHECK (qtd_produto > 0)
) ENGINE=InnoDB;

-- 18. OS_Mecanica
CREATE TABLE OS_Mecanica (
    id_osm INT AUTO_INCREMENT PRIMARY KEY,
    carro_id INT NOT NULL,
    cliente_id INT NOT NULL,
    hora_entrada DATETIME NOT NULL,
    hora_saida DATETIME NULL,
    CONSTRAINT fk_osm_carro
        FOREIGN KEY (carro_id) REFERENCES Carro(carro_id)
        ON UPDATE CASCADE ON DELETE RESTRICT,
    CONSTRAINT fk_osm_cliente
        FOREIGN KEY (cliente_id) REFERENCES Cliente(cliente_id)
        ON UPDATE CASCADE ON DELETE RESTRICT,
    CONSTRAINT chk_osm_horarios
        CHECK (hora_saida IS NULL OR hora_saida >= hora_entrada)
) ENGINE=InnoDB;

-- 19. Produto_Adquirido
CREATE TABLE Produto_Adquirido (
    id_produto_adquirido INT AUTO_INCREMENT PRIMARY KEY,
    id_osm INT NOT NULL,
    produto_id INT NOT NULL,
    funcionario_id INT NOT NULL,
    quantidade INT NOT NULL,
    preco DECIMAL(10,2) NOT NULL,
    CONSTRAINT fk_pa_osm
        FOREIGN KEY (id_osm) REFERENCES OS_Mecanica(id_osm)
        ON UPDATE CASCADE ON DELETE CASCADE,
    CONSTRAINT fk_pa_produto
        FOREIGN KEY (produto_id) REFERENCES Produto(id_produto)
        ON UPDATE CASCADE ON DELETE RESTRICT,
    CONSTRAINT fk_pa_funcionario
        FOREIGN KEY (funcionario_id) REFERENCES Funcionario(funcionario_id)
        ON UPDATE CASCADE ON DELETE RESTRICT,
    CONSTRAINT chk_pa_qtd
        CHECK (quantidade > 0),
    CONSTRAINT chk_pa_preco
        CHECK (preco >= 0.00)
) ENGINE=InnoDB;

-- 20. Servico_Realizado
CREATE TABLE Servico_Realizado (
    id_servico_realizado INT AUTO_INCREMENT PRIMARY KEY,
    id_osm INT NOT NULL,
    funcionario_id INT NOT NULL,
    servico_id INT NOT NULL,
    preco DECIMAL(10,2) NOT NULL,
    hora_inicio DATETIME NOT NULL,
    hora_fim DATETIME NULL,
    CONSTRAINT fk_sr_osm
        FOREIGN KEY (id_osm) REFERENCES OS_Mecanica(id_osm)
        ON UPDATE CASCADE ON DELETE CASCADE,
    CONSTRAINT fk_sr_funcionario
        FOREIGN KEY (funcionario_id) REFERENCES Funcionario(funcionario_id)
        ON UPDATE CASCADE ON DELETE RESTRICT,
    CONSTRAINT fk_sr_servico
        FOREIGN KEY (servico_id) REFERENCES Servico(servico_id)
        ON UPDATE CASCADE ON DELETE RESTRICT,
    CONSTRAINT chk_sr_preco
        CHECK (preco >= 0.00),
    CONSTRAINT chk_sr_horarios
        CHECK (hora_fim IS NULL OR hora_fim >= hora_inicio)
) ENGINE=InnoDB;

-- ==========================================
-- TRIGGERS DE CONTROLE DE ESTOQUE
-- ==========================================
DELIMITER $$

CREATE TRIGGER trg_abastecimento_after_insert
AFTER INSERT ON Abastecimento
FOR EACH ROW
BEGIN
    UPDATE Produto
       SET qtd_atual = qtd_atual + NEW.qtd_produto
     WHERE id_produto = NEW.produto_id;
END$$

CREATE TRIGGER trg_item_venda_before_insert
BEFORE INSERT ON Item_de_Venda
FOR EACH ROW
BEGIN
    DECLARE v_estoque INT;

    SELECT qtd_atual INTO v_estoque
      FROM Produto
     WHERE id_produto = NEW.id_produto
     FOR UPDATE;

    IF v_estoque IS NULL OR v_estoque < NEW.quantidade THEN
        SIGNAL SQLSTATE '45000'
            SET MESSAGE_TEXT = 'Estoque insuficiente para concluir a venda.';
    END IF;

    UPDATE Produto
       SET qtd_atual = qtd_atual - NEW.quantidade
     WHERE id_produto = NEW.id_produto;
END$$

CREATE TRIGGER trg_produto_adquirido_before_insert
BEFORE INSERT ON Produto_Adquirido
FOR EACH ROW
BEGIN
    DECLARE v_estoque INT;

    SELECT qtd_atual INTO v_estoque
      FROM Produto
     WHERE id_produto = NEW.produto_id
     FOR UPDATE;

    IF v_estoque IS NULL OR v_estoque < NEW.quantidade THEN
        SIGNAL SQLSTATE '45000'
            SET MESSAGE_TEXT = 'Estoque insuficiente para registrar o produto na OS.';
    END IF;

    UPDATE Produto
       SET qtd_atual = qtd_atual - NEW.quantidade
     WHERE id_produto = NEW.produto_id;
END$$

DELIMITER ;