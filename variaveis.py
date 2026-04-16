x = 5
y = "crhistyan"
print(type(x))
print(type(y))


a, b, c = "1", "2", "3"

print(a)
print(b)
print(c)

X= Y= Z = "roxo"

print(X)
print(Y)
print(Z)

cachorros = ["caramelo", "buldog", "pug"]

i, j, k = cachorros

print(i)
print(j)
print(k)

I = "oi"
J = "bem-vindo"
K = "ao meu mundo"
print(I, J, K)

l = "fofos"

def minhafunção():
    print("gatos são"+l)

minhafunção()
#variaveis globais

o = "cai"

def minhafun():
    o = "no chão"
    print("eu" + o)
    
minhafun()

print("andei e" + o)

#chave global

def minhafun():
    global w
w = " sou pobre"
minhafun()

print("eu" + w)

#
v = "cansei"

def minhafun():
    global v
v = "desisto"
minhafun()

print("ja falei que" + v)