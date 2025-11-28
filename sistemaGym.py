from clientesRegistros import clientesRegistros
from cliente import Cliente
from PagosRegistros import PagosRegistros
from Pago import Pago 
from MembresiasRegistros import MembresiasRegistros
from Membresia import Membresia 
from Informe import Informe

class ejecutar:

    def __init__(self):
        pass

    def ejecutar(self):

        clientesRegistros.agregar_cliente("123", "Angelica", "jfjf", "jejeej", 1234)
        PagosRegistros.registra_pago("123", "anual")

        MembresiasRegistros.crear_o_renovar_membresia("anual", "123")


        print("ingrese (1) si quiere crear un nuevo cliente")
        print("ingrese (2) si quiere renovar una membresía")
        print("ingrese (3) si quiere generar informes")

        opcion= input()

 #crear un cliente y almacenarlo en 'clientesRegistros----------------------
        if opcion == "1": #Si elige opción 1, creamos un nuevo usuaro si es opción 1     
            print("Asigne un dni_cliente para el cliente")  

            dni_cliente = input()

            print("Asigne un nombre para el cliente")  
            nombre = input()

            print("Asigne un apellido para el cliente")  
            apellido = input()

            print("Asigne un email para el cliente")  
            email = input()

            print("Asigne un telefono para el cliente")  
            telefono = input()

        
            clientesRegistros.agregar_cliente(dni_cliente, nombre, apellido, email, telefono)

            # crear pago apartir del cliente que acabamos de guardar ---------------------------------
            dni_cliente = dni_cliente
        
            print("ingrese el tipo de pago 'mensual o anual'" )
            tipo = input()

            if tipo != "mensual" and tipo != "anual":
                
                while tipo != "mensual" and tipo != "anual":
                    print("Por favor ingrese un tipo válido 'anual o mensual'")
                    tipo = input()

            PagosRegistros.registra_pago(dni_cliente, tipo)
# creamos o renovamos la membresía para este cliente---------------------------------------------------------------------------
            MembresiasRegistros.crear_o_renovar_membresia(tipo, dni_cliente)


        elif opcion == "2" : #Si elige opcion 2, Le renovamos la membresía a un usuario ya existente

            print("ingrese el tipo de pago 'mensual o anual'" )
            tipo2 = input()
            
            print("Ingrese el DNI del usuario al cual le quiere renovar la membresía")
            user_dni= input()

            if tipo2 != "mensual" and tipo2 != "anual":
                
                while tipo2 != "mensual" and tipo2 != "anual":
                    print("Por favor ingrese un tipo válido 'anual o mensual'")
                    tipo2 = input()

            

            if clientesRegistros.existe_el_cliente(user_dni) == True: #Si el cliente ya esta registrado hacemos lo siguiente
                PagosRegistros.registra_pago(user_dni, tipo2) #Le creamos un pago
                MembresiasRegistros.crear_o_renovar_membresia(tipo2, user_dni) #Le renovamos la membresía


            else:#si no está registrado
                print("No tenemos un cliente registrado con este DNI")

        
        elif opcion == "3": #En caso de que el usuario elija la opción 3, se generarán informes
             Informe.informe_diario_ingresos_nuevas_membresias()
             Informe.membresias_proximas_a_vencer()
             Informe.print_clientes_membresía_antiva()

        else : #Si la opción que el usuario seleccionó no fué válida, se tira error
           print("La opción que seleccionó no es una opción válida")
        

#llamamos al informe----------------------------------------------------------

        




class probar:

    ejecutar = ejecutar()
    ejecutar.ejecutar()
    
    
    seleccion = "1"
    
    while seleccion == "1": 
        print("Si quieres volver a ejecutar presiona (1), si quieres salir presiona (2)")
        seleccion= input()

        if seleccion == "1":
            
            ejecutar.ejecutar()

        else:
           break
    
    
    


        
