import json

ARQUIVO = "estoque.json"

def carregar_estoque():
    try:
        with open(ARQUIVO, "r") as f:
            return json.load(f)
    except:
        return {}

def salvar_estoque(estoque):
    with open(ARQUIVO, "w") as f:
        json.dump(estoque, f, indent=4)

estoque = carregar_estoque()

def cadastrar_produto():
    nome = input("Nome do produto: ")
    if nome in estoque:
        print("⚠️ Produto já existe!")
        return
    quantidade = int(input("Quantidade inicial: "))
    estoque[nome] = quantidade
    salvar_estoque(estoque)
    print("✅ Produto cadastrado!")

def listar_produtos():
    print("\n📦 ESTOQUE:")
    if not estoque:
        print("Nenhum produto cadastrado.")
    for produto, qtd in estoque.items():
        alerta = " ⚠️ BAIXO" if qtd <= 5 else ""
        print(f"{produto}: {qtd}{alerta}")

def buscar_produto():
    nome = input("Digite o nome do produto: ")
    if nome in estoque:
        print(f"🔎 {nome}: {estoque[nome]} unidades")
    else:
        print("❌ Produto não encontrado!")

def remover_produto():
    nome = input("Produto a remover: ")
    if nome in estoque:
        del estoque[nome]
        salvar_estoque(estoque)
        print("🗑️ Produto removido!")
    else:
        print("❌ Produto não encontrado!")

def entrada_estoque():
    nome = input("Produto: ")
    qtd = int(input("Quantidade a adicionar: "))
    if nome in estoque:
        estoque[nome] += qtd
        salvar_estoque(estoque)
        print("✅ Entrada registrada!")
    else:
        print("❌ Produto não encontrado!")

def saida_estoque():
    nome = input("Produto: ")
    qtd = int(input("Quantidade a retirar: "))
    if nome in estoque:
        if estoque[nome] >= qtd:
            estoque[nome] -= qtd
            salvar_estoque(estoque)
            print("✅ Saída registrada!")
        else:
            print("❌ Estoque insuficiente!")
    else:
        print("❌ Produto não encontrado!")

def relatorio_estoque():
    total_produtos = len(estoque)
    total_itens = sum(estoque.values())

    texto = "\n📊 RELATÓRIO DE ESTOQUE\n"
    texto += f"Total de produtos: {total_produtos}\n"
    texto += f"Quantidade total em estoque: {total_itens}\n"

    texto += "\n⚠️ Produtos com estoque baixo (<=5):\n"
    for produto, qtd in estoque.items():
        if qtd <= 5:
            texto += f"{produto}: {qtd}\n"

    print(texto)

    with open("relatorio.txt", "w", encoding="utf-8") as f:
        f.write(texto)

    print("📁 Relatório salvo em relatorio.txt")

while True:
    print("\n1 - Cadastrar\n2 - Listar\n3 - Entrada\n4 - Saída\n5 - Buscar\n6 - Remover\n7 - Relatório\n0 - Sair")
    opcao = input("Escolha: ")

    if opcao == "1":
        cadastrar_produto()
    elif opcao == "2":
        listar_produtos()
    elif opcao == "3":
        entrada_estoque()
    elif opcao == "4":
        saida_estoque()
    elif opcao == "5":
        buscar_produto()
    elif opcao == "6":
        remover_produto()
    elif opcao == "7":
       relatorio_estoque()
    elif opcao == "0":
        break