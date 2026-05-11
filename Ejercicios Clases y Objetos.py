#!/usr/bin/env python
# coding: utf-8

# # Atención!
# - Si el código no se ha probado por parte del alumno se considera suspendido
# - Si al ejecutar la celda da error se considera el ejercicio suspendido
# - Si se toman decisiones que no tienen que ver con el ejercicio sin justificar se penalizará la nota del ejercicio
# - No comentar mínimamente el código puede suponer una reducción de la nota(No hay que comentar cada línea)

# ## 1) Crear una clase básica con atributos y métodos básicos
# Escribe un programa en Python para crear una clase Vehicle con atributos de instancia __max_speed__ , __mileage__ , __lights__ y __owner__. 
# 
# Y 4 métodos:
# <ul>
#     <li>get_max_speed() -> Tiene que devolver la velocidad máxima</li>
#     <li>set_lights_on() -> Tiene que modificar el atributo correspondiente para indicar que las luces estan encendidas</li>
#     <li>increase_mileage(ammount_to_increase) -> Incrementa el kilometraje</li>
#     <li>display_owner() -> Muestra por pantalla el propietario del vehículo</li>
# </ul>
# 
# Instancia al menos una vez el objeto, pon tu nombre y apellidos como propietario del vehículo y llama a cada uno de los métodos al menos una vez.

# In[1]:


class vehicle:
    def __init__(self, max_speed, mileage, owner):
        self.max_speed = max_speed
        self.mileage = mileage
        self.owner = owner
        self.lights = False # por defecto estan apagadas las luces

    def get_max_speed(self):
        """Devuelve las velocidad maxima del vehiculo"""
        return self.max_speed

    def set_lights_on(self):
        self.lights = True

    def increase_mileage(self, amount_to_increase):
        self.mileage += amount_to_increase

    def display_owner(self):
        print(f"propietario del vehiculo: {self.owner}")


#----Instancia del objeto ----
vehicle_1 = vehicle(max_speed = 180, mileage = 25000, owner = "DANTE")

#----Llamada a los metodos ----
print("velocidad maxima:", vehicle_1.get_max_speed())
vehicle_1.set_lights_on()
vehicle_1.increase_mileage(500)
vehicle_1.display_owner()

print("luces encendidas:", vehicle_1.lights)
print("kilometros actual:", vehicle_1.mileage)


# ## 2) Crear una clase con atributos y métodos
# Escribe una clase __Rectangle__ en lenguaje Python, que te permita construir un rectángulo con atributos de longitud y anchura.
# 
# Crea un método __perimeter()__ para calcular el perímetro del rectángulo y un método __area()__ para calcular el área del rectángulo.
# 
# Crear un método __display()__ que devuelva un string con: la longitud, la anchura, el perímetro y el área de un objeto creado mediante una instanciación de la clase rectángulo.
# 
# Sobrescribir el método \_\_str\()\_\_ para que la representación de la cadena por defecto de la clase sea la definida en display()
# 
# Instancia al menos una vez el objeto y llama a cada uno de los métodos al menos una vez.

# In[2]:


class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def perimeter(self):
        return 2* (self.length + self.width)
        
    def area(self):
        return self.length * self.width

    def display(self):
        return f"Length: {self.length}, Width: {self.width}, Perimeter: {self.perimeter()}, Area: {self.area()}"

    def __str__(self):
        return self.display()
r1 = Rectangle(20, 10)
print(r1)


# In[ ]:





# ## 3) Crear una clase más avanzada con atributos y métodos
# Crea una clase de Python llamada __BankAccount__ que represente una cuenta bancaria, teniendo como atributos 
# 
# <ul>
# <li> <b>account_number</b> (de tipo numérico), <b>name</b> (nombre del titular de la cuenta, string), <b>balance</b>.</li>
# </ul>
# 
# Y con los siguientes métodos:
# 
# <ul>
# <li>1. Crear un constructor con parámetros: <b>account_number</b>, <b>name</b>, <b>balance</b>.</li>
# 
# <li>2. Crear un método <b>deposit(ammount)</b> que gestione las acciones de depósito.</li>
# 
# <li>3. Crear un método <b>withdrawal(ammount)</b> que gestione las acciones de retirada.</li>
#     
# <li>4. Crear un método <b>transfer(acc_to_transfer_to_obj, ammount)</b> que transfiera dinero a otro objeto de cuenta bancaria que reciba como parámetro.</li>
# 
# <li>5. Crear un método <b>apply_bank_fees(percentage)</b> que aplique las comisiones bancarias con un porcentaje del saldo actual de la cuenta.</li>
#  
# <li>6. Crear un método <b>display()</b> para mostrar los detalles de la cuenta.</li>
# </ul>
# 
# 7. Implementar también los métodos necesarios para comparar diferentes cuentas bancarias por saldo utilizando los operadores > < >= <= y ==.
# 
# 8. Instancia al menos dos objetos y llama a cada uno de los métodos al menos una vez.
# 

# In[3]:


class BankAccount:

    def __init__(self, account_number, name, balance):
        self.account_number = account_number
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount

    def withdrawal(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount

    def transfer(self, to_obj, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            to_obj.balance += amount

    def apply_bank_fees(self, percentage):
        self.balance -= self.balance * (percentage / 100)

    def display(self):
        return f"Account: {self.account_number}, Name: {self.name}, Balance: {self.balance}"



    def __gt__(self, other):
        return self.balance > other.balance

    def __it__(self, other):
        return self.balance < other.balance

    def __eq__(self, other):
        return self.balance == other.balance

    

acc1 = BankAccount(1, "Mauro", 1000)
acc2 = BankAccount(2, "Juan", 500)

acc1.deposit(200)
acc1.withdrawal(100)
acc1.transfer(acc2, 300)
acc1.apply_bank_fees(10)
acc1 > acc2
acc1 == acc2


print(acc2.display())
print(acc1 > acc2)


# # 4) Herencia de clases
# 
# Crea una clase hija de Bus que herede de esta clase de Vehicle (diferente a la del primer ejercicio). La tarifa por defecto de cualquier vehículo es la capacidad de asientos * 100. Si el vehículo es una instancia de autobús, necesitamos añadir un 10% extra a la tarifa completa como cargo de mantenimiento. Así que la tarifa total para la instancia de autobús se convertirá en la cantidad final = tarifa total + 10% de la tarifa total.
# 
# Nota: La capacidad del autobús es de 50 asientos, por lo que el importe final de la tarifa debería ser de 6050. Necesita anular el método fare() de la clase Vehicle en la clase Bus.
# 
# Utiliza el siguiente código para su clase Vehicle padre.
# Puntuación: 20/100

# In[4]:


class Vehicle:
    def __init__(self, name, mileage, capacity):
        self.name = name
        self.mileage = mileage
        self.capacity = capacity

    def fare(self):
        return self.capacity * 100

class Bus(Vehicle):
    pass

School_bus = Bus("School Volvo", 12, 50)
print("Total Bus fare is:", School_bus.fare())


# In[5]:


class Vehicle:
    def __init__(self, name, mileage, capacity):
        self.name = name
        self.mileage = mileage
        self.capacity = capacity

    def fare(self):
        return self.capacity * 100

class Bus(Vehicle):

    def fare(self):
        base_fare = super().fare()
        total = base_fare + (base_fare * 0.10)
        return total

School_bus = Bus("School volvo", 12, 50)
print("Total Bus fare is:", School_bus.fare())


# In[6]:


class Vehicle:
    def __init__(self, name, mileage, capacity):
        self.name = name
        self.mileage = mileage
        self.capacity = capacity

    def fare(self):
        return self.capacity * 100

class Bus(Vehicle):

    def fare(self):
        base_fare = super().fare()
        maintenance = base_fare * 0.10
        total = base_fare + maintenance
        final_total = total + (total * 0.10)
        return final_total
        
School_bus = Bus("School volvo", 12, 50)
print("Total Bus fare is:", School_bus.fare())


# In[7]:


class Bus(Vehicle):

    def fare(self):
        base_fare = super().fare()
        total = base_fare + (base_fare * 0.10)
        return total


# ## 2ª Parte
# 1. Incluye en la clase Vehicle los métodos:
#     - anyadir_multa
#     - eliminar_multa
# 
#    Una multa esta compuesta fundamentalmente por dos datos: 
#     - fecha de la multa
#     - cuantia de la multa
#     
#    Incluye en la clase vehicle el/los atributos necesarios para poder implementar estos métodos.
# 
# 
# 2. Una vez programada la modificación de vehicle re-ejecuta la celda de tu implementación de Bus y prueba a instanciar un objeto de Bus y llamar a los métodos que has creado para vehicle.
# 
# - ¿Funciona?
# - ¿Tienes que modificar algo para que funcione?
# 
# Instancia al menos una vez el objeto y llama a cada uno de los métodos al menos una vez.
# 

# In[8]:


class Vehicle:
    def __init__(self, name, mileage, capacity):
        self.name = name
        self.mileage = mileage
        self.capacity = capacity
        self.fines = [] #lista vacia para multas

    def fare(self):
        return self.capacity * 100

    def anadir_multa(self, fecha, cantidad):
        multa = {"fecha": fecha, "cantidad": cantidad}
        self.fines.append(multa)

    def eliminar_multa(self, fecha):
        self.fines = [m for m in self.fines if m["fecha"] != fecha]

class Bus(Vehicle):

    def fare(self):
        base_fare = super().fare()
        total = base_fare + (base_fare * 0.10)
        return total

bus1 = Bus("School Volvo", 12, 50)


print(bus1.fare())

bus1.anadir_multa("2026-02-20", 200)
bus1.anadir_multa("2026-02-21", 100)

print(bus1.fines)

bus1.eliminar_multa("2026-02-20")

print(bus1.fines)


# ## 5) Ejercicio de excepciones
# 
# ¡Vas a escribir una calculadora interactiva! Se supone que la entrada del usuario es una fórmula que consiste en un número, un operador (al menos + y -), y otro número, separados por espacios en blanco (por ejemplo, 1 + 1). Divide la entrada del usuario utilizando str.split(), y comprueba si la lista resultante es válida:
# 
# <ul>
# <li>Si la entrada no consta de 3 elementos, lanza un FormulaError, que es una Excepción personalizada que tienes que crear y que sólo hereda de la clase de excepción base.</li>
# <li>Intenta convertir la primera y tercera entrada en un float (así: float_value = float(str_value)). Captura cualquier ValueError que se produzca, y si esto pasa lanza un FormulaError</li>
# <li>Si la segunda entrada no es '+' o '-', de nuevo lanza un FormulaError</li>
# </ul>
# 
# 
# Si la entrada es válida, realiza el cálculo e imprime el resultado. A continuación, se pide al usuario que proporcione una nueva entrada, y así sucesivamente, hasta que el usuario introduzca la salida.
# 
# 
# Una interacción podría ser así:
>>> 1 + 1
2.0
>>> 3.2 - 1.5
1.7000000000000002
>>> quit
# In[ ]:


class FormulaError(Exception):
    pass

while True:
    user_input = input(">>> ")

    if user_input.lower() == "quit":
        break

    try:
        parts = user_input.split()

        if len(parts) != 3:
            raise FormulaError("La formula de tener 3 elementos")

        num1, operator, num2 = parts

        try:
            num1 = float(num1)
            num2 = float (num2)
        except ValueError:
            raise FormulaError("los valores deben ser numeros")

        if operator not in ("+", "-"):
            raise FormulaError("Operador invalido. Solo + o -")

        if operator == "+":
            result = num1 + num2
        else:
            result = num1 - num2

        print(result) 
    except FormulaError as e:
        print("Error", e)


# ## 6) Manejo de excepciones
# Continúa con el ejercicio anterior y crea ahora tres clases hijas de FormulaError:
# 
# <ul>
# <li><b>FormulaErrorNumber</b>: La levantarás cuando el usuario introduzca un valor erróneo para los números</li>
# <li><b>FormulaErrorOp</b>: Se lanzará cuando el usuario introduzca un valor erróneo para el operador</li>
# <li><b>FormulaErrorArgs</b>: Se lanzará cuando el usuario introduzca un número incorrecto de argumentos a la calculadora</li>
# </ul>
# 
# Levántalos en los casos descritos y manéjalos con try, excepto para que puedas mostrar mensajes personalizados al usuario dependiendo de lo que esté mal en la entrada.
# 
# Puntos extra: Si también implementas la operación de división intenta manejar el caso ZeroDivisionError también
# 

# In[ ]:


class FormulaError(Exception):
    pass

class FormulaErrorNumber(FormulaError):
    pass

class FormulaErrorOp(FormulaError):
    pass

class FormulaErrorArgs(FormulaError):
    pass

while True:
    user_input = input(">>> ")

    if user_input.lower() == "quit":
        break

    try:
        parts = user_input.split()

        if len(parts) != 3:
            raise FormulaErrorArgs("Debe introducir exactmante tres elementos")

        num1, operator, num2 = parts

        try:
            num1 = float(num1)
            num2 = float(num2)
        except ValueError:
            
            raise FormulaErrorNumber("Error en los numeros introducidos")

        if operator not in ("+", "-", "*", "/"):
            raise FormulaErrorOp("Operador invalido")

        
        if operator == "+":
            result = num1 + num2
        elif operator == "-":
            result = num1 - num2
        elif operator == "*":
            
            result = num1 * num2
        elif operator == "/":
            try:
                result = num1 / num2
            except ZeroDivisionError:
                print("No se puede dividir por 0")
                continue

        print(result)

    except FormulaErrorArgs as e:
        print("Error de argumentos:", e)
    except FormulaErrorNumber as e:
        print("Error numerico:", e)
    except FormulaErrorOp as e:
        print("Error de operador:", e)


# ## 7) Problema final
# Imagina que formas parte de un equipo que se encarga de diseñar una pequeña aplicación de gestión de una tienda online. Esta tienda es muy polifacética así que vende __productos__ muy distintos. Los clientes pueden crear un __carrito__ de compra donde __agregan__ los productos que desean adquirir. Finalmente, el carrito se asocia a una __orden__ de compra. 
# Vamos modelar estas clases utilizando orientación a objetos, aplicando herencia, pero sobre todo usando el principio de <a href='https://es.wikipedia.org/wiki/Composici%C3%B3n_de_objetos'>composición</a>.
# 
# Tu responsable ya ha hecho un esbozo de cómo se debería de estructurar así que te toca a tí implementarlo:
# 1. Clase Producto.
#   - Representa un producto individual que la tienda vende.
#       - Atributos:
#         -  nombre (str)
#         -  precio (float)
#       - Métodos:
#         -  \_\_str\_\_(): Debe construir un string con la información del producto
# 2. Clase Carrito.
#   - Representa un *conjunto de productos* que el cliente ha ido añadiendo. Es decir, un carrito esta *compuesto* de productos.
#       - Atributos:
#          - productos (lista de productos)
#       - Métodos:
#          - agregar_producto  -> Agrega un producto a la lista de productos
#          - eliminar_producto -> Elimina un producto de la lista, si existe
#          - calcular_total    -> Devuelve la suma del precio de todos los productos en el carrito
#          - \_\_str\_\_()         -> Devuelve el string con el listado de productos y el total
# 3. Clase Orden:
#   - Representa una orden de compra que ha hecho el cliente. Una orden esta *compuesta* por un carrito y además los datos del cliente.
#       - Atributos:
#           - nombre_cliente (str) -> Nombre del cliente
#           - carrito (Carrito)    -> El carrito del cliente
#           - estado  (str)        -> Puede tener por ejemplo: 'En proceso', 'Pagada', 'Enviada'
#       - Métodos:
#           - procesar_pago        -> Cambia el estado del orden a "Pagada" si el importe es mayor de 0(para evitar tramitar carritos vacios)
#           - enviar pedido        -> Cambia el estado a Enviada solo si el estado estaba ya en Pagada
#           - \_\_str\_\_()            -> Muestra la información del cliente, el estado de la orden y el contenido del carrito incluyendo el total
# 
# - Puedes hacer variaciones de esta estructura o reinterpretar alguna parte siempre y cuando lo __justifiques__ o expliques de alguna manera.
# - Dado que no sabes como se va a integrar tu sistema de clases con la interacción con los usuarios haz un __control de errores__ mínimo.
# - Incluye una prueba de todos los métodos de los 3 objetos.
# 
# <br>
# __Extra__: Al procesar el pago tienes usar las cuentas bancarias. Para ello reutiliza la clase del ejercicio 3 considerando el pago como una transferencia de la cuenta del cliente a la cuenta de la empresa

# In[10]:


class Producto:

    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

    def __str__(self):
        return f"{self.nombre} - {self.precio:.2f}€"


class Carrito:

    def __init__(self):
        self.productos = []
        

    def agregar_producto(self, producto):
        if isinstance(producto, Producto):
            self.productos.append(producto)

    def eliminar_producto(self, productos):
        if producto in self.productos:
            self.productos.remove(producto)

    def calcular_total(self):
        return sum(p.precio for p in self.productos)

    def __str__(self):
        if not self.productos:
            return "Carrito vacio"

        detalle = "\n".join(str(p) for p in self.productos)
        total = self.calcular_total()
        return f"Productos en carritos:\n{detalle}\nTotal: {total:.2f}€"


class Orden:

    def __init__(self, nombre_cliente, carrito):
        self.nombre_cliente = nombre_cliente
        self.carrito = carrito
        self.estado ="En proceso"

    def procesar_pago(self):
        total = self.carrito.calcular_total()
        if total > 0:
            self.estado = "Pagada"
            return "Pago procesado correctamente"
        else:
            return "No se puede pagar un carrito vacio"

    def enviar_pedido(self):
        if self.estado == "Pagada":
            self.estado = "Enviado"
            return "Pedido enviado"
        else:
            return "El pedido debe estar pagado antes de enviarse"

    def __str__(self):
        return (f"Cliente: {self.nombre_cliente}\n"
                f"Estado: {self.estado}\n"
                f"{self.carrito}")

#Crear productos
p1 = Producto("Laptop", 1200)
p2 = Producto("Mouse", 25)
p3 = Producto("teclado", 60)

# Crear carrito
carrito = Carrito()
carrito.agregar_producto(p1)
carrito.agregar_producto(p2)
carrito.agregar_producto(p3)

print(carrito)

#Crear orden
orden = Orden("Mauro Pozzi", carrito)

print("\n--- ORDEN ---")
print(orden)

print("\nProcesando pago...")
print(orden.procesar_pago())

print("\nEnviado pedido...")
print(orden.enviar_pedido())


print("\n--- ESTADO FINAL ---")
print(orden)


# In[ ]:




