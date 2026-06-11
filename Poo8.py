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
# Atributos de clase

# Se crea una clase llamada Carro
class Carro:

    # Se crea un atributo de clase llamado ruedas
    # Este atributo pertenece a la clase Carro.
    # Todos los objetos creados a partir de esta clase
    # compartiran este mismo valor
    rueda = 4

# Se muestra el valor del atributo de clase ruedas
# No es necesario crear un objeto para accede a el
# Se accede directamente utilizando el nombre de la clase.
print(Carro.rueda)