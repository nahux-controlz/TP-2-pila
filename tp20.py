class Robot:
    def __init__(self):
        self.pila_movimientos = []

    def registrar_movimiento(self, pasos, direccion):
        self.pila_movimientos.append((pasos, direccion))
        print("Movimiento:", pasos, "pasos al", direccion)

    def volver_inicio(self):
        opuestos = {
            'norte': 'sur',
            'sur': 'norte',
            'este': 'oeste',
            'oeste': 'este',
            'noreste': 'suroeste',
            'suroeste': 'noreste',
            'noroeste': 'sureste',
            'sureste': 'noroeste'
        }
        
        print("\nretornando...")
        
        while len(self.pila_movimientos) > 0:
            movimiento = self.pila_movimientos.pop()
            pasos = movimiento[0]
            dir_original = movimiento[1].lower()
            dir_regreso = opuestos[dir_original]
            
            print("retornando:", pasos, "pasos al", dir_regreso)

robot = Robot()

robot.registrar_movimiento(10, "Norte")
robot.registrar_movimiento(5, "Noreste")
robot.registrar_movimiento(3, "Este")
robot.registrar_movimiento(8, "Sur")

robot.volver_inicio()