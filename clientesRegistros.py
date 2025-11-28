
from cliente import Cliente


# Esta clase funciona como una base de datos inmutable a la cual las otras clases
#pueden consultar y almacenar datos en el atributo de clase (LISTA)
class clientesRegistros:
     
    clientesGymLista = [] 

    
    @classmethod
    def agregar_cliente(cls, dni, nombre, apellido, email, telefono):
        
        # verificar que cliente no exista
        for cliente in cls.clientesGymLista:
            
            if dni == cliente.dni:
                print("El cliente ya está registrado")
                return

        nuevo_cliente = Cliente(dni, nombre, apellido, email, telefono) 
        cls.clientesGymLista.append(nuevo_cliente)
        print("Cliente agregado con éxito.")

    # Modificar clientes 
    @classmethod
    def modificar_cliente(cls, dni, new_nombre=None, new_apellido= None, new_email = None, new_telefono = None):
        
        for cliente in cls.clientesGymLista:

           if dni == cliente.dni:
               
               if new_nombre is not None:
                   cliente.nombre = new_nombre
                
               if new_apellido is not None:
                   cliente.apellido = new_apellido
                
               if new_email is not None:
                   cliente.email = new_email

               if new_telefono is not None:
                   cliente.telefono = new_telefono
                
               return
           
        print("No se encontró el Cliente")
            
    @classmethod
    def consultar_cliente(cls, dni):
        
        for cliente in cls.clientesGymLista:

            if dni == cliente.dni:
                print("DNI: " + str(cliente.dni) + ", Nombre:"  + cliente.nombre + 
                      ", Apellido: " + cliente.apellido + ", Email:" + cliente.email + 
                      ", Telefono: "+ str(cliente.telefono))
                return
        
        print("No se encontró el cliente")


    @classmethod
    def existe_el_cliente(cls, dni):
        for cliente in cls.clientesGymLista:

            if dni == cliente.dni:
                return True
        
        return False

    @classmethod
    def eliminar_cliente(cls, dni):

        for i, cliente in enumerate(cls.clientesGymLista):
         
            if dni == cliente.dni:
               cls.clientesGymLista.pop(i)
               print("Cliente eliminado.")
               return

        print("No se encontró al cliente")
