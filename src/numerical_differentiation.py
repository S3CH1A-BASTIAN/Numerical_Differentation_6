'''
Modulo: numerical_differentiation.py
Implementazione di metodi di differenziazione numerica

Autori: Sebastiano Lamantia, Cristian Volpe, Simone Masoero
Corso: Algoritmi Numerici I1B (2025-2026)
'''

import numpy as np

def forward_difference(f, x, h):
    # Formula a 2 punti in avanti - O(h)
    return (f(x + h) - f(x)) / h

def centered_difference(f, x, h):
    # Formula a 3 punti centrata - O(h²)
    return (f(x + h) - f(x - h)) / (2.0 * h)

def richardson_extrapolation(f, x, h, base_method=centered_difference, order=2):
    # strapolazione di Richardson - O(h⁴) se base_method è O(h²)
    F_h = base_method(f, x, h)
    F_h2 = base_method(f, x, h / 2.0)
    power_of_2 = 2 ** order
    return (power_of_2 * F_h2 - F_h) / (power_of_2 - 1)

def five_point_centered(f, x, h):
    # Formula a 5 punti centrata - O(h⁴)
    return (f(x - h) - 8*f(x - h/2) + 8*f(x + h/2) - f(x + h)) / (6.0 * h)

def optimal_h(f, x, epsilon_mach=np.finfo(float).eps, derivative_order=3):
    # Stima h ottimale per minimizzare l'errore totale. Per metodi O(h²): h_opt ≈ (3*epsilon_mach / |f"''(x)|)^(1/3)

    # Stima rozza della derivata terza
    h_test = 0.01
    f3_approx = abs((f(x + 2*h_test) - 2*f(x + h_test) + 2*f(x - h_test) - f(x - 2*h_test)) / (2*h_test**3))

    if f3_approx < epsilon_mach:
        f3_approx = 1.0  # Default conservativo

    return (3 * epsilon_mach / f3_approx) ** (1.0 / 3.0)
