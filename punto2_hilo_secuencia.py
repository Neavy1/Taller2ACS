import threading
import time

class HiloSecuencia(threading.Thread):
    def __init__(self, n1, n2, name=None):
        super().__init__(name=name)
        self.n1 = n1
        self.n2 = n2
        self.secuencia = []
        self.lock = threading.Lock()
    
    def run(self):
        """Genera la secuencia compartida entre n1 y n2 si n1 < n2"""
        print(f"\n{self.name} iniciado con n1={self.n1}, n2={self.n2}")
        
        if self.n1 < self.n2:
            print(f"{self.name}: Generando secuencia de {self.n1} a {self.n2}")
            
            # Generar secuencia de números entre n1 y n2
            for i in range(self.n1, self.n2 + 1):
                with self.lock:
                    self.secuencia.append(i)
                time.sleep(0.01)  # Simular procesamiento
                
            print(f"{self.name}: Secuencia generada: {self.secuencia}")
        else:
            print(f"{self.name}: No se puede generar secuencia porque n1 ({self.n1}) >= n2 ({self.n2})")
    
    def obtener_secuencia(self):
        """Retorna la secuencia generada"""
        with self.lock:
            return self.secuencia.copy()

def main():
    print("=== HILO PARA SECUENCIA ENTRE DOS NÚMEROS ===")
    
    # Solicitar números al usuario
    try:
        n1 = int(input("Ingrese el primer número (n1): "))
        n2 = int(input("Ingrese el segundo número (n2): "))
    except ValueError:
        print("Error: Debe ingresar números enteros válidos")
        return
    
    # Crear y ejecutar el hilo
    hilo_secuencia = HiloSecuencia(n1, n2, "HiloSecuencia")
    
    print(f"\nHilo principal: Iniciando hilo para procesar n1={n1}, n2={n2}")
    
    # Iniciar el hilo
    hilo_secuencia.start()
    
    # Calcular la resta en el hilo principal mientras el otro hilo trabaja
    resta = n2 - n1
    print(f"Hilo principal: Calculando resta {n2} - {n1} = {resta}")
    
    # Esperar que termine el hilo
    hilo_secuencia.join()
    
    # Obtener la secuencia generada
    secuencia = hilo_secuencia.obtener_secuencia()
    
    # Mostrar resultados finales desde el hilo principal
    print(f"\n=== RESULTADOS DESDE HILO PRINCIPAL ===")
    print(f"Resta: {n2} - {n1} = {resta}")
    
    if secuencia:
        print(f"Secuencia generada: {secuencia}")
        print(f"Total de números en secuencia: {len(secuencia)}")
    else:
        print("No se generó secuencia")
    
    print("Programa terminado desde hilo principal")

# Función alternativa con múltiples casos de prueba
def demo():
    print("=== DEMO CON MÚLTIPLES CASOS ===\n")
    
    casos = [
        (5, 10),
        (1, 5),
        (10, 5),  # Caso donde n1 >= n2
        (0, 3)
    ]
    
    for i, (n1, n2) in enumerate(casos, 1):
        print(f"--- Caso {i}: n1={n1}, n2={n2} ---")
        
        hilo = HiloSecuencia(n1, n2, f"Hilo-{i}")
        hilo.start()
        
        # Calcular resta en hilo principal
        resta = n2 - n1
        print(f"Hilo principal: Resta = {resta}")
        
        hilo.join()
        
        secuencia = hilo.obtener_secuencia()
        print(f"Resultado: Secuencia = {secuencia}")
        print()

if __name__ == "__main__":
    opcion = input("¿Ejecutar modo interactivo (i) o demo (d)? ").lower()
    if opcion == 'd':
        demo()
    else:
        main()
