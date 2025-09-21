import threading
import time
import logging
import random
import queue

"""
ANÁLISIS DE SINCRONISMO EN PRODUCTOR-CONSUMIDOR.PY

PROBLEMAS IDENTIFICADOS EN EL CÓDIGO ORIGINAL:
1. Race Condition: Verificar q.full()/q.empty() y luego hacer put()/get() no es atómico
2. Logs entremezclados: Los mensajes de logging pueden intercalarse
3. Falta manejo de excepciones para operaciones de cola

SOLUCIONES PROPUESTAS:
- Usar try-except para operaciones de cola bloqueantes
- Implementar Lock para logging thread-safe
- Usar timeout en operaciones de cola
"""

logging.basicConfig(level=logging.DEBUG,
                    format='(%(threadName)-12s) %(message)s')

# Configuración
BUF_SIZE = 5
q = queue.Queue(BUF_SIZE)

# Lock para sincronizar logging (REGIÓN CRÍTICA IDENTIFICADA)
log_lock = threading.Lock()

def log_thread_safe(message):
    """Función para logging thread-safe"""
    with log_lock:
        logging.debug(message)

class HiloProductorMejorado(threading.Thread):
    def __init__(self, name=None, items_to_produce=10):
        super().__init__(name=name)
        self.items_to_produce = items_to_produce
        self.items_produced = 0
    
    def run(self):
        log_thread_safe(f"Productor {self.name} iniciado")
        
        while self.items_produced < self.items_to_produce:
            item = random.randint(1, 100)
            
            try:
                # SOLUCIÓN: Usar put con timeout en lugar de verificar full()
                q.put(item, timeout=2.0)
                self.items_produced += 1
                
                # REGIÓN CRÍTICA PROTEGIDA: Logging thread-safe
                log_thread_safe(f'Producido "{item}" - Cola: {q.qsize()}/{BUF_SIZE} elementos')
                
            except queue.Full:
                log_thread_safe(f"Cola llena, {self.name} esperando...")
            
            time.sleep(random.uniform(0.1, 0.5))
        
        log_thread_safe(f"Productor {self.name} terminado - Items producidos: {self.items_produced}")

class HiloConsumidorMejorado(threading.Thread):
    def __init__(self, name=None, max_items=15):
        super().__init__(name=name)
        self.max_items = max_items
        self.items_consumed = 0
    
    def run(self):
        log_thread_safe(f"Consumidor {self.name} iniciado")
        
        while self.items_consumed < self.max_items:
            try:
                # SOLUCIÓN: Usar get con timeout en lugar de verificar empty()
                item = q.get(timeout=3.0)
                self.items_consumed += 1
                
                # REGIÓN CRÍTICA PROTEGIDA: Logging thread-safe
                log_thread_safe(f'Consumido "{item}" - Cola: {q.qsize()}/{BUF_SIZE} elementos')
                
                # Marcar tarea como completada
                q.task_done()
                
            except queue.Empty:
                log_thread_safe(f"Cola vacía, {self.name} esperando...")
            
            time.sleep(random.uniform(0.1, 0.8))
        
        log_thread_safe(f"Consumidor {self.name} terminado - Items consumidos: {self.items_consumed}")

# CÓDIGO ORIGINAL CON PROBLEMAS (para comparación)
class HiloProductorOriginal(threading.Thread):
    def __init__(self, name=None):
        super().__init__(name=name)
    
    def run(self):
        while True:
            # PROBLEMA: Race condition entre verificación y operación
            if not q.full():
                item = random.randint(1, 10)
                q.put(item)
                # PROBLEMA: Logging no thread-safe puede entremezclar mensajes
                logging.debug('Insertando "' + str(item) + 
                             '" : ' + str(q.qsize()) + ' elementos en la cola')
                time.sleep(random.random())

class HiloConsumidorOriginal(threading.Thread):
    def __init__(self, name=None):
        super().__init__(name=name)
    
    def run(self):
        while True:
            # PROBLEMA: Race condition entre verificación y operación
            if not q.empty():
                item = q.get()
                # PROBLEMA: Logging no thread-safe puede entremezclar mensajes
                logging.debug('Sacando "' + str(item) + 
                             '" : ' + str(q.qsize()) + ' elementos en la cola')
                time.sleep(random.random())

def demostrar_problemas_originales():
    """Demuestra los problemas del código original"""
    print("\n=== DEMOSTRANDO PROBLEMAS DEL CÓDIGO ORIGINAL ===")
    
    # Limpiar cola
    while not q.empty():
        try:
            q.get_nowait()
        except queue.Empty:
            break
    
    p1 = HiloProductorOriginal(name='prod-orig-1')
    p2 = HiloProductorOriginal(name='prod-orig-2')
    c1 = HiloConsumidorOriginal(name='cons-orig-1')
    
    p1.daemon = True
    p2.daemon = True
    c1.daemon = True
    
    p1.start()
    p2.start()
    c1.start()
    
    time.sleep(3)  # Dejar correr un momento para ver problemas
    print("Tiempo transcurrido - Los hilos continúan en bucle infinito...")

def solucion_mejorada():
    """Implementa la solución con sincronismo adecuado"""
    print("\n=== SOLUCIÓN MEJORADA CON SINCRONISMO ===")
    
    # Limpiar cola
    while not q.empty():
        try:
            q.get_nowait()
        except queue.Empty:
            break
    
    # Crear hilos mejorados
    productores = [
        HiloProductorMejorado(name='prod-1', items_to_produce=8),
        HiloProductorMejorado(name='prod-2', items_to_produce=8)
    ]
    
    consumidores = [
        HiloConsumidorMejorado(name='cons-1', max_items=10),
        HiloConsumidorMejorado(name='cons-2', max_items=6)
    ]
    
    # Iniciar todos los hilos
    todos_hilos = productores + consumidores
    
    for hilo in todos_hilos:
        hilo.start()
    
    # Esperar que terminen
    for hilo in todos_hilos:
        hilo.join()
    
    log_thread_safe("Todos los hilos han terminado exitosamente")

def main():
    print("=== ANÁLISIS DE SINCRONISMO EN PRODUCTOR-CONSUMIDOR ===")
    
    print("""
REGIONES CRÍTICAS IDENTIFICADAS:
1. Operaciones de cola (put/get) - Ya protegidas por Queue thread-safe
2. Logging concurrente - NECESITA PROTECCIÓN con Lock
3. Verificación + operación no atómica - NECESITA REFACTORING

DÓNDE AGREGAR SINCRONISMO:
- Lock para logging thread-safe
- Try-catch con timeout en lugar de verificaciones previas
- Condiciones de terminación claras para evitar bucles infinitos
    """)
    
    opcion = input("¿Ver problemas originales (o) o solución mejorada (m)? ").lower()
    
    if opcion == 'o':
        demostrar_problemas_originales()
    else:
        solucion_mejorada()

if __name__ == "__main__":
    main()
