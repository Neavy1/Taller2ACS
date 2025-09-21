import os
import sys
import time
import signal
import subprocess
import threading
from datetime import datetime

# Intentar importar psutil (más robusto)
try:
    import psutil
    PSUTIL_DISPONIBLE = True
except ImportError:
    PSUTIL_DISPONIBLE = False
    print("psutil no esta instalado. Usando metodos alternativos.")
    print("   Para mejor funcionalidad, instala: pip install psutil")

class GestorProcesos:
    def __init__(self):
        self.procesos_cache = []
        self.filtro_actual = ""
    
    def es_admin(self):
        """Verifica si el script se ejecuta con permisos de administrador"""
        try:
            return os.getuid() == 0
        except AttributeError:
            # Windows
            import ctypes
            try:
                return ctypes.windll.shell32.IsUserAnAdmin()
            except:
                return False
    
    def listar_procesos_psutil(self):
        """Lista procesos usando psutil (método preferido)"""
        if not PSUTIL_DISPONIBLE:
            return []
        
        procesos = []
        print("🔍 Obteniendo lista de procesos...")
        
        try:
            for proc in psutil.process_iter(['pid', 'name', 'username', 'memory_info', 'cpu_percent']):
                try:
                    info = proc.info
                    memoria_mb = info['memory_info'].rss / (1024 * 1024) if info['memory_info'] else 0
                    
                    procesos.append({
                        'pid': info['pid'],
                        'nombre': info['name'] or 'N/A',
                        'usuario': info['username'] or 'N/A',
                        'memoria_mb': memoria_mb,
                        'cpu_percent': info['cpu_percent'] or 0
                    })
                except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                    continue
        except Exception as e:
            print(f"Error obteniendo procesos: {e}")
        
        return sorted(procesos, key=lambda x: x['pid'])
    
    def listar_procesos_sistema(self):
        """Lista procesos usando comandos del sistema (método alternativo)"""
        procesos = []
        
        try:
            if os.name == 'nt':  # Windows
                resultado = subprocess.run(
                    ['tasklist', '/fo', 'csv'],
                    capture_output=True,
                    text=True,
                    timeout=10
                )
                
                if resultado.returncode == 0:
                    lineas = resultado.stdout.strip().split('\n')[1:]  # Omitir header
                    for linea in lineas:
                        campos = [campo.strip('"') for campo in linea.split('","')]
                        if len(campos) >= 5:
                            try:
                                procesos.append({
                                    'pid': int(campos[1]),
                                    'nombre': campos[0],
                                    'usuario': 'N/A',
                                    'memoria_mb': float(campos[4].replace(',', '').replace(' K', '')) / 1024,
                                    'cpu_percent': 0
                                })
                            except (ValueError, IndexError):
                                continue
            
            else:  # Unix/Linux/macOS
                resultado = subprocess.run(
                    ['ps', 'aux'],
                    capture_output=True,
                    text=True,
                    timeout=10
                )
                
                if resultado.returncode == 0:
                    lineas = resultado.stdout.strip().split('\n')[1:]  # Omitir header
                    for linea in lineas:
                        campos = linea.split()
                        if len(campos) >= 11:
                            try:
                                procesos.append({
                                    'pid': int(campos[1]),
                                    'nombre': ' '.join(campos[10:]),
                                    'usuario': campos[0],
                                    'memoria_mb': float(campos[5]) / 1024,  # RSS en KB
                                    'cpu_percent': float(campos[2])
                                })
                            except (ValueError, IndexError):
                                continue
        
        except subprocess.TimeoutExpired:
            print("⏰ Timeout obteniendo lista de procesos")
        except Exception as e:
            print(f"❌ Error: {e}")
        
        return sorted(procesos, key=lambda x: x['pid'])
    
    def obtener_procesos(self):
        """Obtiene la lista de procesos usando el mejor método disponible"""
        if PSUTIL_DISPONIBLE:
            return self.listar_procesos_psutil()
        else:
            return self.listar_procesos_sistema()
    
    def mostrar_procesos(self, procesos, filtro="", limite=50):
        """Muestra la lista de procesos de forma formateada"""
        if filtro:
            procesos = [p for p in procesos if filtro.lower() in p['nombre'].lower()]
        
        print(f"\n{'='*80}")
        print(f"📋 PROCESOS DEL SISTEMA ({len(procesos)} encontrados)")
        if filtro:
            print(f"🔍 Filtro aplicado: '{filtro}'")
        print(f"{'='*80}")
        
        # Header
        print(f"{'PID':>8} {'NOMBRE':25} {'USUARIO':15} {'MEMORIA':>10} {'CPU%':>8}")
        print("-" * 80)
        
        # Mostrar procesos (limitado)
        for i, proc in enumerate(procesos[:limite]):
            memoria_str = f"{proc['memoria_mb']:.1f} MB"
            cpu_str = f"{proc['cpu_percent']:.1f}%"
            
            print(f"{proc['pid']:>8} {proc['nombre'][:24]:25} {proc['usuario'][:14]:15} {memoria_str:>10} {cpu_str:>8}")
        
        if len(procesos) > limite:
            print(f"\n... y {len(procesos) - limite} procesos más")
        
        self.procesos_cache = procesos
    
    def eliminar_proceso(self, pid):
        """Elimina un proceso por su PID"""
        try:
            pid = int(pid)
        except ValueError:
            print("❌ PID inválido")
            return False
        
        # Buscar proceso en cache
        proceso_encontrado = None
        for proc in self.procesos_cache:
            if proc['pid'] == pid:
                proceso_encontrado = proc
                break
        
        if not proceso_encontrado:
            print(f"❌ Proceso con PID {pid} no encontrado")
            return False
        
        print(f"⚠️  ¿Eliminar proceso '{proceso_encontrado['nombre']}' (PID: {pid})?")
        confirmacion = input("   Escriba 'CONFIRMAR' para proceder: ")
        
        if confirmacion != 'CONFIRMAR':
            print("❌ Operación cancelada")
            return False
        
        try:
            if PSUTIL_DISPONIBLE:
                # Usar psutil
                proceso = psutil.Process(pid)
                proceso.terminate()
                
                # Esperar terminación graceful
                try:
                    proceso.wait(timeout=5)
                    print(f"✅ Proceso {pid} terminado exitosamente")
                except psutil.TimeoutExpired:
                    # Force kill si no termina
                    proceso.kill()
                    print(f"⚡ Proceso {pid} eliminado forzosamente")
                
                return True
            
            else:
                # Usar métodos del sistema
                if os.name == 'nt':  # Windows
                    resultado = subprocess.run(
                        ['taskkill', '/F', '/PID', str(pid)],
                        capture_output=True,
                        text=True
                    )
                    
                    if resultado.returncode == 0:
                        print(f"✅ Proceso {pid} eliminado exitosamente")
                        return True
                    else:
                        print(f"❌ Error eliminando proceso: {resultado.stderr}")
                
                else:  # Unix/Linux/macOS
                    os.kill(pid, signal.SIGTERM)
                    time.sleep(1)
                    
                    # Verificar si terminó
                    try:
                        os.kill(pid, 0)  # Verificar si existe
                        # Si llega aquí, aún existe, usar SIGKILL
                        os.kill(pid, signal.SIGKILL)
                        print(f"⚡ Proceso {pid} eliminado forzosamente")
                    except OSError:
                        print(f"✅ Proceso {pid} terminado exitosamente")
                    
                    return True
        
        except psutil.NoSuchProcess:
            print(f"❌ Proceso {pid} ya no existe")
        except psutil.AccessDenied:
            print(f"❌ Sin permisos para eliminar proceso {pid}")
        except PermissionError:
            print(f"❌ Sin permisos para eliminar proceso {pid}")
        except OSError as e:
            print(f"❌ Error del sistema: {e}")
        except Exception as e:
            print(f"❌ Error inesperado: {e}")
        
        return False
    
    def monitoreo_continuo(self):
        """Monitoreo de procesos en tiempo real"""
        print("🔄 Iniciando monitoreo continuo (Ctrl+C para salir)")
        print("   Actualizando cada 3 segundos...\n")
        
        try:
            while True:
                os.system('cls' if os.name == 'nt' else 'clear')  # Limpiar pantalla
                
                procesos = self.obtener_procesos()
                
                # Mostrar solo top 20 por uso de memoria
                procesos_top = sorted(procesos, key=lambda x: x['memoria_mb'], reverse=True)
                
                print(f"🔄 MONITOREO EN TIEMPO REAL - {datetime.now().strftime('%H:%M:%S')}")
                self.mostrar_procesos(procesos_top, limite=20)
                
                time.sleep(3)
        
        except KeyboardInterrupt:
            print("\n\n🛑 Monitoreo detenido")

def main():
    gestor = GestorProcesos()
    
    if not gestor.es_admin():
        print("⚠️  ADVERTENCIA: No tienes permisos de administrador")
        print("   Algunas operaciones pueden fallar\n")
    
    while True:
        print(f"\n{'='*50}")
        print("🖥️  GESTOR DE PROCESOS DEL SISTEMA")
        print(f"{'='*50}")
        print("1. Listar todos los procesos")
        print("2. Buscar proceso por nombre")
        print("3. Eliminar proceso por PID")
        print("4. Mostrar procesos con más memoria")
        print("5. Monitoreo en tiempo real")
        print("6. Salir")
        
        opcion = input("\nSelecciona opción (1-6): ").strip()
        
        if opcion == "1":
            procesos = gestor.obtener_procesos()
            gestor.mostrar_procesos(procesos)
        
        elif opcion == "2":
            filtro = input("Ingrese nombre o parte del proceso a buscar: ").strip()
            if filtro:
                procesos = gestor.obtener_procesos()
                gestor.mostrar_procesos(procesos, filtro=filtro)
        
        elif opcion == "3":
            if not gestor.procesos_cache:
                print("Primero lista los procesos (opción 1)")
                continue
            
            pid = input("Ingrese PID del proceso a eliminar: ").strip()
            gestor.eliminar_proceso(pid)
        
        elif opcion == "4":
            procesos = gestor.obtener_procesos()
            procesos_memoria = sorted(procesos, key=lambda x: x['memoria_mb'], reverse=True)
            print("\n🔥 TOP PROCESOS POR USO DE MEMORIA:")
            gestor.mostrar_procesos(procesos_memoria, limite=20)
        
        elif opcion == "5":
            gestor.monitoreo_continuo()
        
        elif opcion == "6":
            print("👋 ¡Hasta luego!")
            break
        
        else:
            print("❌ Opción inválida")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Programa interrumpido por el usuario")
    except Exception as e:
        print(f"\n❌ Error inesperado: {e}")
