class Employee:
    def __init__(self, first_name="" , last_name="", age=0 , role="") -> None:
        self.first_name = first_name
        self.last_name = last_name 
        self.age = age
        self.role = role 
        
    @property
    # maintenant toute la fonction est une propriété de la classe , et dans ce cas on appelle ca un getter comme elle recup des infos de la classe
    def full_name(self): 
        return self.first_name + " " + self.last_name
    
    # un setter set les attributs de la classe
    @full_name.setter
    def full_name(self,value):
        first , last = value.split()
        self.first_name = first 
        self.last_name = last 
    @full_name.deleter
    def full_name(self):
        del self.first_name
        
    @property
    def email(self): 
        return self.first_name + "." + self.last_name + "@rebelway.com"
    
    @email.setter
    def email(self,value): 
        value1 , value2 = value.split() 
        return value1+"." + value2 + "@rebelway.com"
    
    
# USAGE
""" em = Employee("Bob" , "Some" , 20 , "junior artist")
# r= em.full_name() 
# print(r)

# on la call pas comme une fonction mais comme un attribut de la classe elle meme 
print(em.full_name)

em.full_name = "Amy Something"
print(em.full_name)
print (em.email)

em.full_name = "bibo bibu"
print(em.full_name)
print (em.email)
# del em.full_name 
# print(em.first_name)
# utile pour savoir qu'un fichier vient de tel user etc... """