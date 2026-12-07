import numpy as np
import matplotlib.pyplot as plt

cidades = []

print('\nSelect the city to show the graph:')
print('\n1.Moscow')
print('\n2.Kaliningrad')
print('\n3.Petersburg')
print('\n4.Krasnodar')
print('\n5.Ekaterinburg')
while True:
    try:
        city_choosen = int(input('\n Enter the number of the city: '))
        if city_choosen < 1 or city_choosen > 5:
            raise ValueError('Invalid number, please enter a number between 1 and 5.')
        break
    except ValueError as e:
        print(e)

dado = np.loadtxt('apples_sellers/apples_ts.csv', delimiter=',', usecols=np.arange(1,88,1))

dado_transposto = dado.T

datas = np.arange(1, 88,1)
precos = dado_transposto[:, 1:6]

Moscow = precos[:,0]
Kaliningrad = precos[:,1]
Petersburg = precos[:,2]
Krasnodar = precos[:,3]
Ekaterinburg = precos[:,4]

def grafico(name, valor_y):
    plt.title(f'{name} Prices')
    X = datas
    Y = valor_y
    n = np.size(valor_y)

    a = (n*np.sum(X*Y) - np.sum(X)*np.sum(Y))/(n*np.sum(X**2)- np.sum(X)**2)
    b = np.mean(Y) - a*np.mean(X)
    y = a*X + b

    plt.plot(datas, valor_y)
    plt.plot(X, y)
    plt.grid()
    plt.tight_layout()
    plt.show()   

try:
    if city_choosen == 1:
         grafico('Moscow', Moscow)
    elif city_choosen == 2:
        grafico('Kaliningrad', Kaliningrad)
    elif city_choosen == 3:
        grafico('Petersburg', Petersburg)
    elif city_choosen == 4:
        grafico('Krasnodar', Krasnodar)
    elif city_choosen == 5:
        grafico('Ekaterinburg', Ekaterinburg)
finally:
    print('Thank you! The graph was opened in a new window.')