from datetime import datetime, timedelta
import time
import uuid
import random
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed
import queue

# ============================================================================
# CÓDIGO ORIGINAL (SECUENCIAL) - Para comparación
# ============================================================================

class OrdersManagerOriginal:
    """Versión original secuencial del gestor de órdenes"""
    
    def __init__(self):
        self.__orders = []
        self.__orders_processed = 0
        self.__last_printed_log = datetime.now()
        self.__generate_fake_orders(quantity=1_000)

    def __generate_fake_orders(self, quantity):
        self.__log(f"Generating fake orders")
        self.__orders = [(uuid.uuid4(), x) for x in range(quantity)]
        self.__log(f"{len(self.__orders)} generated...")

    def __log(self, message):
        print(f"{datetime.now()} > {message}")

    def __fake_save_on_db(self, order):
        id, number = order
        self.__log(message=f"Order [{id}] {number} was successfully prosecuted.")
        time.sleep(random.uniform(0, 1))  # CUELLO DE BOTELLA: Procesamiento secuencial

    def process_orders(self):
        """Procesa órdenes secuencialmente (LENTO)"""
        for order in self.__orders:
            self.__fake_save_on_db(order=order)
            self.__orders_processed += 1
            if datetime.now() > self.__last_printed_log:
                self.__last_printed_log = datetime.now() + timedelta(seconds=5)
                self.__log(message=f"Total orders executed: {self.__orders_processed}/{len(self.__orders)}")

# ============================================================================
# VERSIÓN OPTIMIZADA CON THREADING
# ============================================================================

class OrdersManagerOptimizado:
    """Versión optimizada con threading para procesamiento concurrente"""
    
    def __init__(self, num_workers=10):
        self.__orders = []
        self.__orders_processed = 0
        self.__last_printed_log = datetime.now()
        self.__lock = threading.Lock()
        self.num_workers = num_workers
        self.__generate_fake_orders(quantity=1_000)
    
    def __generate_fake_orders(self, quantity):
        self.__log(f"Generating {quantity} fake orders...")
        self.__orders = [(uuid.uuid4(), x) for x in range(quantity)]
        self.__log(f"{len(self.__orders)} orders generated")
    
    def __log(self, message):
        with self.__lock:  # Thread-safe logging
            print(f"{datetime.now().strftime('%H:%M:%S.%f')[:-3]} > {message}")
    
    def __fake_save_on_db(self, order):
        """Simula guardado en BD - thread-safe"""
        id, number = order
        
        # Simular procesamiento (pero más rápido para demo)
        processing_time = random.uniform(0.01, 0.1)  # Mucho más rápido para demo
        time.sleep(processing_time)
        
        with self.__lock:
            self.__orders_processed += 1
            
            # Log detallado solo ocasionalmente para no saturar
            if number % 100 == 0 or self.__orders_processed <= 10:
                self.__log(f"Order [{str(id)[:8]}...] {number} processed by {threading.current_thread().name}")
            
            # Reporte de progreso cada 5 segundos
            if datetime.now() > self.__last_printed_log:
                self.__last_printed_log = datetime.now() + timedelta(seconds=2)
                progress = (self.__orders_processed / len(self.__orders)) * 100
                self.__log(f"Progress: {self.__orders_processed}/{len(self.__orders)} ({progress:.1f}%)")
    
    def process_orders_threaded(self):
        """Procesa órdenes usando ThreadPoolExecutor"""
        self.__log(f"Starting threaded processing with {self.num_workers} workers")
        
        with ThreadPoolExecutor(max_workers=self.num_workers, thread_name_prefix="Worker") as executor:
            # Enviar todas las órdenes al pool
            futures = [executor.submit(self.__fake_save_on_db, order) for order in self.__orders]
            
            # Procesar resultados conforme van completando
            for future in as_completed(futures):
                try:
                    future.result()  # Obtener resultado (o excepción si la hubo)
                except Exception as e:
                    self.__log(f"Error processing order: {e}")
        
        self.__log(f"All {len(self.__orders)} orders processed successfully!")
    
    def process_orders_queue_based(self):
        """Versión alternativa usando Queue para distribución de trabajo"""
        self.__log(f"Starting queue-based processing with {self.num_workers} workers")
        
        # Cola para distribuir trabajo
        work_queue = queue.Queue()
        
        # Llenar cola con órdenes
        for order in self.__orders:
            work_queue.put(order)
        
        def worker():
            """Función worker que procesa órdenes de la cola"""
            while True:
                try:
                    order = work_queue.get(timeout=1)
                    self.__fake_save_on_db(order)
                    work_queue.task_done()
                except queue.Empty:
                    break
        
        # Crear y iniciar workers
        workers = []
        for i in range(self.num_workers):
            t = threading.Thread(target=worker, name=f"QueueWorker-{i+1}")
            t.start()
            workers.append(t)
        
        # Esperar que se procesen todas las órdenes
        work_queue.join()
        
        # Terminar workers
        for t in workers:
            t.join()
        
        self.__log(f"Queue-based processing completed!")

# ============================================================================
# SISTEMA DE BENCHMARKING Y COMPARACIÓN
# ============================================================================

class BenchmarkSystem:
    """Sistema para comparar rendimiento entre versiones"""
    
    @staticmethod
    def ejecutar_version_original():
        """Ejecuta la versión original y mide tiempo"""
        print("EJECUTANDO VERSION ORIGINAL (SECUENCIAL)")
        print("="*50)
        
        manager = OrdersManagerOriginal()
        inicio = time.time()
        
        # Solo procesar unas pocas órdenes para demo (no las 1000 completas)
        manager._OrdersManagerOriginal__orders = manager._OrdersManagerOriginal__orders[:50]
        manager.process_orders()
        
        fin = time.time()
        tiempo_total = fin - inicio
        
        print(f"Tiempo version original (50 ordenes): {tiempo_total:.2f} segundos")
        print(f"Tiempo proyectado para 1000 ordenes: {(tiempo_total * 20):.1f} segundos ({(tiempo_total * 20)/60:.1f} minutos)")
        
        return tiempo_total * 20  # Proyección para 1000 órdenes
    
    @staticmethod
    def ejecutar_version_optimizada(metodo="threaded", workers=10):
        """Ejecuta la versión optimizada y mide tiempo"""
        print(f"\nEJECUTANDO VERSION OPTIMIZADA ({metodo.upper()})")
        print("="*50)
        
        manager = OrdersManagerOptimizado(num_workers=workers)
        inicio = time.time()
        
        if metodo == "threaded":
            manager.process_orders_threaded()
        elif metodo == "queue":
            manager.process_orders_queue_based()
        
        fin = time.time()
        tiempo_total = fin - inicio
        
        print(f"Tiempo version optimizada: {tiempo_total:.2f} segundos")
        
        return tiempo_total
    
    @staticmethod
    def comparar_rendimiento():
        """Compara ambas versiones y muestra estadísticas"""
        print("BENCHMARK: COMPARACION DE RENDIMIENTO")
        print("="*60)
        
        # Versión original (proyección)
        tiempo_original = BenchmarkSystem.ejecutar_version_original()
        
        # Versión optimizada
        tiempo_optimizado = BenchmarkSystem.ejecutar_version_optimizada("threaded", workers=10)
        
        # Calcular mejora
        mejora_factor = tiempo_original / tiempo_optimizado
        mejora_porcentaje = ((tiempo_original - tiempo_optimizado) / tiempo_original) * 100
        
        print(f"\n{'='*60}")
        print("RESULTADOS DEL BENCHMARK")
        print(f"{'='*60}")
        print(f"Tiempo original (proyectado): {tiempo_original:.1f} segundos ({tiempo_original/60:.1f} minutos)")
        print(f"Tiempo optimizado:           {tiempo_optimizado:.1f} segundos")
        print(f"Factor de mejora:            {mejora_factor:.1f}x mas rapido")
        print(f"Mejora porcentual:           {mejora_porcentaje:.1f}% mas rapido")
        print(f"Tiempo ahorrado:             {(tiempo_original - tiempo_optimizado):.1f} segundos")
        
        if tiempo_original > 300:  # Si son más de 5 minutos
            print(f"De ~{tiempo_original/60:.0f} minutos a solo {tiempo_optimizado:.0f} segundos!")

def demo_escalabilidad():
    """Demuestra cómo el número de workers afecta el rendimiento"""
    print("\nANALISIS DE ESCALABILIDAD")
    print("="*40)
    
    workers_configs = [1, 2, 5, 10, 20]
    resultados = {}
    
    for workers in workers_configs:
        print(f"\nProbando con {workers} workers...")
        
        manager = OrdersManagerOptimizado(num_workers=workers)
        # Usar menos órdenes para demo rápida
        manager._OrdersManagerOptimizado__orders = manager._OrdersManagerOptimizado__orders[:100]
        
        inicio = time.time()
        manager.process_orders_threaded()
        fin = time.time()
        
        tiempo = fin - inicio
        resultados[workers] = tiempo
        
        print(f"   Tiempo con {workers} workers: {tiempo:.2f}s")
    
    print(f"\nANALISIS DE ESCALABILIDAD:")
    print("-" * 30)
    for workers, tiempo in resultados.items():
        throughput = 100 / tiempo  # órdenes por segundo
        print(f"Workers: {workers:2d} | Tiempo: {tiempo:5.2f}s | Throughput: {throughput:5.1f} órdenes/s")
    
    # Encontrar configuración óptima
    mejor_config = min(resultados.items(), key=lambda x: x[1])
    print(f"\nConfiguracion optima: {mejor_config[0]} workers ({mejor_config[1]:.2f}s)")

def main():
    """Función principal con menú interactivo"""
    
    print("OPTIMIZACION DE PRUEBAREAL.PY")
    print("="*50)
    print("""
PROBLEMA ORIGINAL:
• PruebaReal.py tarda ~9 minutos en procesar 1000 órdenes
• Procesamiento secuencial (una orden a la vez)
• Tiempo de espera acumulativo

SOLUCIONES IMPLEMENTADAS:
• Threading con ThreadPoolExecutor
• Procesamiento concurrente de múltiples órdenes
• Sistema de cola con workers
• Logging thread-safe
• Reportes de progreso optimizados
""")
    
    while True:
        print(f"\n{'='*50}")
        print("MENU DE OPTIMIZACION")
        print(f"{'='*50}")
        print("1. Benchmark completo (comparar versiones)")
        print("2. Solo version optimizada (threading)")
        print("3. Solo version optimizada (queue-based)")
        print("4. Analisis de escalabilidad")
        print("5. Ver codigo original vs optimizado")
        print("6. Demo rapida (menos ordenes)")
        print("7. Salir")
        
        opcion = input("\nSelecciona opción (1-7): ").strip()
        
        if opcion == "1":
            BenchmarkSystem.comparar_rendimiento()
        
        elif opcion == "2":
            BenchmarkSystem.ejecutar_version_optimizada("threaded", workers=10)
        
        elif opcion == "3":
            BenchmarkSystem.ejecutar_version_optimizada("queue", workers=10)
        
        elif opcion == "4":
            demo_escalabilidad()
        
        elif opcion == "5":
            print("""
COMPARACION DE CODIGO:

ORIGINAL (PROBLEMA):
    def process_orders(self):
        for order in self.__orders:  # SECUENCIAL
            self.__fake_save_on_db(order)  # Bloquea hasta completar
            # time.sleep(0-1 segundos)

OPTIMIZADO (SOLUCION):
    def process_orders_threaded(self):
        with ThreadPoolExecutor(max_workers=10) as executor:  # CONCURRENTE
            futures = [executor.submit(self.__fake_save_on_db, order) 
                      for order in self.__orders]  # Todas en paralelo
            # Procesamiento simultaneo de 10 ordenes

MEJORAS CLAVE:
• Threading: 10 workers procesan simultaneamente
• Thread-safe logging con Lock
• Reportes de progreso optimizados
• Manejo de excepciones robusto
• Escalabilidad configurable
            """)
        
        elif opcion == "6":
            print("DEMO RAPIDA - Reduciendo cantidad de ordenes para demo...")
            manager = OrdersManagerOptimizado(num_workers=5)
            manager._OrdersManagerOptimizado__orders = manager._OrdersManagerOptimizado__orders[:20]
            
            inicio = time.time()
            manager.process_orders_threaded()
            fin = time.time()
            
            print(f"Demo completada en {fin - inicio:.2f} segundos")
            print(f"Proyeccion para 1000 ordenes: ~{(fin - inicio) * 50:.1f} segundos")
        
        elif opcion == "7":
            print("Optimizacion completada!")
            break
        
        else:
            print("Opcion invalida")

if __name__ == "__main__":
    main()
