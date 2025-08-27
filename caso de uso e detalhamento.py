class Produto: #criar a classe 
        def __init__(self, nome, codigo, validade, quantidade, local): # Construtor, self referencia o objeto, o resto é atributos
            self.nome = nome 
            self.codigo = codigo
            self.endereco = validade
            self.quantidade = quantidade
           

        def setNome(self, nome): #set método para definir o nome
            self.nome = nome 

        def setCodigo(self, codigo): 
            self.codigo = codigo 

        def setValidade(self, validade): #set método para definir o endereco
            self.validade = validade  

        def setquantidade(self, quantidade): 
            self.quantidade = quantidade

        def setLocal(self, local):
            self.local = local

        def getNome(self):  #get método para obter o nome
            return self.nome 
        
        def getCodigo(self): 
            return self.codigo

        def getValidade(self):  #get método para obter o nome
            return self.validade
        
        def getQuantidade(self): 
            return self.quantidade
        
        def getLocal(self):
            return self.local
        

class Cliente:
        def __init__(self, nome, cpf, metodo_pagamento):
            self.nome = nome
            self.cpf = cpf
            self.metodo_pagamento = metodo_pagamento

        def setNome(self, nome):
            self.nome = nome

        def setCpf(self, cpf):
            self.cpf = cpf

        def setMetodoPagamento(self, metodo_pagamento):
            self.metodo_pagamento = metodo_pagamento

        def getNome(self):
            return self.nome

        def getCpf(self):
            return self.cpf

        def getMetodoPagamento(self):
            return self.metodo_pagamento




estoque = []



def switch_case(option):
    match option:
        case 1:

            nome = input("Digite o nome do produto: ")
            codigo = input("Digite o código do produto: ")
            validade = input("Digite a validade do produto: ")
            quantidade = int(input("Digite a quantidade do produto: "))
            local = input("Digite o local do produto: ")
            produto = Produto(nome, codigo, validade, quantidade, local)
            estoque.append(Produto(nome, codigo, validade, quantidade, local))
            print(f"Produto cadastrado: {produto.getNome()}, Código: {produto.getCodigo()}, Validade: {produto.getValidade()}, Quantidade: {produto.getQuantidade()}, Local: {produto.getLocal()}")
            return "Opção 1 selecionada"
        
        case 2:
            return "Opção 2 selecionada"
        case 3:
            return "Opção 3 selecionada"
        case 4:
            return "Opção 4 selecionada"
        case 5:
            return "Opção 5 selecionada"
        case 6:
            return "Opção 6 selecionada"
        case _:
            return "Opção inválida"

# Exemplo de uso:
for i in range(1, 9):
    print(f"{i}: {switch_case(i)}")

    # Funções comuns em uma farmácia:
    # 1. Cadastro de produtos (medicamentos, itens de higiene, etc.)
    # 2. Consulta de estoque de produtos ok
    # 3. Cadastro de clientes
    # 4. Realização de vendas (registro de compras) ok DPS GERA A NF
    # 5. Controle de validade dos produtos dentro estoque
    # 9. Gerenciamento de fornecedores
