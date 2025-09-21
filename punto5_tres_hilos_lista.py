import threading
import time
import random

class SistemaTripleHilo:
    def __init__(self):
        # Lista compartida entre hilos
        self.lista = []
        
        # Locks para sincronización
        self.lock_lista = threading.Lock()
        self.lock_console = threading.Lock()
        
        # Event para señalizar terminación
        self.terminar = threading.Event()
        
        # Contadores para estadísticas
        self.numeros_generados = 0
        self.ceros_sustituidos = 0
        self.suma_actual = 0
    
    def log_seguro(self, mensaje):
        """Imprime mensajes de forma thread-safe"""
        with self.lock_console:
            print(f"[{threading.current_thread().name}] {mensaje}")
    
    def calcular_suma(self):
        """Calcula la suma actual de la lista de forma thread-safe"""
        with self.lock_lista:
            return sum(x for x in self.lista if x != 0)
    
    def hilo_generador(self):
        """
        Hilo 1: Genera números aleatorios entre 1 y 100 e inserta en lista
        """
        self.log_seguro("Iniciando generador de números...")
        
        while not self.terminar.is_set():
            # Generar número aleatorio
            numero = random.randint(1, 100)
            
            # Ocasionalmente insertar un 0 para que el sustituto tenga trabajo
            if random.random() < 0.1:  # 10% de probabilidad
                numero = 0
            
            # Insertar en la lista de forma thread-safe
            with self.lock_lista:
                self.lista.append(numero)
                self.numeros_generados += 1
                self.suma_actual = sum(x for x in self.lista if x != 0)
            
            self.log_seguro(f"Generado: {numero} | Lista: {len(self.lista)} elementos | Suma: {self.suma_actual}")
            
            # Pausa para no saturar
            time.sleep(random.uniform(0.1, 0.3))
        
        self.log_seguro(f"Generador terminado. Números generados: {self.numeros_generados}")
    
    def hilo_sustituto(self):
        """
        Hilo 2: Recorre circularmente la lista y sustituye 0s por -1
        """
        self.log_seguro("Iniciando sustituto de ceros...")
        indice = 0
        
        while not self.terminar.is_set():
            with self.lock_lista:
                if self.lista:  # Si hay elementos en la lista
                    # Recorrido circular
                    if indice >= len(self.lista):
                        indice = 0
                    
                    # Verificar si el elemento actual es 0
                    if self.lista[indice] == 0:
                        self.lista[indice] = -1
                        self.ceros_sustituidos += 1
                        self.log_seguro(f"Sustituido 0 por -1 en posición {indice}")
                        
                        # Recalcular suma
                        self.suma_actual = sum(x for x in self.lista if x != 0)
                    
                    indice += 1
            
            # Pausa más corta para recorrido más frecuente
            time.sleep(0.05)
        
        self.log_seguro(f"Sustituto terminado. Ceros sustituidos: {self.ceros_sustituidos}")
    
    def hilo_controlador(self):
        """
        Hilo 3: Monitorea la suma y aborta los otros hilos cuando supera 20000
        """
        self.log_seguro("Iniciando controlador de suma...")
        
        while not self.terminar.is_set():
            suma = self.calcular_suma()
            
            if suma > 20000:
                self.log_seguro(f"SUMA SUPERO 20000! Suma actual: {suma}")
                self.log_seguro("Enviando señal de terminacion a todos los hilos...")
                self.terminar.set()
                break
            
            # Reporte periódico
            if suma > 0 and suma % 5000 == 0:  # Reportar cada 5000
                with self.lock_lista:
                    elementos = len(self.lista)
                self.log_seguro(f"Reporte: Suma={suma}, Elementos={elementos}")
            
            time.sleep(0.2)  # Verificar cada 200ms
        
        self.log_seguro(f"Controlador terminado. Suma final: {self.calcular_suma()}")
    
    def ejecutar_sistema(self):
        """Ejecuta el sistema de tres hilos"""
        print("=== SISTEMA DE TRES HILOS CON LISTA COMPARTIDA ===\n")
        
        # Crear hilos
        hilo1 = threading.Thread(target=self.hilo_generador, name="Generador")
        hilo2 = threading.Thread(target=self.hilo_sustituto, name="Sustituto")
        hilo3 = threading.Thread(target=self.hilo_controlador, name="Controlador")
        
        # Iniciar hilos
        inicio = time.time()
        
        hilo1.start()
        hilo2.start()
        hilo3.start()
        
        # Esperar que terminen todos
        hilo1.join()
        hilo2.join()
        hilo3.join()
        
        fin = time.time()
        
        # Estadísticas finales
        print(f"\n=== ESTADISTICAS FINALES ===")
        print(f"Tiempo total de ejecución: {fin - inicio:.2f} segundos")
        print(f"Números generados: {self.numeros_generados}")
        print(f"Ceros sustituidos: {self.ceros_sustituidos}")
        print(f"Elementos finales en lista: {len(self.lista)}")
        print(f"Suma final: {self.calcular_suma()}")
        
        # Mostrar muestra de la lista
        with self.lock_lista:
            if len(self.lista) <= 20:
                print(f"Lista completa: {self.lista}")
            else:
                print(f"Primeros 10 elementos: {self.lista[:10]}")
                print(f"Últimos 10 elementos: {self.lista[-10:]}")
                print(f"Cantidad de -1 en la lista: {self.lista.count(-1)}")

# Versión simplificada para demostración
def demo_rapida():
    """Versión con números más pequeños para demo rápida"""
    print("=== DEMO RÁPIDA (suma objetivo: 1000) ===\n")
    
    class SistemaDemo(SistemaTripleHilo):
        def hilo_generador(self):
            self.log_seguro("Demo - Generador iniciado")
            while not self.terminar.is_set():
                numero = random.randint(50, 200)  # Números más grandes
                if random.random() < 0.15:
                    numero = 0
                
                with self.lock_lista:
                    self.lista.append(numero)
                    self.numeros_generados += 1
                    self.suma_actual = sum(x for x in self.lista if x != 0)
                
                self.log_seguro(f"Gen: {numero} | Suma: {self.suma_actual}")
                time.sleep(0.1)
        
        def hilo_controlador(self):
            self.log_seguro("Demo - Controlador iniciado")
            while not self.terminar.is_set():
                suma = self.calcular_suma()
                if suma > 1000:  # Suma objetivo más baja
                    self.log_seguro(f"Demo - Suma superó 1000: {suma}")
                    self.terminar.set()
                    break
                time.sleep(0.1)
    
    sistema = SistemaDemo()
    sistema.ejecutar_sistema()

def main():
    opcion = input("¿Ejecutar demo rápida (d) o sistema completo (c)? ").lower()
    
    if opcion == 'd':
        demo_rapida()
    else:
        sistema = SistemaTripleHilo()
        sistema.ejecutar_sistema()

if __name__ == "__main__":
    main()
