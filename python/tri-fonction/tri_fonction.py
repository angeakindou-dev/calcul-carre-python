def alphabet(str, int):
    a=1
    b=2
    c=3
    d=4
    b=5
    f=6
    g=7
    h=8
    i=9
    j=10
    k=11
    l= 12
    m= 13
    n= 14
    o= 15
    p= 16
    q = 17
    r = 18
    s = 19
    t = 20
    u = 21
    v = 22
    w = 23
    x = 24
    y = 25
    z = 26
    return(str,int)




tab=["a", "n", "g", "e"]


max = tab[0]
for i in range(1, 4):
    
     if tab[i] < max:
        tab[i]= max
        max= tab[i]

        print(alphabet(tab[i]))