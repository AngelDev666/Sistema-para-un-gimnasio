
import datetime

class Membresia:
    def __init__(self, tipo, dniCliente):
       
        if tipo != "anual" and tipo != "mensual":
            raise TypeError("tipo debe ser o 'mensual' o 'anual' ")

        
        self.idMembresia = id(self) # Unique ID for each instance
        self.__tipo = tipo
        self.dniCliente= dniCliente
        self.fechaInicio= datetime.date.today()
        self.activa= True
        
        if tipo == "mensual":
            self.fechafin = self.fechaInicio + datetime.timedelta(days=30)
        elif tipo == "anual":
            self.fechafin = self.fechaInicio + datetime.timedelta(days=365)
        else:
            self.fechafin = self.fechaInicio 

    def verificar(self):
        """Revisa si la membresía del cliente no se ha vencido."""
        if datetime.date.today() > self.fechafin and self.activa:
            self.activa = False
        return self.activa

    def renovar(self, tipo_renovacion):
        """Renueva la membresía, extendiendo la fecha de fin."""
        self.__tipo = tipo_renovacion
        if self.activa and datetime.date.today() > self.fechafin:
            # Si está inactiva por vencimiento, la renovación empieza hoy
            self.fechaInicio = datetime.date.today()
        else:
            # Si está activa o se renueva antes de vencer, se extiende desde el último día
            self.fechaInicio = self.fechafin

        if tipo_renovacion == "mensual":
            self.fechafin = self.fechaInicio + datetime.timedelta(days=30)
        elif tipo_renovacion == "anual":
            self.fechafin = self.fechaInicio + datetime.timedelta(days=365)
        
        self.activa = True
        print(f"Membresía {self.idMembresia} renovada hasta {self.fechafin}.")
