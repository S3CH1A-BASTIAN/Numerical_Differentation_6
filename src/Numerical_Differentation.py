from math import *

# --- METODI NUMERICI PURI ---

def diff_avanti_due_punti(f, x, h):
    """Formula delle differenze in avanti (Primo Ordine)"""
    return (f(x + h) - f(x)) / h

def diff_centrata_tre_punti(f, x, h):
    """Formula delle differenze centrate (Secondo Ordine)"""
    return (f(x + h) - f(x - h)) / (2.0 * h)

def estrapolazione_richardson(f_approx, f, x, h, n=2):
    """Estrapolazione di Richardson"""
    f_h = f_approx(f, x, h)
    f_h_mezzi = f_approx(f, x, h / 2.0)
    potenza_2 = 2 ** n
    return (potenza_2 * f_h_mezzi - f_h) / (potenza_2 - 1)

# --- PROGRAMMA PRINCIPALE ---

if __name__ == '__main__':
    # 1. Input della funzione con correzione automatica di ^ in **
    stringa_funzione = input("Inserisci la funzione f(x) (es. 1/x^2): ")
    stringa_funzione = stringa_funzione.replace('^', '**')

    f = lambda x: eval(stringa_funzione)

    # 2. Input liberi senza blocchi
    punto_x = float(input("Inserisci il punto x: "))
    passo_h = float(input("Inserisci il passo h: "))

    # 3. Esecuzione diretta dei calcoli
    risultato_avanti = diff_avanti_due_punti(f, punto_x, passo_h)
    risultato_centrata = diff_centrata_tre_punti(f, punto_x, passo_h)
    risultato_richardson = estrapolazione_richardson(diff_centrata_tre_punti, f, punto_x, passo_h)

    # 4. Output dei risultati
    print("\n--- RISULTATI ---")
    print(f"Differenza in avanti (2 punti): {risultato_avanti}")
    print(f"Differenza centrata (3 punti):  {risultato_centrata}")
    print(f"Estrapolazione Richardson:      {risultato_richardson}")