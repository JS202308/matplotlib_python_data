import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# weeks = ['Тиждень 1', 'Тиждень 2', 'Тиждень 3', 'Тиждень 4']

# traffic = [1500, 1600, 1700, 1800]

# sales_product_a = [300, 350, 400, 450]
# sales_product_b = [200, 250, 300, 350]
# sales_product_c = [100, 150, 200, 250]

# plt.plot(weeks, traffic, label="графік", linestyle="-", marker='o')
# plt.plot(weeks, sales_product_a, label="Продукт A", linestyle="-", marker='o')
# plt.plot(weeks, sales_product_b, label="Продукт B", linestyle="-", marker='^')
# plt.plot(weeks, sales_product_c, label="Продукт C", linestyle="-", marker='d')

# plt.title('Що тижнева активність трафіку та продажів')
# plt.xlabel('Тижні')
# plt.ylabel('Кількість')
# plt.legend()
# plt.grid(True)
# plt.show()

#Завдання 2

# x = np.linspace(0, 10, 1000)
# y = np.sin(x) * np.cos(x)
# plt.figure(figsize=(12, 6))
# plt.plot(x, y)
# plt.title('Графік функції')
# plt.xlabel('x')
# plt.ylabel('y')
# plt.tight_layout()
# plt.show()

#Завдання 3

sizes = [50, 25, 15, 10]
labels = ['Продажі', 'Інвестиції', 'Ліцензії', 'Інше']
plt.pie(sizes, labels=labels, colors = ['#FF9999', "#88861B", '#99FF99', '#FFCC99'])
plt.title("Кольори сегментів")
plt.show()