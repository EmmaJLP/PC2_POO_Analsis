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
# Atributos de instancia

# Se crea una clase llamada Carro
class Carro:

    # Se define el constructor de la clase
    # Este metodo se ejecuta automaticamente cuando se crea un objeto
    # self representa al objeto actual
    # color es un dato que recibira el objeto
    def __init__(self, color):

        # se crea un atributo de instancia llamado color
        # el atributo pertenece unicamente al objeto que se esta creando
        # se almacena el valor reccibido en el parametro color
        self. color = color

