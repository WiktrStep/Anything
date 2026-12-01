from random import randint

def x1()->list:
    x = []
    for _ in range(3):
        x.append(randint(1, 10))
    return x


def x2(n:int)->list[list]:
    x = []
    for _ in range(n):
        x.append(x1())
    return x

x = x2(100000)
print(x)

def czy_to_jest_tr(a:float, b:float, c:float):
    x = [a, b, c]
    x.sort()
    a, b, c = x
    if a + b > c:
        return True
    return False

def ile_tr(lst:list[list])->int:
    ile = 0
    for el in lst:
        a, b, c = el
        if czy_to_jest_tr(a, b, c):
            ile += 1
    return ile


def czy_to_jest_tr_pr(a:float, b:float, c:float)->bool:
    x = [a, b, c]
    x.sort()
    a, b, c = x
    if a**2 + b**2 == c**2:
        return True
    return False

def ile_tr_pr(lst:list[list])->int:
    ile = 0
    for el in lst:
        a, b, c = el
        if czy_to_jest_tr_pr(a, b, c) and czy_to_jest_tr(a, b, c):
            ile += 1
    return ile

def czy_to_jest_tr_rownob(a:float, b:float, c:float)->bool:
    x = [a, b, c]
    x.sort()
    a, b, c = x
    if a == b and b == c and a == c:
        return True
    return False

def ile_tr_rownob(lst:list[list])->int:
    ile = 0
    for el in lst:
        a, b, c = el
        if czy_to_jest_tr_rownob(a, b, c) and czy_to_jest_tr(a, b, c):
            ile += 1
    return ile

def czy_to_jest_tr_rownoram(a:float, b:float, c:float)->bool:
    x = [a, b, c]
    x.sort()
    a, b, c = x
    if a==b or b==c or a==c:
        return True
    return False

def ile_tr_rownoram(lst:list[list])->int:
    ile = 0
    for el in lst:
        a, b, c = el
        if czy_to_jest_tr_rownoram(a, b, c) and czy_to_jest_tr(a, b, c):
            ile += 1
    return ile

def czy_to_jest_tr_roznobocz(a:float, b:float, c:float)->bool:
    x = [a, b, c]
    x.sort()
    a, b, c = x
    if a!=b and b!=c and a!=c:
        return True
    return False

def ile_tr_roznobocz(lst:list[list])->int:
    ile = 0
    for el in lst:
        a, b, c = el
        if czy_to_jest_tr_roznobocz(a, b, c) and czy_to_jest_tr(a, b, c):
            ile += 1
    return ile

print(x)
print("ile_tr[x]: ", ile_tr(x))
print("ile_tr_rownob[x]: ", ile_tr_rownob(x))
print("ile_tr_rownoram[x]: ", ile_tr_rownoram(x))
print("ile_tr_roznobocz[x]: ", ile_tr_roznobocz(x))
print("ile_tr_pr[x]: ", ile_tr_pr(x)) 