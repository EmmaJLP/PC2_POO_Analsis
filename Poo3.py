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
# Atributos

# se crea una clase Perro
# la clase es una plantilla para crear objetos de tipo Perro
class Perro:
    # se define el constructor de la clase
    # este metodo se ejecuta automaticamente cuando se crea un objeto
    # self representa el objeto actual
    # nombre recibe el nombre del perro
    # raza recibe el nomnre del perro
    def __init__(self, nombre, raza):
        # se crea el atributo nombre dentro del objeto
        # self.nombre pertenece al objeto
        # se almacena el valor recibido del parametro nombre
        self.nombre = nombre
        # se crea el atributo raza dentro del objeto
        # self.raza pertenece al objeto
        # se almacena el valor recibido del parametro raza
        self.raza = raza

