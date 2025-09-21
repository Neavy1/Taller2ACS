import threading
import time

'''
Modificación del código Eventos.py para permitir terminación genérica
cuando genera_eventos() complete todas sus iteraciones.

Se agregan señales mediante la clase Event para controlar el fin del programa.
'''

# Event para señalizar cada evento individual
ev = threading.Event()

# Event para señalizar que el generador ha terminado todas sus iteraciones
fin_programa = threading.Event()

def genera_eventos():
    """
    Genera 5 eventos con intervalo de 2 segundos.
    Al terminar, señaliza el fin del programa.
    """
    print("Iniciando generador de eventos...")
    
    for x in range(5):
        print(f"Generando evento {x + 1}/5")
        time.sleep(2)
        ev.set()  # Activar evento para escribe_algo()
        time.sleep(0.1)  # Pequeño delay para asegurar procesamiento
        
    print("Generador completó todas las iteraciones")
    
    # Señalizar fin del programa
    fin_programa.set()
    print("Señal de fin enviada")

def escribe_algo():
    """
    Escribe mensaje cada vez que se activa un evento.
    Termina cuando se señaliza el fin del programa.
    """
    print("Iniciando receptor de eventos...")
    contador = 0
    
    while not fin_programa.is_set():
        # Esperar evento con timeout para revisar periódicamente si debe terminar
        if ev.wait(timeout=1.0):  # Timeout de 1 segundo
            contador += 1
            print(f"¡Evento recibido! #{contador}: hola")
            ev.clear()  # Limpiar evento para próxima iteración
        
        # Verificar nuevamente si debe terminar (por si no hay más eventos)
        if fin_programa.is_set():
            break
    
    print(f"Receptor terminando. Total eventos procesados: {contador}")

def main():
    print("=== PROGRAMA DE EVENTOS CON TERMINACIÓN GENÉRICA ===\n")
    
    # Crear hilos
    T1 = threading.Thread(target=genera_eventos, name="GeneradorEventos")
    T2 = threading.Thread(target=escribe_algo, name="ReceptorEventos")
    
    # Iniciar hilos
    print("Iniciando hilos...")
    T1.start()
    T2.start()
    
    # Esperar que terminen los hilos
    T1.join()
    print("Hilo generador terminado")
    
    T2.join()
    print("Hilo receptor terminado")
    
    print("\n=== PROGRAMA TERMINADO GENÉRICAMENTE ===")

# Versión alternativa con más control
def version_avanzada():
    print("=== VERSIÓN AVANZADA CON MÁS CONTROL ===\n")
    
    # Events para control más granular
    evento_principal = threading.Event()
    fin_generacion = threading.Event()
    confirmacion_fin = threading.Event()
    
    def generador_avanzado():
        print("Generador avanzado iniciado")
        
        for i in range(3):  # Menos eventos para demo
            print(f"Generando evento avanzado {i + 1}/3")
            time.sleep(1.5)
            evento_principal.set()
            time.sleep(0.2)
        
        print("Generador: Señalizando fin de generación")
        fin_generacion.set()
        
        # Esperar confirmación antes de terminar
        confirmacion_fin.wait()
        print("Generador: Confirmación recibida, terminando")
    
    def receptor_avanzado():
        print("Receptor avanzado iniciado")
        eventos_procesados = 0
        
        while True:
            if evento_principal.wait(timeout=0.5):
                eventos_procesados += 1
                print(f"Receptor: Evento procesado #{eventos_procesados}")
                evento_principal.clear()
            
            if fin_generacion.is_set():
                print("Receptor: Fin de generación detectado")
                break
        
        print(f"Receptor: Enviando confirmación. Total eventos: {eventos_procesados}")
        confirmacion_fin.set()
    
    # Ejecutar versión avanzada
    gen = threading.Thread(target=generador_avanzado, name="GenAvanzado")
    rec = threading.Thread(target=receptor_avanzado, name="RecAvanzado")
    
    gen.start()
    rec.start()
    
    gen.join()
    rec.join()
    
    print("Versión avanzada completada")

if __name__ == "__main__":
    opcion = input("¿Ejecutar versión básica (b) o avanzada (a)? ").lower()
    
    if opcion == 'a':
        version_avanzada()
    else:
        main()
