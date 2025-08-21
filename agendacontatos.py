import re

def formatar_telefone(numero: str) -> str:
    digitos = re.sub(r"\D", "", numero)
    if len(digitos) == 10:      # fixo
        return f"({digitos[:2]}) {digitos[2:6]}-{digitos[6:]}"
    elif len(digitos) == 11:    # celular
        return f"({digitos[:2]}) {digitos[2:7]}-{digitos[7:]}"
    return numero

def listar_contatos(contatos):
    if not contatos:
        print("Nenhum contato na agenda.")
        return
    for i, contato in enumerate(contatos, start=1):
        fav = " (Favorito)" if contato.get("favorito") else ""
        tel = formatar_telefone(contato["telefone"])
        print(f"{i}. {contato['nome']} - {tel} - {contato['email']}{fav}")

def listar_favoritos(contatos):
    favoritos = [c for c in contatos if c.get("favorito")]
    if not favoritos:
        print("Nenhum favorito.")
        return
    listar_contatos(favoritos)

def editar_contato(contatos):
    if not contatos:
        print("Nenhum contato para editar.")
        return
    listar_contatos(contatos)
    try:
        idx = int(input("Digite o número do contato a ser editado: ")) - 1
    except ValueError:
        print("Entrada inválida.")
        return
    if not (0 <= idx < len(contatos)):
        print("Índice inválido.")
        return

    atual = contatos[idx]
    print("Deixe em branco para manter o valor atual.")
    nome = input(f"Nome [{atual['nome']}]: ").strip()
    telefone = input(f"Telefone [{atual['telefone']}]: ").strip()
    email = input(f"Email [{atual['email']}]: ").strip()
    fav_in = input(f"Favorito (s/n) [{'s' if atual['favorito'] else 'n'}]: ").lower().strip()

    if nome:     atual["nome"] = nome
    if telefone: atual["telefone"] = telefone
    if email:    atual["email"] = email
    if fav_in in ("s", "n"):
        atual["favorito"] = (fav_in == "s")

    print("Contato atualizado com sucesso!")

def apagar_contato(contatos):
    if not contatos:
        print("Nenhum contato para apagar.")
        return
    listar_contatos(contatos)
    try:
        idx = int(input("Digite o número do contato a apagar: ")) - 1
    except ValueError:
        print("Entrada inválida.")
        return
    if not (0 <= idx < len(contatos)):
        print("Índice inválido.")
        return
    removido = contatos.pop(idx)
    print(f"Contato '{removido['nome']}' removido.")

contatos = []

while True:
    print("\nMenu da Agenda de Contatos:")
    print("1. Adicionar Contato")
    print("2. Listar Contatos")
    print("3. Editar Contato")
    print("4. Contatos Favoritos")
    print("5. Apagar contato")
    print("6. Sair")

    escolha = input("Digite a sua escolha: ").strip()

    if escolha == '1':
        nome = input("Digite o nome do contato: ").strip()
        telefone = input("Digite o telefone do contato (apenas números): ").strip()
        email = input("Digite o email do contato: ").strip()
        favorito = input("O contato é favorito? (s/n): ").lower().strip() == 's'
        contatos.append({
            "nome": nome,
            "telefone": telefone,
            "email": email,
            "favorito": favorito
        })
        print(f"Contato {nome} adicionado com sucesso!")

    elif escolha == '2':
        listar_contatos(contatos)

    elif escolha == '3':
        editar_contato(contatos)

    elif escolha == '4':
        listar_favoritos(contatos)

    elif escolha == '5':
        apagar_contato(contatos)

    elif escolha == '6':
        print("Saindo da agenda...")
        break

    else:
        print("Opção inválida. Tente novamente.")
