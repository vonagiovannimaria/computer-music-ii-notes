import numpy as np
import matplotlib.pyplot as plt

class Perceptron:
    """Il neurone più semplice: il perceptron"""
    
    def __init__(self, input_size, learning_rate=0.01):
        # Inizializza i pesi casualmente (piccoli valori)
        self.weights = np.random.randn(input_size) * 0.01
        self.bias = np.random.randn() * 0.01
        self.learning_rate = learning_rate
    
    def sigmoid(self, x):
        """Funzione di attivazione sigmoide"""
        return 1 / (1 + np.exp(-x))
    
    def derivata_sigmoid(self, x):
        """Derivata della sigmoide (per il training)"""
        sig = self.sigmoid(x)
        return sig * (1 - sig)
    
    def forward(self, inputs):
        """Propagazione in avanti"""
        # Somma pesata degli input + bias
        z = np.dot(inputs, self.weights) + self.bias
        # Applica funzione di attivazione
        return self.sigmoid(z), z
    
    def train(self, inputs, target):
        """Addestra il perceptron su un singolo esempio"""
        # Forward pass
        output, z = self.forward(inputs)
        
        # Calcola l'errore
        error = output - target
        
        # Calcola i gradienti
        dloss_doutput = 2 * error  # Derivata MSE
        doutput_dz = self.derivata_sigmoid(z)
        dz_dw = inputs
        
        # Chain rule per i gradienti
        grad_weights = dloss_doutput * doutput_dz * dz_dw
        grad_bias = dloss_doutput * doutput_dz
        
        # Aggiorna pesi e bias
        self.weights -= self.learning_rate * grad_weights
        self.bias -= self.learning_rate * grad_bias
        
        return error

# Esempio di uso del perceptron
if __name__ == "__main__":
    # Creiamo un perceptron per risolvere il problema AND
    perceptron = Perceptron(input_size=2, learning_rate=0.1)
    
    # Dati di training (AND logico)
    X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
    y = np.array([0, 0, 0, 1])
    
    # Training
    epoche = 1000
    errori = []
    
    for epoca in range(epoche):
        errore_epoca = 0
        for i in range(len(X)):
            errore = perceptron.train(X[i], y[i])
            errore_epoca += errore**2
        errori.append(errore_epoca / len(X))
        
        if epoca % 200 == 0:
            print(f"Epoca {epoca}, Errore: {errore_epoca/len(X):.4f}")
    
    # Test
    print("\nRisultati dopo il training:")
    for i in range(len(X)):
        output, _ = perceptron.forward(X[i])
        print(f"Input: {X[i]}, Output: {output[0]:.4f}, Atteso: {y[i]}")
