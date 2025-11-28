import datetime
from Pago import Pago

# Esta clase funciona como una base de datos inmutable a la cual las otras clases
#pueden consultar y almacenar datos en el atributo de clase (LISTA)
class PagosRegistros:
 
    historial_pagos_lista = [] 


    @classmethod
    def registra_pago(cls, dni_cliente, tipo):

        new_pago = Pago(dni_cliente, tipo)

        cls.historial_pagos_lista.append(new_pago)

    @classmethod
    def consultar_pago_cliente(cls, dni_cliente):

         for pago in cls.historial_pagos_lista:
            
            if dni_cliente == pago.dni_cliente:
                    print("idPago: " + pago.idPago + "dni_cliente:"  +pago.dni_cliente + 
                          "fechaPago: " + pago.fecha_pago + "tipo :" + pago.tipo )
                    
                    return

         print("No existen pagos de este cliente")
       

    


       