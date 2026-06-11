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
# Se crea una clase llamada Perro
class Perro:
    # Metodo sonido
    # Devuelve el sonido caracteristico del perro
    def sonido(self):
        # retorna la palabra Guau
        return "Guau"
# Se crea una clase llamada Gato
class Gato:
    # mttodo sonido
    # tiene el mismo nombre que el metodo de la clase Perro
    def sonido(self):
        # Retorna la palabra Miau
        return "Miau"
# Se crea una lista llamada animale
# Dentro de la lista se almacenan objetos de diferentes clases
animales = [Perro(), Gato()]
# Se recorre cada objeto almacenado en la lista
for animal in animales:

    # Se ejecuta el metodo sonido() de cada objeto
    # Dependiendo del objeto, el resultado sera diferente
    print(animal.sonido())