
from MembresiasRegistros import MembresiasRegistros
from clientesRegistros import clientesRegistros
import datetime


class Informe:
    
    #Mostrar clientes con membresía activa
    @classmethod
    def print_clientes_membresía_antiva(cls):
        
         for membresia in MembresiasRegistros.membresiasLista:

            if membresia.activa == True:
                
                for cliente in clientesRegistros.clientesGymLista:

                    if cliente.dni == membresia.dniCliente:
                         print("dni: " + str(cliente.dni) + "nombre:"  + str(cliente.nombre) + 
                          "apellido: " + str(cliente.apellido) + "email :" + str(cliente.email) + 
                          "telefono: "+ str(cliente.telefono))
                

     # clientes que ingresaron en un día
    @classmethod
    def informe_diario_ingresos_nuevas_membresias(cls):    
        
         for membresia in MembresiasRegistros.membresiasLista:
             
            if membresia.fechaInicio == datetime.date.today():
                for cliente in clientesRegistros.clientesGymLista:
                    if cliente.dni == membresia.dniCliente:
                        print("Nueva membresía para el cliente:")
                        print("  DNI: " + str(cliente.dni) + ", Nombre: " + str(cliente.nombre) + " " + str(cliente.apellido))
                        print("  ID Membresía: " + str(membresia.idMembresia) + ", Tipo: " + str(membresia._Membresia__tipo))
                        print("  Inicio: " + str(membresia.fechaInicio) + ", Fin: " + str(membresia.fechafin))
        
    
     # Membresías proximas a vencer
    
    @classmethod
    def membresias_proximas_a_vencer(cls):

        for membresia in MembresiasRegistros.membresiasLista:
             
              if  (membresia.fechafin - datetime.date.today()).days <= 5:
                  print("Está apunto de vencer la membresía del cliente con dni:" + str(membresia.dniCliente))
