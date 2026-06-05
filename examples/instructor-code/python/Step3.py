class NeuralNetwork:
    """Rete neurale completa con backpropagation"""
    
    def __init__(self, layer_sizes, activations=None):
        """
        layer_sizes: lista con numero neuroni per strato
        es: [2, 4, 1] -> 2 input, 4 nascosti, 1 output
        """
        self.layers = []
        
        if activations is None:
            # Default: sigmoid per tutti tranne l'ultimo
            activations = ['relu'] * (len(layer_sizes)-2) + ['sigmoid']
        
        # Crea gli strati
        for i in range(len(layer_sizes) - 1):
            layer = Layer(layer_sizes[i], layer_sizes[i+1], activations[i])
            self.layers.append(layer)
    
    def forward(self, X):
        """Propagazione in avanti attraverso tutti gli strati"""
        output = X
        for layer in self.layers:
            output = layer.forward(output)
        return output
    
    def backward(self, y_true, y_pred):
        """Propagazione all'indietro"""
        # Gradiente iniziale (derivata MSE)
        m = y_true.shape[0]
        dloss = 2 * (y_pred - y_true) / m
        
        # Backprop attraverso gli strati in ordine inverso
        for layer in reversed(self.layers):
            dloss = layer.backward(dloss)
    
    def update(self, learning_rate):
        """Aggiorna i pesi usando i gradienti calcolati"""
        for layer in self.layers:
            layer.weights -= learning_rate * layer.dweights
            layer.biases -= learning_rate * layer.dbiases
    
    def train(self, X, y, epoche=1000, learning_rate=0.1, verbose=True):
        """Allenamento della rete"""
        history = {'loss': [], 'accuracy': []}
        
        for epoca in range(epoche):
            # Forward pass
            y_pred = self.forward(X)
            
            # Calcola loss (MSE)
            loss = np.mean((y_pred - y) ** 2)
            
            # Backward pass
            self.backward(y, y_pred)
            
            # Update weights
            self.update(learning_rate)
            
            # Stampa progressi
            if verbose and epoca % (epoche//10) == 0:
                # Per problemi di classificazione binaria
                predictions = (y_pred > 0.5).astype(int)
                accuracy = np.mean(predictions == y)
                
                print(f"Epoca {epoca}: Loss = {loss:.4f}, Accuracy = {accuracy:.4f}")
                
                history['loss'].append(loss)
                history['accuracy'].append(accuracy)
        
        return history

# Esempio: Risolviamo il problema XOR (non linearmente separabile)
if __name__ == "__main__":
    # Dataset XOR
    X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
    y = np.array([[0], [1], [1], [0]])  # XOR
    
    # Crea rete: 2 input, 4 neuroni nascosti, 1 output
    nn = NeuralNetwork([2, 4, 1], activations=['relu', 'sigmoid'])
    
    # Addestra la rete
    print("Allenamento rete neurale per problema XOR:")
    history = nn.train(X, y, epoche=5000, learning_rate=0.5)
    
    # Test
    print("\nRisultati finali:")
    predictions = nn.forward(X)
    for i in range(len(X)):
        print(f"Input: {X[i]}, Output: {predictions[i][0]:.4f}, Atteso: {y[i][0]}")
