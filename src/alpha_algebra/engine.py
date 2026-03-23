import sympy as sp
import numpy as np
from scipy import stats

class AlphaEngine:
    def __init__(self, variable='x'):
        self.x = sp.symbols(variable)

    # --- CALCULUS & ALGEBRA ---
    def verify_derivative(self, expression_str):
        expr = sp.sympify(expression_str)
        return sp.simplify(sp.diff(expr, self.x))

    def expand_algebra(self, expression_str):
        return sp.expand(sp.sympify(expression_str))

    # --- TRIGONOMETRY ---
    def simplify_trig(self, expression_str):
        return sp.trigsimp(sp.sympify(expression_str))

    # --- PHYSICS & QUANTUM ---
    def schrodinger_1d(self, omega_val):
        """Calculates energy levels: E = hbar * omega * (n + 1/2)"""
        n, hbar, omega = sp.symbols('n hbar omega')
        # We sympify omega_val in case it's passed as a string like 'w'
        expr = hbar * sp.sympify(omega_val) * (n + sp.S(1)/2)
        return expr

    # --- PROBABILITY & STATISTICS ---
    def analyze_stats(self, data):
        data_array = np.array(data)
        return {
            "mean": float(np.mean(data_array)),
            "std_dev": float(np.std(data_array))
        }

if __name__ == "__main__":
    engine = AlphaEngine()
    
    print(f"Trig: {engine.simplify_trig('sin(x)**2 + cos(x)**2')}")
    print(f"Algebra: {engine.expand_algebra('(x+2)**3')}")
    
    # Physics Fix: Passing 'w' as a symbol now works
    print(f"Quantum Energy: {engine.schrodinger_1d('w')}")
    
    # Stats Fix: cleaner output
    print(f"Stats: {engine.analyze_stats([10, 20, 30, 40, 50])}")
