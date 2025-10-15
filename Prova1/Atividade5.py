import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(0, 2 * np.pi, 400)

sin_t = np.sin(t)
cos_t = np.cos(t)

plt.figure(figsize=(8, 5))
plt.plot(t, sin_t, label='sen(t)', color='blue')
plt.plot(t, cos_t, label='cos(t)', color='red')

plt.xlabel('t (radianos)')
plt.ylabel('Valor da Função')
plt.title('Funções Seno e Cosseno')
plt.legend(loc='upper right')

plt.grid(True)
plt.show()
