import pdb
#
import sys, os
sys.path.append(os.path.join('..', '..', 'smslat'))

import numpy as np
import matplotlib.pyplot as plt

from nn.neural_network import NeuralNetwork

def dimostrazione_rete_neurale_xor():
    """
    Dimostra come una rete neurale con strati nascosti
    può risolvere il problema XOR
    """
    print("\n" + "=" * 70)
    print("DIMOSTRAZIONE 3: RETE NEURALE PER XOR")
    print("=" * 70)

    # Dataset XOR
    X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
    y = np.array([[0], [1], [1], [0]])
    act0 = 'tanh'
    act1 = 'sigmoid'
    layer_sz = [2, 4, 1]

    print(f"\nCreazione rete neurale {layer_sz}:")
    print(f"  • {layer_sz[0]} neuroni input")
    print(f"  • {layer_sz[1]} neuroni strato nascosto ({act0})")
    print(f"  • {layer_sz[2]} neurone output ({act1})")

    # Creazione rete
#   nn = NeuralNetwork(
#       layer_sizes=[2, 4, 1],
#       activations=['relu', 'sigmoid'],
#       learning_rate=0.5
#   )
#   nn = NeuralNetwork(
#       layer_sizes=[2, 4, 1],
#       activations=['leaky_relu', 'sigmoid'],  # or ['leaky_relu', 'sigmoid']
#       learning_rate=0.1  # Reduced from 0.5
#   )
    nn = NeuralNetwork(
        layer_sizes=layer_sz,
        activations=[act0, act1],  # tanh works better than relu/leaky_relu for XOR
        learning_rate=0.5  # Can use higher LR with tanh
    )


    print("\nArchitettura della rete:")
    for i, layer in enumerate(nn.layers):
        print(f"  Strato {i}: {layer}")

    # Allenamento
    print("\n" + "-" * 50)
    print("ALLENAMENTO IN CORSO...")
    print("-" * 50)

    # Use BCE loss for binary classification
    # history = nn.train(X, y, epochs=5000, loss_type='bce', verbose=True)
    history = nn.train(X, y, epochs=5000, loss_type='bce', verbose=True)

    # Risultati finali
    print("\n" + "-" * 50)
    print("RISULTATI FINALI:")
    print("-" * 50)

    for i in range(len(X)):
        # Pass the single example as a batch of 1
        output = nn.forward(X[i].reshape(1, -1))
        predizione = nn.predict(X[i].reshape(1, -1))
        print(f"  Input {X[i]} → Output: {output[0][0]:.4f}, "
              f"Predizione: {int(predizione[0][0])} (atteso: {y[i][0]})")

    # Visualizzazione pesi
    print("\nVisualizzazione pesi degli strati...")
    nn.visualize_layers()

    return nn, history

if __name__ == "__main__":

    # 4. Rete neurale per XOR
    nn_xor, history = dimostrazione_rete_neurale_xor()
