import numpy as np

# Dados
x = np.array([[0], [1], [2], [3], [4], [5]], dtype=float)
y = np.array([[0], [1], [4], [9], [16], [25]], dtype=float)

# 🔥 normalização (MUITO importante)
x = x / 4.0
y = y / 16.0

# Rede (igual ideia, só mais estável)
w1 = np.random.randn(1, 16) * 0.1
b1 = np.zeros((1, 16))

w2 = np.random.randn(16, 1) * 0.1
b2 = np.zeros((1, 1))

taxa = 0.01

def relu(z):
    return np.maximum(0, z)

def relu_derivada(z):
    return (z > 0).astype(float)

for epoca in range(80000):

    # forward
    z1 = x @ w1 + b1
    a1 = relu(z1)

    z2 = a1 @ w2 + b2
    previsao = z2

    # erro
    erro = previsao - y
    loss = np.mean(erro ** 2)

    # backprop
    d_previsao = 2 * erro / len(x)

    dw2 = a1.T @ d_previsao
    db2 = np.sum(d_previsao, axis=0, keepdims=True)

    da1 = d_previsao @ w2.T
    dz1 = da1 * relu_derivada(z1)

    dw1 = x.T @ dz1
    db1 = np.sum(dz1, axis=0, keepdims=True)

    # atualização
    w1 -= taxa * dw1
    b1 -= taxa * db1
    w2 -= taxa * dw2
    b2 -= taxa * db2

    if epoca % 5000 == 0:
        print(f"Época {epoca} | Loss: {loss:.6f}")

print("\nTeste:")

for valor in [5, 6, 7]:
    entrada = np.array([[valor / 4.0]])

    camada = relu(entrada @ w1 + b1)
    resultado = camada @ w2 + b2

    # 🔥 volta escala original
    resultado = resultado * 16

    print(f"{valor}² ≈ {resultado[0][0]:.2f}")