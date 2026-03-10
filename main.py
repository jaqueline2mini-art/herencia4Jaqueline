from clases.herencia2.gato import Gato
from clases.herencia2.perro import Perro
from clases.herencia2.pez import Pez

def main():
    
    g= Gato("egipcio","juan", 10 ) 
    print(g)
    g.respirar()
    g.maullar()
    
    p=Perro ("doberman", "lucas", "super fuerte")
    print(p)
    p.ladrar()
    
    pz=Pez("globo","nemo", 2 )
    print(pz)
    pz.nadar()
    
    if __name__=="__main__":
        main()
    