from tp import Client, Cafe, The, Lait, Sucre, Caramel, CommandeFidele
client_amine = Client(nom="Amine", numero=2024, points_fidelite=0)

# 2. Création de boissons
mon_cafe = Cafe()
mon_cafe = Lait(mon_cafe)
mon_cafe = Sucre(mon_cafe)
mon_cafe = Caramel(mon_cafe) # L'ingrédient que tu as ajouté !

# 3. Création d'une boisson combinée 
mix_boisson = Cafe() + The()

# 4. Création d'une commande fidèle 
ma_commande = CommandeFidele(client_amine)
ma_commande.ajouter_boisson(mon_cafe)
ma_commande.ajouter_boisson(mix_boisson)

# 5. Affichage du contenu
print("--- DÉTAIL DE LA COMMANDE ---")
ma_commande.afficher_contenu()

# 6. Validation et mise à jour des points de fidélité
print("\n--- VALIDATION ---")
ma_commande.valider_commande()

# 7. Affichage final des points du client
print(f"\nPoints finaux de {client_amine.nom} : {client_amine.points_fidelite}")