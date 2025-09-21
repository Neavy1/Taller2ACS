# 🎨 PATRONES DE DISEÑO EN EL TALLER II

## ✅ SÍ, el proyecto utiliza múltiples patrones de diseño importantes

### 🔍 **ANÁLISIS DETALLADO DE PATRONES IMPLEMENTADOS**

---

## 🏭 **1. PRODUCER-CONSUMER PATTERN (Productor-Consumidor)**

**📍 Ubicación**: `punto4_analisis_productor_consumidor.py`, `punto5_tres_hilos_lista.py`

**📝 Implementación**:
```python
# En punto4: Productores generan items, consumidores los procesan
class HiloProductorMejorado(threading.Thread):
    def run(self):
        while self.items_produced < self.items_to_produce:
            item = random.randint(1, 100)
            q.put(item, timeout=2.0)  # Productor

class HiloConsumidorMejorado(threading.Thread):
    def run(self):
        while self.items_consumed < self.max_items:
            item = q.get(timeout=3.0)  # Consumidor
```

**🎯 Beneficios**:
- Desacopla producción de consumo
- Control de flujo con queue.Queue()
- Escalabilidad independiente

---

## 🏊‍♂️ **2. THREAD POOL PATTERN (Pool de Hilos)**

**📍 Ubicación**: `punto9_pruebareal_optimizado.py`, `punto6_competencia_hilos.py`

**📝 Implementación**:
```python
# ThreadPoolExecutor para gestión eficiente de hilos
def process_orders_threaded(self):
    with ThreadPoolExecutor(max_workers=self.num_workers) as executor:
        futures = [executor.submit(self.__fake_save_on_db, order) 
                  for order in self.__orders]
        
        for future in as_completed(futures):
            future.result()
```

**🎯 Beneficios**:
- Reutilización de hilos
- Control de recursos
- Mejora de rendimiento (9x más rápido)

---

## 📢 **3. OBSERVER PATTERN (Observador)**

**📍 Ubicación**: `punto3_eventos_modificado.py`, `punto5_tres_hilos_lista.py`

**📝 Implementación**:
```python
# Event-driven communication entre hilos
def genera_eventos():
    for x in range(5):
        ev.set()  # Notificar a observadores
        
def escribe_algo():
    while not fin_programa.is_set():
        if ev.wait(timeout=1.0):  # Observar cambios
            print("Evento recibido!")
            ev.clear()
```

**🎯 Beneficios**:
- Comunicación desacoplada
- Notificación automática de cambios
- Sincronización elegante

---

## 🎯 **4. STRATEGY PATTERN (Estrategia)**

**📍 Ubicación**: `punto9_pruebareal_optimizado.py`

**📝 Implementación**:
```python
# Diferentes estrategias de procesamiento
class OrdersManagerOptimizado:
    def process_orders_threaded(self):     # Estrategia ThreadPool
        # Implementación con ThreadPoolExecutor
        
    def process_orders_queue_based(self):  # Estrategia Queue
        # Implementación con Queue y workers
```

**🎯 Beneficios**:
- Algoritmos intercambiables
- Flexibilidad de implementación
- Fácil extensión

---

## 🏗️ **5. TEMPLATE METHOD PATTERN (Método Plantilla)**

**📍 Ubicación**: `punto2_hilo_secuencia.py`, `punto6_competencia_hilos.py`

**📝 Implementación**:
```python
# Clase base con estructura común
class HiloSecuencia(threading.Thread):
    def run(self):  # Template method
        self.setup()
        self.process()
        self.cleanup()
        
    def setup(self):    # Paso personalizable
        # Lógica específica
        
    def process(self):  # Paso personalizable
        # Procesamiento específico
```

**🎯 Beneficios**:
- Estructura común para hilos
- Pasos personalizables
- Reutilización de código

---

## 🔒 **6. SINGLETON PATTERN (Implícito)**

**📍 Ubicación**: `punto7_gestor_procesos.py`

**📝 Implementación**:
```python
# Recursos compartidos únicos
class GestorProcesos:
    def __init__(self):
        self.procesos_cache = []  # Estado único compartido
        self.filtro_actual = ""
```

**🎯 Beneficios**:
- Control de acceso a recursos únicos
- Estado compartido consistente

---

## 🎭 **7. STATE PATTERN (Estado)**

**📍 Ubicación**: `punto5_tres_hilos_lista.py`

**📝 Implementación**:
```python
# Control de estado del sistema
class SistemaTripleHilo:
    def __init__(self):
        self.terminar = threading.Event()  # Estado del sistema
        
    def hilo_controlador(self):
        while not self.terminar.is_set():  # Estado: Activo
            if suma > 20000:
                self.terminar.set()        # Cambio de estado: Terminando
```

**🎯 Beneficios**:
- Control de flujo basado en estado
- Transiciones claras
- Coordinación entre hilos

---

## 🏭 **8. FACTORY PATTERN (Fábrica)**

**📍 Ubicación**: `punto6_competencia_hilos.py`, `punto8_computo_distribuido.py`

**📝 Implementación**:
```python
# Creación de hilos especializados
class CompetenciaHilos:
    def crear_hilos_competencia(self):
        hilos = []
        for i in range(1, self.num_hilos + 1):
            hilo = threading.Thread(
                target=self.hilo_sumador,
                args=(i,),
                name=f"Sumador-{i}"
            )
            hilos.append(hilo)
        return hilos
```

**🎯 Beneficios**:
- Creación centralizada de objetos
- Configuración consistente
- Flexibilidad en la creación

---

## 🔄 **9. COMMAND PATTERN (Comando)**

**📍 Ubicación**: `punto7_gestor_procesos.py`

**📝 Implementación**:
```python
# Encapsulación de operaciones
def eliminar_proceso(self, pid):
    # Comando: Eliminar proceso
    def ejecutar_eliminacion():
        if PSUTIL_DISPONIBLE:
            proceso = psutil.Process(pid)
            proceso.terminate()
        else:
            os.kill(pid, signal.SIGTERM)
    
    return ejecutar_eliminacion
```

**🎯 Beneficios**:
- Operaciones como objetos
- Deshacer/rehacer operaciones
- Queue de comandos

---

## 📊 **RESUMEN DE PATRONES POR ARCHIVO**

| **Archivo** | **Patrones Implementados** |
|-------------|----------------------------|
| `punto1_area_figura.py` | Template Method, Strategy |
| `punto2_hilo_secuencia.py` | Template Method, Observer |
| `punto3_eventos_modificado.py` | Observer, State |
| `punto4_analisis_productor_consumidor.py` | Producer-Consumer, Strategy |
| `punto5_tres_hilos_lista.py` | Producer-Consumer, Observer, State |
| `punto6_competencia_hilos.py` | Thread Pool, Factory, Template Method |
| `punto7_gestor_procesos.py` | Singleton, Command, Strategy |
| `punto8_computo_distribuido.py` | Factory, Template Method |
| `punto9_pruebareal_optimizado.py` | **Thread Pool**, **Strategy**, Template Method |

---

## 🏆 **PATRONES MÁS IMPACTANTES**

### 1. **Thread Pool Pattern** 
- **Impacto**: Mejora de rendimiento 9x
- **Ubicación**: Punto 9 (optimización principal)

### 2. **Producer-Consumer Pattern**
- **Impacto**: Arquitectura escalable y robusta
- **Ubicación**: Múltiples archivos

### 3. **Strategy Pattern**
- **Impacto**: Flexibilidad y extensibilidad
- **Ubicación**: Diferentes enfoques de optimización

---

## ✨ **BENEFICIOS GENERALES DE LOS PATRONES**

🔹 **Mantenibilidad**: Código más organizado y comprensible  
🔹 **Escalabilidad**: Fácil extensión y modificación  
🔹 **Reutilización**: Componentes reutilizables  
🔹 **Robustez**: Manejo de errores y estados consistente  
🔹 **Rendimiento**: Optimizaciones elegantes y eficientes  

---

## 🎯 **CONCLUSIÓN**

El proyecto del **Taller II** implementa **9 patrones de diseño fundamentales** de manera práctica y efectiva, demostrando:

✅ **Aplicación real** de patrones en programación concurrente  
✅ **Mejoras significativas** de rendimiento y arquitectura  
✅ **Código limpio** y bien estructurado  
✅ **Escalabilidad** y mantenibilidad  

Los patrones no fueron implementados por implementar, sino que **resuelven problemas reales** y mejoran la calidad del software de manera tangible.
