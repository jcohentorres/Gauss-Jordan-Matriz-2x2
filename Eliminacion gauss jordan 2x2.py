from fractions import Fraction

def rref_2x2_pasos(A):
    """Versión compacta con fracciones"""
    print("\n🔍 PROCESO DE TRANSFORMACIÓN:")
    print("=" * 40)
    
    m = [[Fraction(x) for x in fila] for fila in A]
    a, b, c, d = m[0][0], m[0][1], m[1][0], m[1][1]
    
    def mostrar(paso, descripcion):
        print(f"\n{paso}. {descripcion}")
        print(f"   [{fmt(a)}, {fmt(b)}]")
        print(f"   [{fmt(c)}, {fmt(d)}]")
    
    def fmt(x):
        return str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"
    
    paso = 1
    mostrar(0, "Matriz original")
    
    # Intercambiar si [0,0] es cero
    if a == 0 and c != 0:
        a, b, c, d = c, d, a, b
        mostrar(paso, "Intercambiar filas")
        paso += 1
    
    # Normalizar primer pivote
    if a != 0 and a != 1:
        b, a = b/a, Fraction(1)
        mostrar(paso, f"F1 ÷ {fmt(a*a.denominator)}")
        paso += 1
    
    # Eliminar [1,0]
    if a != 0 and c != 0:
        d, c = d - c*b, Fraction(0)
        mostrar(paso, f"F2 - {fmt(c*c.denominator)}×F1")
        paso += 1
    
    # Normalizar segundo pivote
    if d != 0 and d != 1:
        d = Fraction(1)
        mostrar(paso, f"F2 ÷ {fmt(d*d.denominator)}")
        paso += 1
    
    # Eliminar [0,1]
    if a != 0 and b != 0 and d != 0:
        b = Fraction(0)
        mostrar(paso, f"F1 - {fmt(b*b.denominator)}×F2")
        paso += 1
    
    return [[a, b], [c, d]]

# Ejemplo de uso
print("TRANSFORMACIÓN A FORMA ESCALONADA REDUCIDA")
print("Con fracciones exactas\n")

a = int(input("Ingrese a: "))
b = int(input("Ingrese b: "))
c = int(input("Ingrese c: "))
d = int(input("Ingrese d: "))

resultado = rref_2x2_pasos([[a, b], [c, d]])

print(f"\n✅ Resultado final: {resultado}")