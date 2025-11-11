from ir_calc import calcular_ir

def test_basico():
    r = calcular_ir(4000.00, 2, False)
    assert r.salario_bruto == 4000.00
