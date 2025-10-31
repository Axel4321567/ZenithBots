import os
import sys
import subprocess
import json
from pathlib import Path

class ZenithBotsManager:
    def __init__(self):
        self.project_root = Path(__file__).parent.parent
        self.bots_dir = self.project_root / "bots"
        self.python_venv = self.project_root / "venv" / "Scripts" / "python.exe"
        
    def discover_bots(self):
        """Descubre todos los bots disponibles"""
        bots = {
            'nodejs': [],
            'python': []
        }
        
        if not self.bots_dir.exists():
            return bots
            
        # Buscar bots de Node.js
        for item in self.bots_dir.iterdir():
            if item.is_dir() and item.name != 'python-bots':
                index_js = item / 'index.js'
                if index_js.exists():
                    bots['nodejs'].append(item.name)
        
        # Buscar bots de Python
        python_bots_dir = self.bots_dir / 'python-bots'
        if python_bots_dir.exists():
            for item in python_bots_dir.iterdir():
                if item.is_dir():
                    main_py = item / 'main.py'
                    if main_py.exists():
                        bots['python'].append(item.name)
        
        return bots
    
    def start_nodejs_bot(self, bot_name):
        """Iniciar un bot de Node.js"""
        bot_path = self.bots_dir / bot_name / 'index.js'
        if not bot_path.exists():
            print(f"❌ Bot de Node.js '{bot_name}' no encontrado")
            return False
            
        try:
            print(f"🚀 Iniciando bot de Node.js: {bot_name}")
            subprocess.run(['node', str(bot_path)], cwd=str(bot_path.parent))
            return True
        except Exception as e:
            print(f"❌ Error iniciando bot {bot_name}: {e}")
            return False
    
    def start_python_bot(self, bot_name):
        """Iniciar un bot de Python"""
        bot_path = self.bots_dir / 'python-bots' / bot_name / 'main.py'
        if not bot_path.exists():
            print(f"❌ Bot de Python '{bot_name}' no encontrado")
            return False
            
        try:
            print(f"🚀 Iniciando bot de Python: {bot_name}")
            subprocess.run([str(self.python_venv), str(bot_path)], cwd=str(bot_path.parent))
            return True
        except Exception as e:
            print(f"❌ Error iniciando bot {bot_name}: {e}")
            return False
    
    def list_bots(self):
        """Listar todos los bots disponibles"""
        bots = self.discover_bots()
        
        print("\n🤖 Bots disponibles:")
        print("\n📦 Node.js Bots:")
        if bots['nodejs']:
            for bot in bots['nodejs']:
                print(f"  • {bot}")
        else:
            print("  Ninguno encontrado")
            
        print("\n🐍 Python Bots:")
        if bots['python']:
            for bot in bots['python']:
                print(f"  • {bot}")
        else:
            print("  Ninguno encontrado")
        print()
    
    def validate_environment(self):
        """Validar que el entorno esté configurado correctamente"""
        issues = []
        
        # Verificar Node.js
        try:
            result = subprocess.run(['node', '--version'], capture_output=True, text=True)
            if result.returncode == 0:
                print(f"✅ Node.js: {result.stdout.strip()}")
            else:
                issues.append("Node.js no está instalado")
        except FileNotFoundError:
            issues.append("Node.js no está instalado")
        
        # Verificar Python
        if self.python_venv.exists():
            try:
                result = subprocess.run([str(self.python_venv), '--version'], capture_output=True, text=True)
                if result.returncode == 0:
                    print(f"✅ Python (venv): {result.stdout.strip()}")
                else:
                    issues.append("Entorno virtual de Python tiene problemas")
            except FileNotFoundError:
                issues.append("Entorno virtual de Python no funciona")
        else:
            issues.append("Entorno virtual de Python no encontrado")
        
        # Verificar archivo .env
        env_file = self.project_root / '.env'
        if env_file.exists():
            print("✅ Archivo .env encontrado")
        else:
            issues.append("Archivo .env no encontrado")
        
        if issues:
            print("\n❌ Problemas encontrados:")
            for issue in issues:
                print(f"  • {issue}")
            return False
        else:
            print("\n✅ Entorno configurado correctamente")
            return True

def main():
    manager = ZenithBotsManager()
    
    if len(sys.argv) < 2:
        print("""
🤖 ZenithBots Manager (Python)

Uso: python scripts/bot-manager.py <comando> [opciones]

Comandos:
  list                    - Lista todos los bots disponibles
  start <tipo> <nombre>   - Inicia un bot específico
  validate               - Valida el entorno de desarrollo

Tipos de bot:
  nodejs, node, js       - Bot de Node.js
  python, py             - Bot de Python

Ejemplos:
  python scripts/bot-manager.py list
  python scripts/bot-manager.py start python music-bot
  python scripts/bot-manager.py start nodejs example-bot
  python scripts/bot-manager.py validate
        """)
        return
    
    command = sys.argv[1].lower()
    
    if command == 'list':
        manager.list_bots()
    
    elif command == 'validate':
        manager.validate_environment()
    
    elif command == 'start':
        if len(sys.argv) < 4:
            print("❌ Uso: start <tipo> <nombre>")
            return
            
        bot_type = sys.argv[2].lower()
        bot_name = sys.argv[3]
        
        if bot_type in ['nodejs', 'node', 'js']:
            manager.start_nodejs_bot(bot_name)
        elif bot_type in ['python', 'py']:
            manager.start_python_bot(bot_name)
        else:
            print(f"❌ Tipo de bot no válido: {bot_type}")
            print("Tipos válidos: nodejs, python")
    
    else:
        print(f"❌ Comando no reconocido: {command}")

if __name__ == "__main__":
    main()