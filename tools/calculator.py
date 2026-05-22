# tools/calculator.py

import ast
import operator as op


# =====================================================
# OPERATIONS AUTORISÉES (plus safe que eval brut)
# =====================================================

ALLOWED_OPERATORS = {
    ast.Add: op.add,
    ast.Sub: op.sub,
    ast.Mult: op.mul,
    ast.Div: op.truediv,
    ast.Pow: op.pow,
    ast.Mod: op.mod,
    ast.USub: op.neg,
}


# =====================================================
# EVALUATION SÉCURISÉE
# =====================================================

def safe_eval(node):
    """
    Évalue une expression mathématique de manière sécurisée
    (évite injection via eval)
    """

    if isinstance(node, ast.Constant):  # ex: 2, 5
        return node.value

    elif isinstance(node, ast.BinOp):  # ex: 2 + 3
        left = safe_eval(node.left)
        right = safe_eval(node.right)
        return ALLOWED_OPERATORS[type(node.op)](left, right)

    elif isinstance(node, ast.UnaryOp):  # ex: -5
        operand = safe_eval(node.operand)
        return ALLOWED_OPERATORS[type(node.op)](operand)

    else:
        raise ValueError("Expression non autorisée")


# =====================================================
# ENTRYPOINT
# =====================================================

def calculate(expression: str) -> str:
    """
    Calcule une expression mathématique en toute sécurité
    """

    try:
        if not expression or not expression.strip():
            return "Erreur : expression vide"

        # parse en AST
        tree = ast.parse(expression, mode="eval")

        result = safe_eval(tree.body)

        return str(result)

    except ZeroDivisionError:
        return "Erreur : division par zéro"

    except Exception as e:
        return f"Erreur calcul : {e}"