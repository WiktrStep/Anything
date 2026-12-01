import math
math.pi

def bryly()->None:
    while True:
        print("a ----- pp bryl")
        print("b ----- obj bryl")
        print("c ----- Exsit")
        inp = input().lower().strip()
        if inp == "a":
            jakie_pp()
        elif inp == "b":
            jakie_obj()
        elif inp == "c":
            print("Exsit")
            break


# ---------------------------------------------------


def pp_szeszcianu(a:float)->float:
    return 6*a**2

def pp_prostopadloscianu(a:float, b:float, c:float)->float:
    return 2*a*b + 2*a*c + 2*b*c

def pp_graniastoslupa(Pp:float, Pb:float)->float:
    return 2*Pp + Pb

def pp_ostroslupa(Pp:float, h:float)->float:
    return Pp + h

def pp_walca(r:float, h:float)->float:
    return 2*math.pi*r**2 + 2*math.pi*r*h

def pp_stozka(r:float, l:float)->float:
    return math.pi*r**2 + math.pi*r*l

def pp_kuli(r:float)->float:
    return 4*math.pi*r**2



def legenda_pp()->None:
    print("a -- pp_szeszcianu")
    print("b -- pp_prostopadloscianu")
    print("c -- pp_graniastoslupa")
    print("d -- pp_ostroslupa")
    print("e -- pp_walca")
    print('f -- pp_stozka')
    print("g -- pp_kuli")
    
    print("m -- Exsit")


def jakie_pp()->None:
    while True: 
        legenda_pp()
        inp = input().lower().strip()
        if inp == "m":
            print("Exsit")
            break
        elif inp == "a":
            a = float(input(" a = ")) 
            print(f"pp szescianu = {pp_szeszcianu(a)}")
        elif inp == "b":
            a = float(input(" a ="))
            b = float(input(" b ="))
            c = float(input(" c ="))
            print(f"pp prostopadloscianu {a} {b} {c} = {pp_prostopadloscianu(a, b, c)}")
        elif inp == "c":
            Pp = float(input(" Pp ="))
            Pb = float(input(" Pb ="))
            print(f"pp graniastoslupa {Pp} {Pb} = {pp_graniastoslupa(Pp, Pb)}")
        elif inp == "d":
            Pp = float(input(" Pp ="))
            h = float(input(" h ="))
            print(f"pp ostroslupa {Pp} {h} = {pp_ostroslupa(Pp, h)}")
        elif inp == "e":
            r = float(input(" r ="))
            h = float(input(" h ="))
            print(f"pp walca {r} {h} = {pp_walca(r, h)}")
        elif inp == "f":
            r = float(input(" r ="))
            l = float(input(" l ="))
            print(f"pp stozka {r} {l} = {pp_stozka(r, l)}")
        elif inp == "g":
            r = float(input(" r ="))
            print(f"pp kuli {r} = {pp_kuli(r)}")





# ------------------------------------------------------------
def obj_szeszcianu(a:float)->float:
    return a**3

def obj_prostopadloscianu(a:float, b:float, c:float)->float:
    return a*b*c

def obj_graniastoslupa(Pp:float, h:float)->float:
    return Pp*h

def obj_ostroslupa(Pp:float, h:float)->float:
    return Pp*h/3

def obj_walca(r:float, h:float)->float:
    return math.pi*r**2*h

def obj_stozka(r:float, h:float)->float:
    return math.pi*r**2*h/3

def obj_kuli(r:float)->float:
    return 4/3*math.pi*r**3




def legenda_obj()->None:
    print("a -- obj_szeszcianu")
    print("b -- obj_prostopadloscianu")
    print("c -- obj_graniastoslupa")
    print("d -- obj_ostroslupa")
    print("e -- obj_walca")
    print('f -- obj_stozka')
    print("g -- obj_kuli")
    
    print("m -- Exsit")




def jakie_obj()->None:
    while True: 
        legenda_obj()
        inp = input().lower().strip()
        if inp == "m":
            print("Exsit")
            break
        elif inp == "a":
            a = float(input(" a = ")) 
            print(f"obj szescianu = {obj_szeszcianu(a)}")
        elif inp == "b":
            a = float(input(" a ="))
            b = float(input(" b ="))
            c = float(input(" c ="))
            print(f"obj prostopadloscianu {a} {b} {c} = {obj_prostopadloscianu(a, b, c)}")
        elif inp == "c":
            Pp = float(input(" Pp ="))
            h = float(input(" h ="))
            print(f"obj graniastoslupa {Pp} {h} = {obj_graniastoslupa(Pp, h)}")
        elif inp == "d":
            Pp = float(input(" Pp ="))
            h = float(input(" h ="))
            print(f"obj ostroslupa {Pp} {h} = {obj_ostroslupa(Pp, h)}")
        elif inp == "e":
            r = float(input(" r ="))
            h = float(input(" h ="))
            print(f"obj walca {r} {h} = {obj_walca(r, h)}")
        elif inp == "f":
            r = float(input(" r ="))
            h = float(input(" h ="))
            print(f"obj stozka {r} {h} = {obj_stozka(r, h)}")
        elif inp == "g":
            r = float(input(" r ="))
            print(f"obj kuli {r} = {obj_kuli(r)}")



# -------------------------------------------------------------


bryly()