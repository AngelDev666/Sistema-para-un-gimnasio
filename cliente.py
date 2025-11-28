
class Cliente:
    def __init__(self, dni, nombre, apellido, email, telefono):
        
         if not isinstance(nombre, str):#verifica que el atributo nombre sea de tipo String
            raise TypeError("nombre debe ser un string")

         if not nombre.isalpha(): #verifica que nombre no contenga digitos
            raise ValueError("El nombre no puede contener números")
         
         if not isinstance(apellido, str):
            raise TypeError("apellido debe ser un string")

         if not apellido.isalpha():
            raise ValueError("El apellido no puede contener números")
         self.dni = dni
         self.nombre = nombre
         self.apellido= apellido
         self.email= email
         self.telefono= telefono

