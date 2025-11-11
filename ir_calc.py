from dataclasses import dataclass
from typing import Optional, Tuple

DEPENDENT_DEDUCTION = 189.59
SIMPLIFIED_DEDUCTION = 528.00

@dataclass
class IRResult:
    salario_bruto: float
    dependentes: int
    desconto_dependentes: float
    salario_base: float
    aliquota: Optional[float]
    parcela_deduzir: float
    imposto_bruto: float
    imposto_liquido: float
    salario_liquido: float
    aliquota_efetiva: Optional[float]

IR_TABLE = [
    (0.00, 1903.98, 0.0, 0.0),
    (1903.99, 2826.65, 0.075, 142.80),
    (2826.66, 3751.05, 0.15, 354.80),
    (3751.06, 4664.68, 0.225, 636.13),
    (4664.69, float('inf'), 0.275, 869.36),
]

def find_bracket(salario_base: float) -> Tuple[Optional[float], float]:
    for low, high, aliquota, parcela in IR_TABLE:
        if low <= salario_base <= high:
            return (aliquota if aliquota > 0 else None, parcela)
    return (None, 0.0)

def calcular_ir(salario_bruto: float, dependentes: int, usar_desconto_simplificado: bool = False) -> IRResult:
    desconto_dependentes = DEPENDENT_DEDUCTION * dependentes
    desconto_aplicado = desconto_dependentes
    if usar_desconto_simplificado:
        if SIMPLIFIED_DEDUCTION > desconto_dependentes:
            desconto_aplicado = SIMPLIFIED_DEDUCTION

    salario_base = max(0.0, salario_bruto - desconto_aplicado)
    aliquota, parcela_deduzir = find_bracket(salario_base)

    if aliquota is None:
        imposto_bruto = 0.0
        imposto_liquido = 0.0
        aliquota_efetiva = None
    else:
        imposto_bruto = salario_base * aliquota
        imposto_liquido = max(0.0, imposto_bruto - parcela_deduzir)
        aliquota_efetiva = imposto_liquido / salario_bruto if salario_bruto > 0 else None

    salario_liquido = salario_bruto - imposto_liquido

    return IRResult(
        salario_bruto=round(salario_bruto, 2),
        dependentes=dependentes,
        desconto_dependentes=round(desconto_dependentes, 2),
        salario_base=round(salario_base, 2),
        aliquota=round(aliquota * 100, 2) if aliquota is not None else None,
        parcela_deduzir=round(parcela_deduzir, 2),
        imposto_bruto=round(imposto_bruto, 2),
        imposto_liquido=round(imposto_liquido, 2),
        salario_liquido=round(salario_liquido, 2),
        aliquota_efetiva=round(aliquota_efetiva * 100, 2) if aliquota_efetiva is not None else None,
    )

if __name__ == '__main__':
    r = calcular_ir(4000, 2)
    print(r)
