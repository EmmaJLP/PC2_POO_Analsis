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
# fundamentos de POO en python
# se crea una clase llamada carro
class Carro:
    # se crea el constructor de la clase
    # se ejecuta automaticamente al crear un objeto
    def __init__(self, marca, modelo):
        # se crea el atributo marca
        # y se guarda el valor recibido en el parametro marca
        self.marca = marca
        # se crea el atributo modelo
        # y se guarda el valor recibido en el parametro modelo
        self.modelo = modelo
# se crea un objeto llamado mi_carro
# la marca sera "toyota" con el modelo "corrolla"
mi_carro = Carro("🐳 toyota", "🦈 corolla")

# se imprime marca del objeto mi_carro
print(mi_carro.marca)
