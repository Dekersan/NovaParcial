from langchain.tools import tool

@tool
def sumar(numeros: str) -> str:
    """Suma dos números separados por espacio. Ejemplo: '4 7'"""
    a, b = map(int, numeros.split())
    return str(a + b)

@tool
def convertir_mayusculas(texto: str) -> str:
    """Convierte un texto a mayúsculas"""
    return texto.upper()

@tool
def contar_palabras(texto: str) -> str:
    """Cuenta cuántas palabras hay en un texto"""
    return str(len(texto.split()))