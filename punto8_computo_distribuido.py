"""
=============================================================================
PUNTO 8: CÓMPUTO DISTRIBUIDO PARA INVESTIGACIÓN MÉDICA
=============================================================================

RESPUESTA COMPLETA: Cómo colaborar cediendo tiempo de proceso para investigación

El cómputo distribuido permite que voluntarios de todo el mundo donen el tiempo
de procesamiento inactivo de sus computadoras para ayudar en investigaciones
científicas, especialmente en el área médica.
"""

import threading
import time
import random
import hashlib
import json
from datetime import datetime

class SimuladorComputoDistribuido:
    """
    Simulador educativo que demuestra cómo funciona el cómputo distribuido
    para investigación médica (como Folding@home, Rosetta@home, etc.)
    """
    
    def __init__(self):
        self.trabajos_completados = 0
        self.puntos_totales = 0
        self.lock = threading.Lock()
        self.activo = True
        
    def simular_plegamiento_proteina(self, trabajo_id, complejidad):
        """
        Simula el plegamiento de proteínas (como Folding@home)
        """
        inicio = time.time()
        
        print(f"🧬 Iniciando simulación de plegamiento - Trabajo {trabajo_id}")
        print(f"   Complejidad: {complejidad} iteraciones")
        
        # Simular cálculos intensivos
        resultado = 0
        for i in range(complejidad):
            # Simular cálculos de mecánica molecular
            resultado += random.random() * (i + 1)
            
            if i % (complejidad // 10) == 0:
                progreso = (i / complejidad) * 100
                print(f"   Progreso trabajo {trabajo_id}: {progreso:.1f}%")
            
            time.sleep(0.001)  # Simular tiempo de procesamiento
        
        fin = time.time()
        tiempo_total = fin - inicio
        
        # Calcular "puntos" basados en complejidad y tiempo
        puntos = int(complejidad / tiempo_total * 10)
        
        with self.lock:
            self.trabajos_completados += 1
            self.puntos_totales += puntos
        
        print(f"✅ Trabajo {trabajo_id} completado!")
        print(f"   Tiempo: {tiempo_total:.2f}s | Puntos ganados: {puntos}")
        
        return {
            'trabajo_id': trabajo_id,
            'resultado': resultado,
            'tiempo': tiempo_total,
            'puntos': puntos,
            'hash_verificacion': hashlib.md5(str(resultado).encode()).hexdigest()
        }
    
    def cliente_voluntario(self, nombre_cliente, trabajos_maximos=3):
        """
        Simula un cliente voluntario que procesa trabajos
        """
        print(f"🖥️  Cliente '{nombre_cliente}' iniciado como voluntario")
        
        trabajos_procesados = 0
        
        while self.activo and trabajos_procesados < trabajos_maximos:
            # Obtener trabajo del "servidor"
            trabajo_id = f"{nombre_cliente}-{trabajos_procesados + 1}"
            complejidad = random.randint(100, 500)
            
            # Procesar trabajo
            resultado = self.simular_plegamiento_proteina(trabajo_id, complejidad)
            
            # Enviar resultado al "servidor"
            print(f"📤 {nombre_cliente}: Enviando resultado al servidor...")
            
            trabajos_procesados += 1
            
            # Pausa entre trabajos
            time.sleep(random.uniform(0.5, 2.0))
        
        print(f"🏁 Cliente '{nombre_cliente}' terminó su contribución")

def explicacion_computo_distribuido():
    """
    Explicación detallada del cómputo distribuido para investigación médica
    """
    
    print("""
╔══════════════════════════════════════════════════════════════════════════════╗
║                    CÓMPUTO DISTRIBUIDO PARA INVESTIGACIÓN MÉDICA            ║
╚══════════════════════════════════════════════════════════════════════════════╝

🔬 ¿QUÉ ES EL CÓMPUTO DISTRIBUIDO PARA INVESTIGACIÓN?

El cómputo distribuido permite que miles de voluntarios alrededor del mundo 
donen el tiempo de procesamiento inactivo de sus computadoras para ayudar en 
investigaciones científicas cruciales, especialmente en medicina.

🧬 PROYECTOS PRINCIPALES PARA INVESTIGACIÓN MÉDICA:

1. 📌 FOLDING@HOME (https://foldingathome.org/)
   • Estudia el plegamiento de proteínas
   • Ayuda a entender enfermedades como Alzheimer, Cáncer, COVID-19
   • Ha contribuido a descubrimientos sobre medicamentos

2. 📌 ROSETTA@HOME (https://boinc.bakerlab.org/)
   • Predice estructuras de proteínas
   • Diseña nuevas proteínas para medicina
   • Desarrolla vacunas y tratamientos

3. 📌 WORLD COMMUNITY GRID (IBM)
   • Múltiples proyectos médicos simultáneos
   • Investigación de cáncer, VIH, tuberculosis
   • Búsqueda de nuevos medicamentos

4. 📌 BOINC (Berkeley Open Infrastructure)
   • Plataforma para múltiples proyectos científicos
   • Incluye investigación médica, climática, astronómica

💡 ¿CÓMO FUNCIONA TÉCNICAMENTE?

1. 🖥️  INSTALACIÓN:
   • Descargas cliente software (Folding@home, BOINC, etc.)
   • Configuras cuántos recursos donar (CPU, GPU, RAM)
   • Estableces horarios (solo cuando no uses la PC)

2. 🔄 PROCESO:
   • El servidor central envía "unidades de trabajo"
   • Tu computadora procesa cálculos complejos
   • Envías resultados de vuelta al servidor
   • Recibes nuevas tareas automáticamente

3. 🏆 RECONOCIMIENTO:
   • Ganas "puntos" por contribución
   • Participas en rankings globales
   • Ves estadísticas de tu impacto

🔧 TECNOLOGÍAS UTILIZADAS:

• Paralelización masiva de tareas
• Algoritmos de mecánica molecular
• Simulaciones Monte Carlo
• Machine Learning para análisis
• Sistemas distribuidos tolerantes a fallos

📊 IMPACTO REAL EN INVESTIGACIÓN MÉDICA:

✅ COVID-19: Folding@home alcanzó 2.4 ExaFLOPS durante la pandemia
✅ ALZHEIMER: Identificación de nuevos targets terapéuticos  
✅ CÁNCER: Descubrimiento de inhibidores de proteínas oncogénicas
✅ PARKINSON: Comprensión del mal plegamiento de α-sinucleína
✅ MEDICAMENTOS: Aceleración del drug discovery de años a meses

🚀 CÓMO EMPEZAR A CONTRIBUIR:

1. Visita foldinghome.org o boinc.berkeley.edu
2. Descarga e instala el cliente
3. Crea una cuenta y únete a un equipo
4. Configura nivel de donación de recursos
5. ¡Deja que tu PC ayude mientras duermes!

💻 REQUISITOS MÍNIMOS:
• Cualquier PC moderna (Windows/Mac/Linux)
• Conexión a internet estable
• Al menos 2GB RAM disponibles
• GPU moderna (opcional pero muy útil)

🌍 BENEFICIOS DE PARTICIPAR:

• Contribuyes directamente a salvar vidas
• Participas en ciencia de vanguardia
• Tu PC inactiva genera valor social
• Te unes a una comunidad global de científicos ciudadanos
• No requiere conocimientos técnicos avanzados

⚡ EJEMPLO DE CONTRIBUCIÓN:
Si donas 8 horas nocturnas x 365 días = 2,920 horas/año
Equivale aproximadamente a 6 meses de trabajo de una estación científica
¡Tu aporte puede acelerar descubrimientos médicos significativamente!
""")

def demo_interactiva():
    """
    Demostración interactiva del cómputo distribuido
    """
    print("\n🚀 DEMOSTRACIÓN INTERACTIVA DE CÓMPUTO DISTRIBUIDO")
    print("="*60)
    
    simulador = SimuladorComputoDistribuido()
    
    # Simular múltiples clientes voluntarios
    clientes = []
    nombres_clientes = ["PC-Casa-Ana", "Laptop-Carlos", "Workstation-Lab", "PC-Oficina-María"]
    
    for nombre in nombres_clientes:
        cliente = threading.Thread(
            target=simulador.cliente_voluntario,
            args=(nombre, 2),  # 2 trabajos por cliente
            name=f"Cliente-{nombre}"
        )
        clientes.append(cliente)
    
    # Iniciar simulación
    inicio = time.time()
    
    print(f"\n🌐 Iniciando red de cómputo distribuido con {len(clientes)} voluntarios...")
    
    for cliente in clientes:
        cliente.start()
        time.sleep(0.5)  # Escalonar inicio
    
    # Esperar que terminen todos
    for cliente in clientes:
        cliente.join()
    
    fin = time.time()
    
    # Mostrar resultados
    print(f"\n{'='*60}")
    print("📊 RESULTADOS DE LA SESIÓN DE CÓMPUTO DISTRIBUIDO")
    print(f"{'='*60}")
    print(f"⏱️  Tiempo total de sesión: {fin - inicio:.1f} segundos")
    print(f"🧬 Trabajos completados: {simulador.trabajos_completados}")
    print(f"🏆 Puntos totales generados: {simulador.puntos_totales}")
    print(f"📈 Trabajos por minuto: {simulador.trabajos_completados / ((fin - inicio) / 60):.1f}")
    
    print(f"\n💡 En un escenario real:")
    print(f"   • Cada trabajo representaría horas de cálculo")
    print(f"   • Los resultados se usarían para investigación médica real")
    print(f"   • Miles de voluntarios procesarían simultáneamente")
    print(f"   • Los descubrimientos podrían salvar vidas")

def main():
    print("🧬 CÓMPUTO DISTRIBUIDO PARA INVESTIGACIÓN MÉDICA 🧬")
    print("\n¿Qué te interesa ver?")
    print("1. Explicación completa del cómputo distribuido")
    print("2. Demostración interactiva")
    print("3. Ambas")
    
    opcion = input("\nSelecciona opción (1-3): ").strip()
    
    if opcion in ["1", "3"]:
        explicacion_computo_distribuido()
    
    if opcion in ["2", "3"]:
        demo_interactiva()
    
    print(f"\n{'='*60}")
    print("🌟 ¡ÚNETE A LA REVOLUCIÓN DEL CÓMPUTO CIUDADANO!")
    print("   Tu computadora puede ayudar a curar enfermedades")
    print("   Visita: foldinghome.org para empezar HOY")
    print(f"{'='*60}")

if __name__ == "__main__":
    main()
