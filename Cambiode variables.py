a=int(input("Valor de A "))
b=int(input("Valor de B "))
c=int(input("Valor de C "))
aux=0
aux=b
b=a
a=c
c=aux
print("Valor A= ",a)
print("Valor B= ",b)
print("Valor C= ",c)

def camb_variable(a, b, c):
    """
    Intercambia los valores de tres variables y muestra el resultado.

    Realiza los siguientes cambios:
        - b toma el valor de a
        - a toma el valor de c
        - c toma el valor de b (original)

    Args:
        a: Primer valor.
        b: Segundo valor.
        c: Tercer valor.

    Returns:
        None: Esta función solo imprime los resultados, no devuelve valores.
    """
    aux = b
    b = a
    a = c
    c = aux
    print("Valor A= ", a)
    print("Valor B= ", b)
    print("Valor C= ", c)