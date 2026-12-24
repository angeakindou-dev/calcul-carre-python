def carre(tab: float):
    return(tab*tab)

'''
tab=[4, 5, 6, 4]
for i in range(0, 4):


    print("le carré de", tab[i], 'est :',   carre(tab[i]))

'''



tab= []

for i in range(4):
    tab= float(input("entrer un nombre :"))
    print("le carre de", tab, "est : ", carre(tab))


 