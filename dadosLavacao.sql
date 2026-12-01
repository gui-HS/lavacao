USE lavacao_2026;

-- 1. Pessoas (clientes e funcionários)
INSERT INTO Pessoa (nome, cpf, endereco) VALUES
('Lucas Almeida', '111.222.333-44', 'Rua XV de Novembro, 120 - Centro'),
('Mariana Souza', '222.333.444-55', 'Av. Brasil, 450 - Jardim'),
('Rafael Costa', '333.444.555-66', 'Rua das Flores, 88 - Vila Nova'),
('Fernanda Lima', '444.555.666-77', 'Rua Paraná, 300 - Industrial');

-- 2. Clientes e Funcionários
INSERT INTO Cliente (pessoa_id) VALUES
(1),
(2);

INSERT INTO Funcionario (pessoa_id, comissao) VALUES
(3, 10.00),
(4, 12.50);

-- 3. Tipos de contato e contatos das pessoas
INSERT INTO Tipo_Contato (descricao) VALUES
('telefone'),
('email');

INSERT INTO Contato_da_Pessoa (pessoa_id, tipo_contato_id, descricao) VALUES
(1, 1, '47 99123 4567'),
(1, 2, 'lucas.almeida@exemplo.com'),
(2, 1, '47 99876 5432'),
(3, 1, '47 99555 1122'),
(4, 1, '47 99444 3322');

-- 4. Carros e Lavação
INSERT INTO Carro (cliente_id, placa, modelo, cor) VALUES
(1, 'ABC1D23', 'Honda Civic', 'Prata'),
(2, 'XYZ9K88', 'Hyundai HB20', 'Branco');

INSERT INTO Lavacao (carro_id, cliente_id, data_hora_entrega) VALUES
(1, 1, '2026-11-30 14:30:00');

-- 5. Animais e Atendimento Pet Shop
INSERT INTO Animal (cliente_id, nome, especie, raca, sexo) VALUES
(1, 'Thor', 'Canina', 'Golden Retriever', 'Macho'),
(2, 'Luna', 'Felina', 'SRD', 'Fêmea');

INSERT INTO Atendimento_pet (cliente_id, animal_id, hora_chegada, hora_retirada) VALUES
(1, 1, '2026-11-30 09:00:00', '2026-11-30 11:15:00');

-- 6. Tipos de serviço e Serviços
INSERT INTO Tipo_servico (descricao) VALUES
('pet shop'),
('mecânico'),
('lavação');

INSERT INTO Servico (tipo_servico_id, nome_servico, descricao, preco) VALUES
(1, 'Banho', 'Banho completo com shampoo neutro e secagem', 65.00),
(1, 'Tosa', 'Tosa higiênica e acabamento', 55.00),
(2, 'Troca de óleo', 'Troca de óleo do motor e filtro', 180.00),
(3, 'Lavagem completa', 'Lavagem externa, aspiração interna e cera', 70.00);

INSERT INTO Servico_no_atendimento_pet (id_atendimento, servico_id, funcionario_id, preco_cobrado) VALUES
(1, 1, 2, 65.00),
(1, 2, 2, 55.00);

-- 7. Produtos, Locais de venda e Abastecimento (ativa o trigger de estoque)
INSERT INTO Produto (nome, preco, qtd_atual) VALUES
('Água mineral 500ml', 4.00, 0),
('Sorvete de creme', 12.00, 0),
('Óleo lubrificante 5W30', 48.00, 0);

INSERT INTO Local_Venda (descricao) VALUES
('Loja de Conveniência'),
('Drive Thru');

INSERT INTO Abastecimento (produto_id, qtd_produto, data_entrega) VALUES
(1, 50, '2026-11-30'),
(2, 30, '2026-11-30'),
(3, 20, '2026-11-30');

-- 8. Venda e Item_de_Venda (ativa o trigger de baixa no estoque)

INSERT INTO Venda (cliente_id, carro_id, local_id, data, hora) VALUES
(1, 1, 2, '2026-11-30', '14:35:00');

INSERT INTO Item_de_Venda (id_venda, id_produto, quantidade, preco_unitario) VALUES
(1, 2, 2, 12.00);

-- 9. OS Mecânica, Serviço Realizado e Produto Adquirido (ativa o trigger de baixa no estoque)
INSERT INTO OS_Mecanica (carro_id, cliente_id, hora_entrada, hora_saida) VALUES
(2, 2, '2026-11-30 10:00:00', '2026-11-30 12:00:00');

INSERT INTO Servico_Realizado (id_osm, funcionario_id, servico_id, preco, hora_inicio, hora_fim) VALUES
(1, 2, 3, 180.00, '2026-11-30 10:15:00', '2026-11-30 11:00:00');

INSERT INTO Produto_Adquirido (id_osm, produto_id, funcionario_id, quantidade, preco) VALUES
(1, 3, 3, 4, 48.00);