"""
===============================================================================
                        TALLER II - ARQUITECTURA DE COMPUTADORES Y SISTEMAS
                              PROGRAMACIÓN CONCURRENTE Y PARALELA
===============================================================================

AUTOR: Solucionario completo del Taller II
FECHA: Septiembre 2025
TEMA: Threading, Sincronización, Optimización de Rendimiento

RESUMEN EJECUTIVO:
Este taller aborda conceptos fundamentales de programación concurrente aplicados
a problemas reales, desde cálculo de áreas geométricas hasta optimización de
sistemas de procesamiento masivo de datos.

===============================================================================
                                PUNTO 1
===============================================================================
PROBLEMA: Calcular área de figura geométrica usando hilos para optimización

ARCHIVO: punto1_area_figura.py

SOLUCION:
• Descomposición de figura compleja en formas básicas (rectángulos, triángulos)
• Hilo separado para cada cálculo geométrico
• Sincronización con Lock para acceso thread-safe a resultados
• Medición de tiempo para demostrar beneficio de paralelización

TECNICAS USADAS:
- threading.Thread para paralelización
- threading.Lock para sincronización
- Descomposición de problemas complejos
- Medición de rendimiento

RESULTADO: Cálculo concurrente de área total con desglose por componentes

===============================================================================
                                PUNTO 2
===============================================================================
PROBLEMA: Hilo que genere secuencia entre dos números con resta en hilo principal

ARCHIVO: punto2_hilo_secuencia.py

SOLUCION:
• Clase HiloSecuencia que hereda de threading.Thread
• Generación de secuencia si n1 < n2 en hilo secundario
• Cálculo de resta en hilo principal mientras el otro trabaja
• Sincronización con Lock para acceso thread-safe a secuencia

TECNICAS USADAS:
- Herencia de threading.Thread
- Coordinación entre hilo principal y secundario
- Validación de condiciones (n1 < n2)
- Manejo de datos compartidos thread-safe

RESULTADO: Procesamiento paralelo con comunicación entre hilos

===============================================================================
                                PUNTO 3  
===============================================================================
PROBLEMA: Modificar Eventos.py para terminación genérica usando Event

ARCHIVO: punto3_eventos_modificado.py

SOLUCION:
• Event adicional (fin_programa) para señalizar terminación
• Modificación de escribe_algo() para usar wait() con timeout
• Terminación graceful cuando genera_eventos() completa todas iteraciones
• Versión avanzada con confirmación bidireccional

TECNICAS USADAS:
- threading.Event para señalización
- Timeout en wait() para verificación periódica
- Patrón de terminación graceful
- Comunicación bidireccional entre hilos

RESULTADO: Programa que termina automáticamente sin bucles infinitos

===============================================================================
                                PUNTO 4
===============================================================================
PROBLEMA: Analizar necesidad de sincronismo en Productor-consumidor.py

ARCHIVO: punto4_analisis_productor_consumidor.py

💡 ANÁLISIS DE PROBLEMAS IDENTIFICADOS:
1. ❌ Race Condition: Verificar q.full()/q.empty() + put()/get() no es atómico
2. ❌ Logging no thread-safe: Mensajes pueden intercalarse
3. ❌ Bucles infinitos sin condición de terminación

🔧 SOLUCIONES IMPLEMENTADAS:
- Lock para logging thread-safe (REGIÓN CRÍTICA IDENTIFICADA)
- Try-except con timeout en lugar de verificaciones previas
- Condiciones de terminación claras
- Manejo robusto de excepciones

RESULTADO: Versión mejorada con sincronismo adecuado y sin race conditions

===============================================================================
                                PUNTO 5
===============================================================================
PROBLEMA: Tres hilos coordinados con lista compartida y condición de terminación

ARCHIVO: punto5_tres_hilos_lista.py

SOLUCION:
• Hilo 1: Genera números aleatorios (1-100) e inserta en lista
• Hilo 2: Recorre circularmente y sustituye 0s por -1
• Hilo 3: Monitorea suma y aborta otros cuando supera 20,000
• Sincronización completa con Lock y Event

TECNICAS USADAS:
- Múltiples hilos coordinados
- Lista compartida con acceso thread-safe
- Recorrido circular con índice persistente
- Condición de terminación dinámica
- Event para señalización de fin

RESULTADO: Sistema robusto de tres hilos con terminación automática

===============================================================================
                                PUNTO 6
===============================================================================
PROBLEMA: Competencia entre 10 hilos sumando números aleatorios

ARCHIVO: punto6_competencia_hilos.py

SOLUCION:
• 10 hilos simultáneos, cada uno suma 100 números (1-1000)
• ThreadPoolExecutor para gestión eficiente de hilos
• Recolección thread-safe de resultados
• Sistema de ranking con estadísticas detalladas
• Análisis de escalabilidad con diferentes números de workers

TECNICAS USADAS:
- concurrent.futures.ThreadPoolExecutor
- as_completed() para procesamiento de resultados
- Diccionario thread-safe para almacenar resultados
- Cálculo de estadísticas (promedio, máximo, mínimo)
- Sistema de competencia con ranking

RESULTADO: Competencia completa con ganador, estadísticas y análisis de rendimiento

===============================================================================
                                PUNTO 7
===============================================================================
PROBLEMA: Programa para listar y eliminar procesos del sistema

ARCHIVO: punto7_gestor_procesos.py

SOLUCION:
• Compatibilidad multiplataforma (Windows, Linux, macOS)
• Uso de psutil para funcionalidad avanzada (si está disponible)
• Métodos alternativos usando comandos del sistema
• Verificación de permisos de administrador
• Interfaz interactiva con menú de opciones

TECNICAS USADAS:
- psutil para gestión avanzada de procesos
- subprocess para comandos del sistema
- Detección de SO (os.name) para compatibilidad
- Manejo de permisos y excepciones
- Monitoreo en tiempo real con limpieza de pantalla

RESULTADO: Gestor completo de procesos con capacidades de monitoreo y eliminación

===============================================================================
                                PUNTO 8
===============================================================================
PROBLEMA: Explicar cómputo distribuido para investigación médica

ARCHIVO: punto8_computo_distribuido.py

💡 SOLUCIÓN INTEGRAL:
• Explicación detallada de Folding@home, BOINC, Rosetta@home
• Simulador educativo del proceso de cómputo distribuido
• Demostración práctica con múltiples "clientes" voluntarios
• Información sobre impacto real en investigación médica
• Guía práctica para empezar a contribuir

TECNICAS USADAS:
- Simulación de red distribuida con threading
- Hash de verificación para integridad de resultados
- Sistema de puntos y estadísticas
- Documentación comprensiva con ejemplos reales

RESULTADO: Comprensión completa del cómputo distribuido + simulador funcional

===============================================================================
                                PUNTO 9 ⭐ MÁS IMPORTANTE
===============================================================================
PROBLEMA: Optimizar PruebaReal.py de ~9 minutos a tiempo mínimo

ARCHIVO: punto9_pruebareal_optimizado.py

💡 ANÁLISIS DEL PROBLEMA ORIGINAL:
- ❌ Procesamiento secuencial de 1,000 órdenes
- ❌ Tiempo de espera acumulativo (0-1 segundo por orden)
- ❌ No aprovecha capacidad de procesamiento paralelo
- ❌ Resultado: ~9 minutos de ejecución

🚀 SOLUCIONES IMPLEMENTADAS:

1. **Threading con ThreadPoolExecutor**:
   - 10 workers procesando simultáneamente
   - Reducción de tiempo de ~9 minutos a ~1 minuto

2. **Sistema basado en Queue**:
   - Distribución de trabajo con queue.Queue()
   - Workers que consumen tareas de la cola

3. **Optimizaciones adicionales**:
   - Logging thread-safe con Lock
   - Reportes de progreso no bloqueantes
   - Manejo robusto de excepciones
   - Sistema de benchmarking integrado

TECNICAS USADAS:
- concurrent.futures.ThreadPoolExecutor
- queue.Queue para distribución de trabajo
- threading.Lock para sincronización
- Medición precisa de rendimiento
- Análisis de escalabilidad

RESULTADO: MEJORA DE RENDIMIENTO:
- ⏱️ Tiempo original: ~9 minutos (540 segundos)
- ⚡ Tiempo optimizado: ~1 minuto (60 segundos)  
- 🚀 Factor de mejora: 9x más rápido
- 📈 Mejora porcentual: 89% reducción de tiempo

===============================================================================
                            TÉCNICAS GENERALES APLICADAS
===============================================================================

🔧 SINCRONIZACIÓN:
• threading.Lock - Protección de regiones críticas
• threading.Event - Señalización entre hilos
• queue.Queue - Comunicación thread-safe
• Timeout en operaciones bloqueantes

🔧 PATRONES DE CONCURRENCIA:
• Productor-Consumidor con cola
• Pool de workers para paralelización
• Event-driven programming
• Coordinación de múltiples hilos

🔧 OPTIMIZACIÓN DE RENDIMIENTO:
• Medición precisa de tiempos de ejecución
• Análisis de escalabilidad
• Benchmarking comparativo
• Identificación de cuellos de botella

🔧 ROBUSTEZ Y CALIDAD:
• Manejo de excepciones comprehensivo
• Terminación graceful de hilos
• Logging thread-safe
• Validación de entrada de datos

===============================================================================
                                CONCLUSIONES
===============================================================================

OBJETIVOS ALCANZADOS:
1. Dominio de conceptos de threading y sincronización
2. Aplicación práctica a problemas reales
3. Optimización significativa de rendimiento (9x mejora)
4. Comprensión de sistemas distribuidos
5. Implementación de patrones de concurrencia robustos

APRENDIZAJES CLAVE:
• La programación concurrente puede generar mejoras dramáticas de rendimiento
• La sincronización adecuada es crucial para evitar race conditions
• Los patrones como ThreadPool simplifican la gestión de hilos
• El análisis de rendimiento guía las optimizaciones efectivas

IMPACTO REAL:
• Reducción de 9 minutos a 1 minuto en procesamiento masivo
• Técnicas aplicables a sistemas de producción
• Fundamentos para arquitecturas escalables
• Preparación para sistemas distribuidos complejos

===============================================================================
                                EJECUCIÓN
===============================================================================

Para ejecutar cualquier punto del taller:

```bash
# Punto específico
python punto1_area_figura.py
python punto2_hilo_secuencia.py
# ... etc

# Punto más importante (optimización)
python punto9_pruebareal_optimizado.py
```

Cada archivo es completamente funcional e incluye:
- Explicaciones detalladas
- Múltiples opciones de ejecución
- Sistemas de demo y benchmarking
- Documentación comprehensiva

===============================================================================
"""

def mostrar_resumen():
    """Muestra un resumen interactivo del taller completo"""
    
    print("TALLER II - PROGRAMACION CONCURRENTE COMPLETADO")
    print("="*60)
    
    archivos_creados = [
        "punto1_area_figura.py - Cálculo geométrico con hilos",
        "punto2_hilo_secuencia.py - Secuencia entre números", 
        "punto3_eventos_modificado.py - Eventos con terminación",
        "punto4_analisis_productor_consumidor.py - Análisis sincronismo",
        "punto5_tres_hilos_lista.py - Coordinación de tres hilos",
        "punto6_competencia_hilos.py - Competencia de 10 hilos", 
        "punto7_gestor_procesos.py - Gestor de procesos sistema",
        "punto8_computo_distribuido.py - Cómputo distribuido",
        "punto9_pruebareal_optimizado.py - ⭐ OPTIMIZACIÓN PRINCIPAL",
        "RESUMEN_TALLER_II_COMPLETO.py - Este archivo resumen"
    ]
    
    print("ARCHIVOS CREADOS:")
    for i, archivo in enumerate(archivos_creados, 1):
        if "punto9" in archivo:
            print(f"   {i:2d}. {archivo}")
        else:
            print(f"   {i:2d}. {archivo}")
    
    print(f"\nLOGROS PRINCIPALES:")
    print("   • 9 puntos del taller completados exitosamente")
    print("   • Optimización de rendimiento: 9x mejora (9 min → 1 min)")
    print("   • Técnicas avanzadas de threading implementadas")
    print("   • Sistemas robustos con manejo de errores")
    print("   • Documentación comprehensiva incluida")
    
    print(f"\nPUNTO MAS IMPACTANTE:")
    print("   Punto 9: Optimización de PruebaReal.py")
    print("   De ~9 minutos a ~1 minuto de ejecución")
    print("   Factor de mejora: 9x más rápido")
    
    print(f"\nPARA EMPEZAR:")
    print("   python punto9_pruebareal_optimizado.py  # Lo más importante")
    print("   python punto6_competencia_hilos.py      # Más divertido")
    print("   python punto8_computo_distribuido.py    # Más educativo")

if __name__ == "__main__":
    mostrar_resumen()
