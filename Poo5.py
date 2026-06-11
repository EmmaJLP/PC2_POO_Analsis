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

# Se crea una clase.
# NombreClase debe reemplazarse por el nombre que deseamos dar a la clase.
class NombreClase:

    # Se define el método constructor.
    # _init_ se ejecuta automáticamente al crear un objeto.
    # self representa al objeto actual.
    # atributo1 y atributo2 son parámetros que recibirá el constructor.
    def __init__(self, atributo1, atributo2):

        # Se crea el atributo atributo1 dentro del objeto.
        # Se almacena el valor recibido en el parametro atributo1.
        self.atributo1 = atributo1

        # Se crea el atributo atributo2 dentro del objeto.
        # Se almacena el valor recibido en el parámetro atributo2.
        self.atributo2 = atributo2
