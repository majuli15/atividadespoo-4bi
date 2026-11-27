class Produto:
    def __init__(self, nome, preco, tamanho):
        if not isinstance(nome, str) or not nome.strip():
            raise ValueError("O nome nao pode ficar vazio.")

        if isinstance(preco, bool) or not isinstance(preco, (int, float)):
            raise ValueError("O preco deve ser um numero.")

        if preco <= 0:
            raise ValueError("O preco deve ser maior que zero.")

        if not isinstance(tamanho, str) or not tamanho.strip():
            raise ValueError("O tamanho nao pode ficar vazio.")

        self.nome = nome
        self.preco = preco
        self.tamanho = tamanho

    def apresentar(self):
        print(f"Produto: {self.nome}")
        print(f"Preco: R$ {self.preco:.2f}")
        print(f"Tamanho: {self.tamanho}")


class RoupaFeminina(Produto):
    def __init__(self, nome, preco, tamanho, estilo):
        super().__init__(nome, preco, tamanho)
        if not isinstance(estilo, str) or not estilo.strip():
            raise ValueError("O estilo nao pode ficar vazio.")
        self.estilo = estilo

    def apresentar(self):
        print("\n--- ROUPA FEMININA ---")
        super().apresentar()
        print(f"Estilo: {self.estilo}")


class RoupaMasculina(Produto):
    def __init__(self, nome, preco, tamanho, tipo):
        super().__init__(nome, preco, tamanho)
        if not isinstance(tipo, str) or not tipo.strip():
            raise ValueError("O tipo nao pode ficar vazio.")
        self.tipo = tipo

    def apresentar(self):
        print("\n--- ROUPA MASCULINA ---")
        super().apresentar()
        print(f"Tipo: {self.tipo}")


def mostrar_catalogo(produtos):
    print("\n===== CATALOGO BRIA =====")

    for produto in produtos:
        produto.apresentar()


def calcular_media(produtos):
    if not produtos:
        print("Nao existem produtos para calcular a media.")
        return None

    media = sum(p.preco for p in produtos) / len(produtos)
    print(f"Media dos precos: R$ {media:.2f}")
    return media


def consultar_produto(produtos):
    if not produtos:
        print("Nao existem produtos para consultar.")
        return None

    while True:
        try:
            numero = int(input(
                f"Digite o numero do produto (1 a {len(produtos)}): "
            ))

            if numero < 1 or numero > len(produtos):
                print(
                    f"Produto nao encontrado. "
                    f"Escolha de 1 a {len(produtos)}."
                )
                continue

            produto = produtos[numero - 1]
        except ValueError:
            print("Entrada invalida! Digite apenas numeros.")
        else:
            produto.apresentar()
            return produto


def ler_opcao():
    while True:
        try:
            opcao = int(input("Escolha uma opcao: "))

            if opcao not in (1, 2, 3, 4):
                print("Opcao invalida! Digite de 1 a 4.")
                continue

            return opcao
        except ValueError:
            print("Entrada invalida! Digite apenas numeros.")


def main():
    produtos = [
        RoupaFeminina(
            "Vestido Floral", 159.90, "M", "Casual"
        ),
        RoupaFeminina(
            "Blusa Cropped", 79.90, "P", "Moderno"
        ),
        RoupaMasculina(
            "Camiseta Basica", 59.90, "G", "Camiseta"
        ),
        RoupaMasculina(
            "Calca Jeans", 139.90, "42", "Calca"
        ),
    ]

    while True:
        print("\n==============================")
        print("      BRIA - LOJA DE ROUPAS")
        print("==============================")
        print("1. Ver catalogo")
        print("2. Consultar produto")
        print("3. Calcular media dos precos")
        print("4. Sair")

        opcao = ler_opcao()

        if opcao == 1:
            mostrar_catalogo(produtos)
        elif opcao == 2:
            consultar_produto(produtos)
        elif opcao == 3:
            calcular_media(produtos)
        elif opcao == 4:
            print("Obrigada por visitar a BRIA!")
            break


if __name__ == "__main__":
    main()
