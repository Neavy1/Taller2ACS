import threading
import time
import random
from concurrent.futures import ThreadPoolExecutor, as_completed

class CompetenciaHilos:
    def __init__(self, num_hilos=10, num_numeros=100, rango_min=1, rango_max=1000):
        self.num_hilos = num_hilos
        self.num_numeros = num_numeros
        self.rango_min = rango_min
        self.rango_max = rango_max
        
        # Diccionario para almacenar resultados de cada hilo
        self.resultados = {}
        self.lock_resultados = threading.Lock()
        self.lock_console = threading.Lock()
        
        # Para estadísticas
        self.tiempos_ejecucion = {}
    
    def log_seguro(self, mensaje):
        """Imprime mensajes de forma thread-safe"""
        with self.lock_console:
            print(mensaje)
    
    def hilo_sumador(self, id_hilo):
        """
        Cada hilo suma num_numeros números aleatorios
        """
        inicio = time.time()
        
        self.log_seguro(f"Hilo-{id_hilo} iniciado")
        
        suma_total = 0
        numeros_generados = []
        
        for i in range(self.num_numeros):
            numero = random.randint(self.rango_min, self.rango_max)
            suma_total += numero
            numeros_generados.append(numero)
            
            # Progreso cada 25 números
            if (i + 1) % 25 == 0:
                progreso = ((i + 1) / self.num_numeros) * 100
                self.log_seguro(f"   Hilo-{id_hilo}: {progreso:.0f}% - Suma parcial: {suma_total}")
        
        fin = time.time()
        tiempo_ejecucion = fin - inicio
        
        # Guardar resultados de forma thread-safe
        with self.lock_resultados:
            self.resultados[id_hilo] = {
                'suma': suma_total,
                'tiempo': tiempo_ejecucion,
                'numeros': numeros_generados,
                'promedio': suma_total / self.num_numeros,
                'maximo': max(numeros_generados),
                'minimo': min(numeros_generados)
            }
        
        self.log_seguro(f"Hilo-{id_hilo} terminado - Suma: {suma_total} - Tiempo: {tiempo_ejecucion:.3f}s")
        
        return suma_total
    
    def ejecutar_competencia_tradicional(self):
        """Ejecuta la competencia usando threading tradicional"""
        print("=== COMPETENCIA DE HILOS - MÉTODO TRADICIONAL ===\n")
        
        hilos = []
        inicio_total = time.time()
        
        # Crear e iniciar todos los hilos
        for i in range(1, self.num_hilos + 1):
            hilo = threading.Thread(
                target=self.hilo_sumador,
                args=(i,),
                name=f"Sumador-{i}"
            )
            hilos.append(hilo)
            hilo.start()
        
        # Esperar que terminen todos
        for hilo in hilos:
            hilo.join()
        
        fin_total = time.time()
        
        self.mostrar_resultados(fin_total - inicio_total)
    
    def ejecutar_competencia_pool(self):
        """Ejecuta la competencia usando ThreadPoolExecutor"""
        print("=== COMPETENCIA DE HILOS - MÉTODO POOL ===\n")
        
        inicio_total = time.time()
        
        with ThreadPoolExecutor(max_workers=self.num_hilos) as executor:
            # Enviar tareas al pool
            futures = {
                executor.submit(self.hilo_sumador, i): i 
                for i in range(1, self.num_hilos + 1)
            }
            
            # Procesar resultados conforme van completando
            for future in as_completed(futures):
                hilo_id = futures[future]
                try:
                    suma = future.result()
                    self.log_seguro(f"Hilo-{hilo_id} completado con suma: {suma}")
                except Exception as exc:
                    self.log_seguro(f"Hilo-{hilo_id} genero excepcion: {exc}")
        
        fin_total = time.time()
        
        self.mostrar_resultados(fin_total - inicio_total)
    
    def mostrar_resultados(self, tiempo_total):
        """Muestra los resultados finales y declara el ganador"""
        print(f"\n{'='*60}")
        print("RESULTADOS DE LA COMPETENCIA")
        print(f"{'='*60}")
        print(f"Tiempo total de competencia: {tiempo_total:.3f} segundos")
        print(f"Hilos participantes: {self.num_hilos}")
        print(f"Números por hilo: {self.num_numeros}")
        print(f"Rango de números: {self.rango_min} - {self.rango_max}")
        print()
        
        # Ordenar resultados por suma (descendente)
        resultados_ordenados = sorted(
            self.resultados.items(),
            key=lambda x: x[1]['suma'],
            reverse=True
        )
        
        print("CLASIFICACION FINAL:")
        print("-" * 60)
        
        for posicion, (hilo_id, datos) in enumerate(resultados_ordenados, 1):
            if posicion == 1:
                print(f"#{posicion} - Hilo-{hilo_id:2d}: {datos['suma']:6d} puntos - GANADOR!")
            elif posicion == 2:
                print(f"#{posicion} - Hilo-{hilo_id:2d}: {datos['suma']:6d} puntos")
            elif posicion == 3:
                print(f"#{posicion} - Hilo-{hilo_id:2d}: {datos['suma']:6d} puntos")
            else:
                print(f"   #{posicion} - Hilo-{hilo_id:2d}: {datos['suma']:6d} puntos")
        
        # Estadísticas detalladas del ganador
        ganador_id, ganador_datos = resultados_ordenados[0]
        print(f"\nESTADISTICAS DEL GANADOR (Hilo-{ganador_id}):")
        print(f"   Suma total: {ganador_datos['suma']:,}")
        print(f"   Promedio: {ganador_datos['promedio']:.2f}")
        print(f"   Número más alto: {ganador_datos['maximo']}")
        print(f"   Número más bajo: {ganador_datos['minimo']}")
        print(f"   Tiempo de ejecución: {ganador_datos['tiempo']:.3f}s")
        
        # Estadísticas generales
        sumas = [datos['suma'] for datos in self.resultados.values()]
        promedio_general = sum(sumas) / len(sumas)
        diferencia_ganador = max(sumas) - min(sumas)
        
        print(f"\nESTADISTICAS GENERALES:")
        print(f"   Suma promedio: {promedio_general:.0f}")
        print(f"   Suma máxima: {max(sumas):,}")
        print(f"   Suma mínima: {min(sumas):,}")
        print(f"   Diferencia ganador-último: {diferencia_ganador:,}")
        
        # Top 3 números más altos encontrados
        todos_numeros = []
        for datos in self.resultados.values():
            todos_numeros.extend(datos['numeros'])
        
        top_numeros = sorted(todos_numeros, reverse=True)[:5]
        print(f"   Top 5 números generados: {top_numeros}")

def demo_rapida():
    """Demo con parámetros reducidos para prueba rápida"""
    print("=== DEMO RÁPIDA (5 hilos, 20 números cada uno) ===\n")
    
    competencia = CompetenciaHilos(
        num_hilos=5,
        num_numeros=20,
        rango_min=1,
        rango_max=100
    )
    
    competencia.ejecutar_competencia_tradicional()

def main():
    print("COMPETENCIA DE HILOS SUMADORES")
    print("Que version quieres ejecutar?\n")
    print("1. Demo rápida (5 hilos, 20 números)")
    print("2. Competencia estándar (10 hilos, 100 números)")
    print("3. Competencia custom")
    print("4. Competencia usando ThreadPool")
    
    opcion = input("\nSelecciona opcion (1-4): ").strip()
    
    if opcion == "1":
        demo_rapida()
    
    elif opcion == "2":
        competencia = CompetenciaHilos()
        competencia.ejecutar_competencia_tradicional()
    
    elif opcion == "3":
        try:
            hilos = int(input("Número de hilos (default 10): ") or 10)
            numeros = int(input("Números por hilo (default 100): ") or 100)
            rango_max = int(input("Número máximo (default 1000): ") or 1000)
            
            competencia = CompetenciaHilos(hilos, numeros, 1, rango_max)
            competencia.ejecutar_competencia_tradicional()
            
        except ValueError:
            print("Valores invalidos, usando configuracion estandar")
            CompetenciaHilos().ejecutar_competencia_tradicional()
    
    elif opcion == "4":
        competencia = CompetenciaHilos()
        competencia.ejecutar_competencia_pool()
    
    else:
        print("Opcion invalida, ejecutando demo rapida")
        demo_rapida()

if __name__ == "__main__":
    main()
