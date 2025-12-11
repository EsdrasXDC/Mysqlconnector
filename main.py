from database import Database
from models import Pedido, ItemPedido
from control import PedidoControl

if __name__ == "__main__":
    db = Database(host='localhost', user='root', password='Luffy93697406', database='db_pedidos')
    control = PedidoControl(db)

    # --- Inserção ---
    pedido = Pedido(cliente="Claudio Ulisse")
    pedido.add_item(ItemPedido("Produto A", 2, 50.0, "Categoria 1"))
    pedido.add_item(ItemPedido("Produto B", 1, 100.0, "Categoria 2"))
    control.salvar_pedido(pedido)
    print(f"Pedido inserido com ID: {pedido.id}")

    # --- Atualização ---
    pedido.cliente = "Claudio Atualizado"
    control.atualizar_pedido(pedido)
    print("Pedido atualizado.")

    # --- Listagem ---
    pedidos = control.listar_pedidos_com_itens()
    for p in pedidos:
        print(f"Pedido {p.id} - Cliente: {p.cliente}")
        for i in p.itens:
            print(f"  Produto: {i.produto}, Quantidade: {i.quantidade}, Preço: {i.preco}, Categoria: {i.categoria}")

    # --- Deleção ---
    control.deletar_pedido(pedido.id)
    print(f"Pedido {pedido.id} deletado.")

    db.close()
