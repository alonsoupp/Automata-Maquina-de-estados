class MicroondasFSM:
    def __init__(self):
        self.estado = "IDLE"
        print(f"--- Microondas Iniciado ---")
        print(f"Estado actual: {self.estado}")

    def transicion(self, entrada):
        print(f"\n>> Entrada: {entrada}")

        if self.estado == "IDLE":
            if entrada == "presionar_inicio":
                self.estado = "HEATING"
                print("Cocinando... [BOTÓN INICIO]")
            elif entrada == "abrir_puerta":
                print("Puerta abierta, pero el horno está vacío y apagado.")
            else:
                print("Acción no válida en este estado.")

        elif self.estado == "HEATING":
            if entrada == "tiempo_terminado":
                self.estado = "IDLE"
                print("¡BEEP BEEP! Comida lista.")
            elif entrada == "abrir_puerta" or entrada == "presionar_stop":
                self.estado = "PAUSED"
                print("Proceso interrumpido. Horno en PAUSA.")
            else:
                print("El horno ya está funcionando.")

        elif self.estado == "PAUSED":
            if entrada == "presionar_inicio":
                self.estado = "HEATING"
                print("Reanudando cocción...")
            elif entrada == "presionar_stop":
                self.estado = "IDLE"
                print("Operación cancelada. Regresando a reposo.")
            else:
                print("Cierra la puerta o presiona inicio/stop.")

        print(f"Estado actual: {self.estado}")

mi_horno = MicroondasFSM()

mi_horno.transicion("presionar_inicio")

mi_horno.transicion("abrir_puerta")

mi_horno.transicion("presionar_inicio")

mi_horno.transicion("tiempo_terminado")