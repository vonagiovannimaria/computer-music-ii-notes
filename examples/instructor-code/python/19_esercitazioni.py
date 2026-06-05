import pdb
#
import sys, os
sys.path.append(os.path.join('..', '..', 'smslat'))

import numpy as np
import matplotlib.pyplot as plt

from nn.neural_network import NeuralNetwork

def esercitazioni():
    """
    Suggerisce esercizi pratici per gli studenti
    """
    print("\n" + "=" * 70)
    print("ESERCIZI PRATICI PER STUDENTI")
    print("=" * 70)
    
    esercizi = [
        {
            "titolo": "Esercizio 1: Modifica Learning Rate",
            "descrizione": "Prova diversi learning rate (0.01, 0.1, 0.5, 1.0) e osserva come cambia la convergenza.",
            "domande": [
                "Cosa succede con learning rate troppo alto?",
                "E con learning rate troppo basso?",
                "Qual è il miglior valore per il problema XOR?"
            ]
        },
        {
            "titolo": "Esercizio 2: Cambia Architettura",
            "descrizione": "Sperimenta con diverse architetture di rete:",
            "esempi": [
                "nn = NeuralNetwork([2, 2, 1])  # Meno neuroni nascosti",
                "nn = NeuralNetwork([2, 8, 1])  # Più neuroni nascosti",
                "nn = NeuralNetwork([2, 4, 4, 1])  # Più strati"
            ],
            "domande": [
                "L'architettura più complessa è sempre migliore?",
                "Cosa succede se usi troppi pochi neuroni?"
            ]
        },
        {
            "titolo": "Esercizio 3: Prova altre Funzioni di Attivazione",
            "descrizione": "Sostituisci ReLU con tanh o altre funzioni:",
            "codice": "activations=['tanh', 'sigmoid']  # o ['relu', 'linear']",
            "domande": [
                "Quale combinazione funziona meglio per XOR?",
                "Perché non usare solo funzioni lineari?"
            ]
        },
        {
            "titolo": "Esercizio 4: Implementa nuova Funzione Loss",
            "descrizione": "Implementa la Binary Cross-Entropy invece di MSE:",
            "formula": "BCE = -[y·log(ŷ) + (1-y)·log(1-ŷ)]",
            "suggerimenti": [
                "Modifica i metodi mse_loss e mse_loss_derivative",
                "Attenzione ai logaritmi di zero!"
            ]
        },
        {
            "titolo": "Esercizio 5: Aggiungi Momentum",
            "descrizione": "Implementa la discesa del gradiente con momentum:",
            "formula": "v = β·v + (1-β)·∇w\nw = w - α·v",
            "parametri": "β (beta) controlla la memoria del momentum (es. 0.9)"
        }
    ]
    
    for i, esercizio in enumerate(esercizi, 1):
        print(f"\n{i}. {esercizio['titolo']}")
        print("   " + "-" * (len(esercizio['titolo']) + 2))
        print(f"   📝 {esercizio['descrizione']}")
        
        if 'esempi' in esercizio:
            print("\n   Esempi di codice:")
            for esempio in esercizio['esempi']:
                print(f"     {esempio}")
        
        if 'formula' in esercizio:
            print(f"\n   📊 Formula: {esercizio['formula']}")
        
        if 'suggerimenti' in esercizio:
            print("\n   💡 Suggerimenti:")
            for suggerimento in esercizio['suggerimenti']:
                print(f"     • {suggerimento}")
        
        if 'domande' in esercizio:
            print("\n   ❓ Domande da porsi:")
            for domanda in esercizio['domande']:
                print(f"     • {domanda}")
    
    print("\n" + "=" * 70)
    print("BUON LAVORO! 🚀")
    print("=" * 70)

if __name__ == "__main__":

    # 6. Esercizi per studenti
    esercitazioni()
