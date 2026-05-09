# Parte 1: Importar librerías
import numpy as np
import matplotlib.pyplot as plt
import cv2

# Imagen 1
img_L1 = cv2.imread('lab5/img_L1.jpg', 0)

# Imagen 2
img_M2 = cv2.imread('lab5/img_M2.jpg', 0)

# Mostrar imágenes
plt.figure(figsize=(10,5))

plt.subplot(1,2,1)
plt.imshow(img_L1, cmap='gray')
plt.title("Imagen L1")
plt.axis("off")

plt.subplot(1,2,2)
plt.imshow(img_M2, cmap='gray')
plt.title("Imagen M2")
plt.axis("off")

plt.show()

# PARTE 3: Obtener estadísticas básicas

media_L1 = np.mean(img_L1)
maximo_L1 = np.max(img_L1)
minimo_L1 = np.min(img_L1)
print("===== ESTADÍSTICAS IMG_L1 =====")
print("Media:", media_L1)
print("Valor máximo:", maximo_L1)
print("Valor mínimo:", minimo_L1)

# Estadísticas Imagen M2
media_M2 = np.mean(img_M2)
maximo_M2 = np.max(img_M2)
minimo_M2 = np.min(img_M2)

print("\n===== ESTADÍSTICAS IMG_M2 =====")
print("Media:", media_M2)
print("Valor máximo:", maximo_M2)
print("Valor mínimo:", minimo_M2)

# PARTE 4: Visualizar distribución con gráfico

valores_L1 = [media_L1, maximo_L1, minimo_L1]
etiquetas = ['Media', 'Máximo', 'Mínimo']
valores_M2 = [media_M2, maximo_M2, minimo_M2]
plt.figure(figsize=(10,5))
plt.subplot(1,2,1)
plt.bar(etiquetas, valores_L1)
plt.title("Estadísticas de img_L1")
plt.subplot(1,2,2)
plt.bar(etiquetas, valores_M2)
plt.title("Estadísticas de img_M2")
plt.show()