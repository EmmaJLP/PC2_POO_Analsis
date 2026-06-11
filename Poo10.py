# JElP
# Jonathan Emanuel López Pernillo
from rich.console import Console
import pyfiglet
from colorama import init, Fore, Back, Style
init()
titulo = pyfiglet.figlet_format("J E L P")
print(Fore.MAGENTA + titulo + Style.RESET_ALL)
titulo = pyfiglet.figlet_format("P e r n i l l o")
print(Fore.YELLOW + titulo + Style.RESET_ALL)
print(Fore.CYAN + "")
console = Console()
console.print("🐳 [bold cyan]Nombre:[/bold cyan] Jonathan Emanuel")
console.print("🐢 [green]Edad:[/green] 17")
console.print("🦈 [bold]Proceso completado[/bold]")
# Fundamentos de POO en Python
# Metodos con Parametros

# se crea una clase llamada Persona
class Persona:

    # se define un metodo llamado saludar
    #self representa al objeto que ejecuta el metodo
    #nombre es un parametro que recibira informacicion
    #cuando el metodo sea llamado
    def saludar(self, nombre):
        # Se muestra un mensaje "salida de datos"
        # La f antes de las comillas indica una f-string
        # Permite insertar el valo de la variable nombre
        # dentro del texto
        print(f"🧊 Hola, {nombre} ")

# Se cre un objeto llamado p a partir de la persona
p = Persona()

# el objeto p ejecuta el motodo saludar ()
#se envia el valor "Valentino" como argumento
# al parametro nombre
p. saludar("🥓 Valentino")