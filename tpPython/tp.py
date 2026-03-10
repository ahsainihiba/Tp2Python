from abc import ABC, abstractmethod
from dataclasses import dataclass

# --- Partie 1, 2 & 4 ---
class Boisson(ABC):
    @abstractmethod
    def cout(self): pass
    
    @abstractmethod
    def description(self): pass

    def __add__(self, other):
        if isinstance(other, Boisson):
            return BoissonCombinee(self, other)
        return NotImplemented

class BoissonCombinee(Boisson):
    def __init__(self, b1, b2):
        self.b1 = b1
        self.b2 = b2
    def cout(self): return self.b1.cout() + self.b2.cout()
    def description(self): return f"{self.b1.description()} & {self.b2.description()}"

class Cafe(Boisson):
    def cout(self): return 2.0
    def description(self): return "Café simple"

class The(Boisson):
    def cout(self): return 1.5
    def description(self): return "Thé"

# --- Partie 3 & 6 ---
class DecorateurBoisson(Boisson):
    def __init__(self, boisson):
        self._boisson = boisson

class Lait(DecorateurBoisson):
    def cout(self): return self._boisson.cout() + 0.5
    def description(self): return self._boisson.description() + ", Lait"

class Sucre(DecorateurBoisson):
    def cout(self): return self._boisson.cout() + 0.2
    def description(self): return self._boisson.description() + ", Sucre"

class Caramel(DecorateurBoisson):
    def cout(self): return self._boisson.cout() + 0.8
    def description(self): return self._boisson.description() + ", Caramel"

# --- Partie 5 ---
@dataclass
class Client:
    nom: str
    numero: int
    points_fidelite: int
 #Partie 7 
class Commande:
    def __init__(self, client: Client):
        self.client = client          
        self.boissons = []           

    def ajouter_boisson(self, boisson: Boisson):
        """Ajoute une boisson à la liste"""
        self.boissons.append(boisson) 

    def calculer_prix_total(self):
        """Calcule le prix total de la commande"""
        return sum(b.cout() for b in self.boissons) 

    def afficher_contenu(self):
        """Affiche le contenu de la commande"""
        print(f"Commande de: {self.client.nom}")
        for b in self.boissons:
            print(f"- {b.description()} : {b.cout()}€")
        print(f"Total : {self.calculer_prix_total()}€")
 # 2. Types de commandes
class CommandeSurPlace(Commande):
    def afficher_contenu(self):
        print("--- COMMANDE SUR PLACE ---")
        super().afficher_contenu() # Utilise la méthode de la classe parente
        print("Note : Servie dans une tasse en porcelaine.")

class CommandeEmporter(Commande):
    def afficher_contenu(self):
        print("--- COMMANDE À EMPORTER ---")
        total_avec_taxe = self.calculer_prix_total() + 0.10
        print(f"Client: {self.client.nom}")
        print("Boissons: " + ", ".join([b.description() for b in self.boissons]))
        print(f"Total (dont 0.10€ taxe emballage): {total_avec_taxe}€")
        # 3. Programme de fidélité
class Fidelite:
    def ajouter_points(self, client: Client, montant: float):
        points_gagnes = int(montant)
        client.points_fidelite += points_gagnes
        print(f"Fidélité : +{points_gagnes} points ajoutés à {client.nom}.")

# 4. Héritage multiple 
class CommandeFidele(Commande, Fidelite):
    def valider_commande(self):
        """Valide la commande et crédite les points au client [cite: 226]"""
        total = self.calculer_prix_total()
        self.ajouter_points(self.client, total)
        print("Commande validée avec succès !")