class Layer:
    """Uno strato della rete neurale"""
    
    def __init__(self, input_size, output_size, activation='sigmoid'):
        # Inizializzazione Xavier (buona pratica)
        self.weights = np.random.randn(input_size, output_size) * np.sqrt(2.0 / input_size)
        self.biases = np.zeros((1, output_size))
        self.activation_name = activation
        
        # Inizializza le attivazioni
        self.input = None
        self.z = None  # output prima dell'attivazione
        self.output = None
        
        # Gradienti
        self.dweights = None
        self.dbiases = None
        
    def sigmoid(self, x):
        return 1 / (1 + np.exp(-x))
    
    def relu(self, x):
        return np.maximum(0, x)
    
    def derivata_relu(self, x):
        return (x > 0).astype(float)
    
    def derivata_sigmoid(self, x):
        sig = self.sigmoid(x)
        return sig * (1 - sig)
    
    def activate(self, x):
        if self.activation_name == 'sigmoid':
            return self.sigmoid(x)
        elif self.activation_name == 'relu':
            return self.relu(x)
        elif self.activation_name == 'linear':
            return x
        return x
    
    def derivata_attivazione(self, x):
        if self.activation_name == 'sigmoid':
            return self.derivata_sigmoid(x)
        elif self.activation_name == 'relu':
            return self.derivata_relu(x)
        elif self.activation_name == 'linear':
            return np.ones_like(x)
        return np.ones_like(x)
    
    def forward(self, inputs):
        """Propagazione in avanti"""
        self.input = inputs
        # Calcola la combinazione lineare
        self.z = np.dot(inputs, self.weights) + self.biases
        # Applica funzione di attivazione
        self.output = self.activate(self.z)
        return self.output
    
    def backward(self, doutput):
        """Propagazione all'indietro"""
        # Gradiente rispetto a z
        dz = doutput * self.derivata_attivazione(self.z)
        
        # Gradienti rispetto a pesi e bias
        self.dweights = np.dot(self.input.T, dz)
        self.dbiases = np.sum(dz, axis=0, keepdims=True)
        
        # Gradiente da passare allo strato precedente
        dinput = np.dot(dz, self.weights.T)
        
        return dinput
