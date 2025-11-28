import datetime


class Pago:

    idPago=0

    def __init__(self, dni_cliente, tipo):
        
         if tipo != "anual" and tipo != "mensual":
            raise TypeError("tipo debe ser o 'mensual' o 'anual' ")

         Pago.idPago += 1 #incrementar el contador global
         self.idPago = Pago.idPago #guardar el id para este pago

         self.dni_cliente=dni_cliente
         self.fecha_pago= datetime.datetime.now()
         self.tipo= tipo #mensual o anual
         
        