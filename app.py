from modelos.restaurante import Restaurante

restaurante_madeiro = Restaurante('madeiro', 'goumert')
restaurante_mexicano = Restaurante('mexican food', 'mexicano')
restaurante_pizza = Restaurante ('mineiro', 'pizza')
restaurante_mcdonald = Restaurante('mcdonald','lanches')

restaurante_madeiro.alterar_estado()
restaurante_madeiro.receber_avaliacao('lucas', 5)
restaurante_madeiro.receber_avaliacao('marcia', 3)
restaurante_madeiro.receber_avaliacao('laisa', 2)
restaurante_madeiro.receber_avaliacao('ana liz', 5)

restaurante_mexicano.alterar_estado()
restaurante_mexicano.receber_avaliacao('lucas', 5)
restaurante_mexicano.receber_avaliacao('marcia', 4)
restaurante_mexicano.receber_avaliacao('laisa', 5)
restaurante_mexicano.receber_avaliacao('ana liz', 5)


def main():
    Restaurante.listar_restaurantes()

if __name__ == '__main__':
    main()

