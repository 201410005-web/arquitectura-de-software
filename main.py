class SistemaPedidos:
    _instancia = None

    def __new__(cls):
        if cls._instancia is None:
            cls._instancia = super(SistemaPedidos, cls).__new__(cls)
        return cls._instancia

    def registrar_pedido(self, pedido):
        print(f"Pedido registrado para {pedido.cliente}: {pedido.comida}"

class Pedido:

    def __init__(self, cliente, comida):
        self.cliente = cliente
        self.comida = comida

class DeliveryMoto:

    def entrega_moto(self):
        print("Entrega realizada mediante motocicleta")


class AdapterDelivery:

    def __init__(self, delivery):
        self.delivery = delivery

    def entregar(self):
        self.delivery.entrega_moto()



class Observador(ABC):

    @abstractmethod
    def actualizar(self, mensaje):
        pass


class Cliente(Observador):

    def __init__(self, nombre):
        self.nombre = nombre

    def actualizar(self, mensaje):
        print(f"{self.nombre} recibió notificación: {mensaje}")


class Notificador:

    def __init__(self):
        self.observadores = []

    def agregar(self, observador):
        self.observadores.append(observador)

    def notificar(self, mensaje):
        for observador in self.observadores:
            observador.actualizar(mensaje)

if __name__ == "__main__":
    sistema = SistemaPedidos()

 
    pedido = Pedido("Jose Guillermo", "Pizza")
    sistema.registrar_pedido(pedido)


    cliente = Cliente("Jose Guillermo")

    notificador = Notificador()
    notificador.agregar(cliente)

  
    delivery = DeliveryMoto()
    adapter = AdapterDelivery(delivery)

    adapter.entregar()

   
    notificador.notificar("Su pedido está listo y en camino")
