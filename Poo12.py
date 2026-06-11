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
# Se crea una clase llamada Animal
# Esta sera la clase padre o superclase
class Animal:
    # Se define un metodo llamado sonido
    # este metodo devuelve un sonido genérico
    def sonido(self):
        # Retorna el texto "Sonido generico"
        return "Sonido generico"
# Se crea una clase llamada Perro
# Entre parentesis se indica que Perro hereda de Animal
# Perro se convierte en la clase hija o subclase
class Perro(Animal):
    # Se crea nuevamente el metodo sonido.
    # Este metodo reemplaza al metodo sonido heredado de Anima
    def sonido(self):
        # Retorna el sonido especifico del perro
        return "Guau"
# Se crea un objeto llamado mi_perro
# utilizando la clase Perro
mi_perro = Perro()
# Se ejecuta el metodo sonido() del objeto
# Como Perro tiene su propio metodo sonido()
# se ejecuta el de la clase Perro y no el de Animal
print(mi_perro.sonido())
