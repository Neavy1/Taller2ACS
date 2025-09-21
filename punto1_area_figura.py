import threading
import time
import math

class CalculadoraAreaConcurrente:
    def __init__(self):
        self.areas = {}
        self.lock = threading.Lock()
        
    def calcular_rectangulo(self, nombre, base, altura):
        """Calcula área de un rectángulo en un hilo separado"""
        time.sleep(0.1)  # Simular procesamiento
        area = base * altura
        with self.lock:
            self.areas[nombre] = area
            print(f"Hilo {threading.current_thread().name}: Área {nombre} = {area} m²")
    
    def calcular_triangulo(self, nombre, base, altura):
        """Calcula área de un triángulo en un hilo separado"""
        time.sleep(0.1)  # Simular procesamiento
        area = (base * altura) / 2
        with self.lock:
            self.areas[nombre] = area
            print(f"Hilo {threading.current_thread().name}: Área {nombre} = {area} m²")
    
    def calcular_trapecio(self, nombre, base_mayor, base_menor, altura):
        """Calcula área de un trapecio en un hilo separado"""
        time.sleep(0.1)  # Simular procesamiento
        area = ((base_mayor + base_menor) * altura) / 2
        with self.lock:
            self.areas[nombre] = area
            print(f"Hilo {threading.current_thread().name}: Área {nombre} = {area} m²")

def main():
    print("=== CÁLCULO DE ÁREA DE FIGURA GEOMÉTRICA CON HILOS ===\n")
    
    calculadora = CalculadoraAreaConcurrente()
    hilos = []
    
    # Descomposición de la figura según las medidas de la imagen:
    # 1. Rectángulo principal (parte central): 18m x 12m
    # 2. Triángulo izquierdo: base ≈ 8m, altura = 12m  
    # 3. Rectángulo superior derecho: 8m x 6m
    # 4. Rectángulo pequeño derecho: 8m x 5m
    
    print("Descomponiendo la figura en formas básicas:")
    print("1. Rectángulo central: 18m x 12m")
    print("2. Triángulo izquierdo: base 8m, altura 12m") 
    print("3. Rectángulo superior: 8m x 6m")
    print("4. Rectángulo lateral: 8m x 5m\n")
    
    # Crear hilos para cada cálculo
    hilo1 = threading.Thread(
        target=calculadora.calcular_rectangulo,
        args=("Rectángulo_Central", 18, 12),
        name="Hilo-Rect-Central"
    )
    
    hilo2 = threading.Thread(
        target=calculadora.calcular_triangulo,
        args=("Triángulo_Izquierdo", 8, 12),
        name="Hilo-Triangulo"
    )
    
    hilo3 = threading.Thread(
        target=calculadora.calcular_rectangulo,
        args=("Rectángulo_Superior", 8, 6),
        name="Hilo-Rect-Superior"
    )
    
    hilo4 = threading.Thread(
        target=calculadora.calcular_rectangulo,
        args=("Rectángulo_Lateral", 8, 5),
        name="Hilo-Rect-Lateral"
    )
    
    hilos = [hilo1, hilo2, hilo3, hilo4]
    
    # Iniciar todos los hilos
    inicio = time.time()
    for hilo in hilos:
        hilo.start()
    
    # Esperar que terminen todos los hilos
    for hilo in hilos:
        hilo.join()
    
    fin = time.time()
    
    # Calcular área total
    area_total = sum(calculadora.areas.values())
    
    print(f"\n=== RESULTADOS ===")
    print(f"Tiempo de ejecución concurrente: {fin - inicio:.3f} segundos")
    print(f"\nDesglose de áreas:")
    for nombre, area in calculadora.areas.items():
        print(f"  {nombre}: {area} m²")
    
    print(f"\nÁREA TOTAL DE LA FIGURA: {area_total} m²")

if __name__ == "__main__":
    main()
