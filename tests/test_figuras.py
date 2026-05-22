import math
from figuras.circulo import Circulo
from figuras.rectangulo import Rectangulo
from figuras.triangulo import Triangulo

def test_area_rectangulo():
    r = Rectangulo(4, 5)
    assert r.area() == 20

def test_perimetro_rectangulo():
    r = Rectangulo(4, 5)
    assert r.perimetro() == 18

def test_area_triangulo():
    t = Triangulo(6, 4, 3, 4, 5)
    assert t.area() == 12

def test_perimetro_triangulo():
    t = Triangulo(6, 4, 3, 4, 5)
    assert t.perimetro() == 12

def test_circulo():
    c = Circulo(2)

    assert round(c.area(), 2) == round(math.pi * 4, 2)
    assert round(c.perimetro(), 2) == round(2 * math.pi * 2, 2)