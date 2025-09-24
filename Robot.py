# Robot.py

class Bateria:
    def __init__(self, capacidad=100):
        self.capacidad = capacidad
        self.nivel_actual = capacidad
    
    def controlar_descarga(self, consumo):
        if self.nivel_actual - consumo >= 0:
            self.nivel_actual -= consumo
        else:
            self.nivel_actual = 0
    
    def consultar_estado(self):
        return f"Batería al {self.nivel_actual}%"


class Sensor:
    def __init__(self, proximidad=False, temporizador=0):
        self.proximidad = proximidad
        self.temporizador = temporizador
    
    def calibrar(self):
        print("Sensor calibrado.")
    
    def consultar_estado(self):
        return f"Proximidad: {self.proximidad}, Temporizador: {self.temporizador}"


class RobotLimpieza:
    def __init__(self):
        self.temporizador = 0
    
    def autodiagnostico(self):
        print("Robot de limpieza funcionando correctamente.")
    
    def seleccionar_modo(self, modo):
        print(f"Modo seleccionado: {modo}")
    
    def modo_limpieza(self):
        print("Iniciando limpieza...")


class Pilas:
    def __init__(self, tipo="AAA", desechable=True):
        self.tipo = tipo
        self.desechable = desechable


class ControlRemoto:
    def __init__(self, controlador="Genérico", pilas=None):
        self.controlador = controlador
        self.pilas = pilas or Pilas()
    
    def conectar_robot(self, robot):
        print(f"Control remoto conectado al robot {robot.nombre}")


class Robot:
    def __init__(self, nombre="KevinBot"):
        self.nombre = nombre
        self.bateria = Bateria()
        self.sensor = Sensor()
        self.modulo_limpieza = RobotLimpieza()
    
    def encender(self):
        print(f"{self.nombre} encendido.")
    
    def apagar(self):
        print(f"{self.nombre} apagado.")
    
    def iniciar_limpieza(self):
        print("Iniciando limpieza...")
        self.bateria.controlar_descarga(10)
    
    def detener_limpieza(self):
        print("Limpieza detenida.")
    
    def consultar_estado(self):
        print(self.bateria.consultar_estado())
        print(self.sensor.consultar_estado())
    
    def calcular_ruta_limpieza(self):
        print("Ruta de limpieza calculada.")
    
    def procesar_datos_sensor(self):
        print("Procesando datos de sensor...")
    
    def gestionar_bateria(self):
        print(self.bateria.consultar_estado())



# Menú interactivo
if __name__ == "__main__":
    robot = Robot("KevinBot")

    while True:
        print("\n--- MENÚ DEL ROBOT ---")
        print("1. Encender")
        print("2. Apagar")
        print("3. Iniciar limpieza")
        print("4. Detener limpieza")
        print("5. Consultar estado")
        print("6. Calcular ruta de limpieza")
        print("7. Procesar datos del sensor")
        print("8. Salir")
        
        opcion = input("Elige una opción: ")

        if opcion == "1":
            robot.encender()
        elif opcion == "2":
            robot.apagar()
        elif opcion == "3":
            robot.iniciar_limpieza()
        elif opcion == "4":
            robot.detener_limpieza()
        elif opcion == "5":
            robot.consultar_estado()
        elif opcion == "6":
            robot.calcular_ruta_limpieza()
        elif opcion == "7":
            robot.procesar_datos_sensor()
        elif opcion == "8":
            print("Saliendo del programa...")
            break
        else:
            print("Opción inválida, intenta de nuevo.")
