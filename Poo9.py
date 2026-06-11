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
# Fundamentos de POO en python
# Métodos
# Se crea una clase llamada perro
class Perro:

    # Se crea un metodo llamado ladrar
    # Un metodo es una funcion que esta adentro de una clase
    # self representa al objeto que ejecutara el motodo
    def ladrar(self):

        # Esta instruccion muestra el mensaje
        # En este caso representa el sonido que hace el perro
        print("Guau")

# se crea un objeto llamado mi perro
# A partir de la clase Perro
mi_perro = Perro()

# el objeto mi_perro ejecuta el metodo ladrar ().
# al ejecutar se mostrara el mensaje "Guau"
mi_perro.ladrar()