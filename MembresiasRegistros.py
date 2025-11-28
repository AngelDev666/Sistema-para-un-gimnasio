
from Membresia import Membresia
from datetime import datetime, timedelta
from clientesRegistros import clientesRegistros

class MembresiasRegistros:
    
    membresiasLista = [] 

    @classmethod
    def buscar_membresia_por_dni(cls, dni_cliente):
        """Busca una membresía por DNI y la devuelve si la encuentra."""
        for membresia in cls.membresiasLista:
            if membresia.dniCliente == dni_cliente:
                return membresia
        return None

    @classmethod     
    def crear_o_renovar_membresia(cls, tipo, dni_cliente):
        """Crea una nueva membresía o renueva una existente."""
        
        membresia_existente = cls.buscar_membresia_por_dni(dni_cliente)
        
        if membresia_existente:
            print(f"Cliente con DNI {dni_cliente} ya tiene una membresía. Renovando...")
            membresia_existente.renovar(tipo)
        else:
            print(f"Creando nueva membresía para el cliente con DNI {dni_cliente}...")
            nueva_membresia = Membresia(tipo, dni_cliente)
            cls.membresiasLista.append(nueva_membresia)
            print(f"Nueva membresía creada con ID {nueva_membresia.idMembresia}.")

    @classmethod
    def consultar_por_cliente(cls, dni_cliente):
       """Consulta y muestra la información de la membresía de un cliente."""
       membresia = cls.buscar_membresia_por_dni(dni_cliente)
       if membresia:
           cliente_encontrado = None
           for cliente in clientesRegistros.clientesGymLista:
               if cliente.dni == dni_cliente:
                   cliente_encontrado = cliente
                   break
           
           print(f"--- Información de la Membresía ---")
           print(f"  ID: {membresia.idMembresia}")
           print(f"  DNI Cliente: {membresia.dniCliente}")
           if cliente_encontrado:
               print(f"  Email: {cliente_encontrado.email}")
               print(f"  Teléfono: {cliente_encontrado.telefono}")
           print(f"  Tipo: {membresia._Membresia__tipo}")
           print(f"  Fecha de Inicio: {membresia.fechaInicio.strftime('%Y-%m-%d')}")
           print(f"  Fecha de Fin: {membresia.fechafin.strftime('%Y-%m-%d')}")
           print(f"  Estado: {'Activa' if membresia.activa else 'Inactiva'}")
           print(f"---------------------------------")
       else:
           print(f"No se encontró ninguna membresía para el cliente con DNI {dni_cliente}.")
    
            
       
