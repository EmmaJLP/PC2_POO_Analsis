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

# Clase Alumno
class Alumno:

    # Constructor
    def __init__(self, nombre, nota1, nota2):

        self.nombre = nombre
        self.nota1 = nota1
        self.nota2 = nota2

    # metodo para calcular promedio
    def mostrar_promedio(self):

        promedio = (self.nota1 + self.nota2) / 2

        return promedio

# Crea objeto
alumno1 = Alumno("Carlos", 80, 90)

# mostrar promedio
print("Promedio: ", alumno1.mostrar_promedio())

