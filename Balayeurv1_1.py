import os 
import datetime
import shutil

class Balayeur:
    def __init__(self):
        
        self.ext = {"pas_extensions_trouvee" : []}
        self.liste_de_files = os.listdir()
        self.proposed = False
        self.proposed_apli = False
        
    def trie(self):
        for fichiers in self.liste_de_files:
            
            if "." in fichiers:
                
                d = int()
                for i in fichiers[::-1]:
                    if i == ".":
                        d = -fichiers[::-1].index(i)
                        break
                    
                extension = fichiers[d-1::]
                
                if extension not in self.ext:
                    self.ext[extension] = [fichiers[:d-1:]]
                else :
                    self.ext[extension].append(fichiers[:d-1:])
            else:
                
                self.ext["pas_extensions_trouvee"].append(fichiers)

    def ecriture_de_proposition(self):
        prop = ""
        
        if len(self.ext["pas_extensions_trouvee"]) > 0:
            prop += f"Pas d'extensions trouvée pour : "
            for qlq in self.ext["pas_extensions_trouvee"]:
                prop += f"'{qlq}' "
            
        for i in self.ext.keys():
            if len(self.ext[i]) != 0 and i != "pas_extensions_trouvee":
                prop += f"\n\nOn mettra dans le fichier intitulé '{i}' : \n- {"\n- ".join(self.ext[i])}"
        
        return prop
                
    def propose(self):
        try:
            al = self.ecriture_de_proposition()
            with open(f"Proposition_du_{datetime.datetime.now().date()}.txt", "w", encoding="utf-8") as doc:
                doc.write(al) 
        except Exception as ey:
            print(ey)
            
        self.proposed = True
        return al
        
    def fait_la_propo(self):
        if self.proposed == True:
            try:
                for i in self.ext.keys():
                    try:
                        os.mkdir(i)
                    except Exception as eee:
                        print(f"Problème : {eee}")
                        pass
                for i in self.ext.keys():
                    for _ in self.ext[i]:
                        try:
                            a = os.getcwd()
                            shutil.move(f"{a}/{_}{i}", f"{a}/{i}")
                        except Exception as y:
                            print(f"Problème : {y}")
                            
                self.proposed_apli = True   
            except FileExistsError:
                pass
        else:
            print("Pas de prosotion")  
            
    def defait_la_propo(self):
        if self.proposed_apli:
            try:
                for i in self.ext.keys():
                    for _ in self.ext[i]:
                        try:
                            shutil.move(f"{os.getcwd()}/{i}/{_}{i}", f"{os.getcwd()}/{i}")
                        except Exception as y:
                            print(f"Problème : {y}")
            except Exception as uy:
                print(f"Problème : {uy}")
            
            for i in self.ext.keys():
                try:
                    os.rmdir(i)
                except Exception as eee:
                    print(f"Problème : {eee}")
                    pass  

    
    
if __name__ == "__main__":
    Arer = Balayeur()
    Arer.trie()
    print(Arer.ext)
    Arer.propose()

