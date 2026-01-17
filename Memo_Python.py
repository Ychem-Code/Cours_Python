
"""
PYTHON MEMORY - Guide complet des bases de Python
==================================================
Ce fichier recense et teste les concepts fondamentaux de Python.
Idéal pour débuter ou réviser rapidement.

Auteur: Communauté Python Memory
Licence: MIT
"""

import os
import sys

def section(title):
    """Affiche un titre de section formaté"""
    print(f"\n{'='*60}\n{title}\n{'='*60}")


def test_variables_et_types():
    """1. VARIABLES ET TYPES DE DONNÉES"""
    section("1. VARIABLES ET TYPES DE DONNÉES")
    
    # Types de base
    entier = 42
    flottant = 3.14
    texte = "Hello Python"
    booleen = True
    vide = None
    
    print("Code:")
    print("entier = 42")
    print("flottant = 3.14")
    print('texte = "Hello Python"')
    print("booleen = True")
    print("vide = None")
    
    print("\nRésultats:")
    print(f"Entier: {entier} (type: {type(entier).__name__})")
    print(f"Flottant: {flottant} (type: {type(flottant).__name__})")
    print(f"Texte: {texte} (type: {type(texte).__name__})")
    print(f"Booléen: {booleen} (type: {type(booleen).__name__})")
    print(f"None: {vide} (type: {type(vide).__name__})")
    
    # Conversion de types
    print("\n--- Conversions de types ---")
    print("\nCode:")
    print("int('100')")
    print("→ Résultat:", int('100'))
    
    print("\nfloat('3.14')")
    print("→ Résultat:", float('3.14'))
    
    print("\nstr(42)")
    print("→ Résultat:", str(42))


def test_operateurs():
    """2. OPÉRATEURS"""
    section("2. OPÉRATEURS")
    
    a, b = 10, 3
    print("Variables: a = 10, b = 3")
    
    print("\n--- Opérateurs arithmétiques ---")
    print(f"\na + b")
    print(f"→ Résultat: {a + b}")
    
    print(f"\na - b")
    print(f"→ Résultat: {a - b}")
    
    print(f"\na * b")
    print(f"→ Résultat: {a * b}")
    
    print(f"\na / b")
    print(f"→ Résultat: {a / b}")
    
    print(f"\na // b  (division entière)")
    print(f"→ Résultat: {a // b}")
    
    print(f"\na % b  (modulo)")
    print(f"→ Résultat: {a % b}")
    
    print(f"\na ** b  (puissance)")
    print(f"→ Résultat: {a ** b}")
    
    print("\n--- Opérateurs de comparaison ---")
    print(f"\na == b")
    print(f"→ Résultat: {a == b}")
    
    print(f"\na != b")
    print(f"→ Résultat: {a != b}")
    
    print(f"\na > b")
    print(f"→ Résultat: {a > b}")
    
    print(f"\na < b")
    print(f"→ Résultat: {a < b}")
    
    print("\n--- Opérateurs logiques ---")
    print("\nTrue and False")
    print(f"→ Résultat: {True and False}")
    
    print("\nTrue or False")
    print(f"→ Résultat: {True or False}")
    
    print("\nnot True")
    print(f"→ Résultat: {not True}")


def test_chaines():
    """3. CHAÎNES DE CARACTÈRES"""
    section("3. CHAÎNES DE CARACTÈRES")
    
    s = "Python"
    print(f'Variable: s = "Python"')
    
    print("\n--- Méthodes de base ---")
    print("\nlen(s)")
    print(f"→ Résultat: {len(s)}")
    
    print("\ns.upper()")
    print(f"→ Résultat: {s.upper()}")
    
    print("\ns.lower()")
    print(f"→ Résultat: {s.lower()}")
    
    print("\n--- Indexation ---")
    print("\ns[0]  (premier caractère)")
    print(f"→ Résultat: {s[0]}")
    
    print("\ns[-1]  (dernier caractère)")
    print(f"→ Résultat: {s[-1]}")
    
    print("\ns[1:4]  (slice)")
    print(f"→ Résultat: {s[1:4]}")
    
    print("\n--- Concaténation et répétition ---")
    print("\n'Hello' + ' ' + 'World'")
    print(f"→ Résultat: {'Hello' + ' ' + 'World'}")
    
    print("\n'Ha' * 3")
    print(f"→ Résultat: {'Ha' * 3}")
    
    print("\n--- Formatage ---")
    nom, age = "Alice", 25
    print("\nnom, age = 'Alice', 25")
    
    print(f"\nf'Je m\\'appelle {{nom}} et j\\'ai {{age}} ans'")
    print(f"→ Résultat: Je m'appelle {nom} et j'ai {age} ans")
    
    print("\n'Je m\\'appelle {} et j\\'ai {} ans'.format(nom, age)")
    print("→ Résultat:", 'Je m\'appelle {} et j\'ai {} ans'.format(nom, age))
    
    print("\n--- Méthodes utiles ---")
    phrase = "  hello world  "
    print(f'phrase = "  hello world  "')
    
    print("\nphrase.strip()")
    print(f"→ Résultat: '{phrase.strip()}'")
    
    print("\nphrase.split()")
    print(f"→ Résultat: {phrase.split()}")
    
    print("\nphrase.replace('world', 'Python')")
    print(f"→ Résultat: {phrase.replace('world', 'Python')}")


def test_listes():
    """4. LISTES"""
    section("4. LISTES")
    
    fruits = ["pomme", "banane", "orange"]
    print(f'Code: fruits = ["pomme", "banane", "orange"]')
    print(f"→ Résultat: {fruits}")
    
    print("\n--- Accès aux éléments ---")
    print("\nfruits[0]  (premier élément)")
    print(f"→ Résultat: {fruits[0]}")
    
    print("\nfruits[-1]  (dernier élément)")
    print(f"→ Résultat: {fruits[-1]}")
    
    print("\n--- Modifications ---")
    print("\nfruits.append('kiwi')")
    fruits_copy = fruits.copy()
    fruits_copy.append("kiwi")
    print(f"→ Résultat: {fruits_copy}")
    
    print("\nfruits.insert(1, 'fraise')")
    fruits_copy2 = fruits.copy()
    fruits_copy2.insert(1, "fraise")
    print(f"→ Résultat: {fruits_copy2}")
    
    print("\nfruits.remove('banane')")
    fruits_copy3 = fruits.copy()
    fruits_copy3.remove("banane")
    print(f"→ Résultat: {fruits_copy3}")
    
    print("\nelement = fruits.pop()")
    fruits_copy4 = fruits.copy()
    element = fruits_copy4.pop()
    print(f"→ Résultat: {fruits_copy4} (élément retiré: {element})")
    
    print("\n--- Opérations ---")
    nombres = [3, 1, 4, 1, 5, 9, 2, 6]
    print(f"nombres = {nombres}")
    
    print("\nlen(nombres)")
    print(f"→ Résultat: {len(nombres)}")
    
    print("\nmin(nombres)")
    print(f"→ Résultat: {min(nombres)}")
    
    print("\nmax(nombres)")
    print(f"→ Résultat: {max(nombres)}")
    
    print("\nsum(nombres)")
    print(f"→ Résultat: {sum(nombres)}")
    
    print("\nsorted(nombres)")
    print(f"→ Résultat: {sorted(nombres)}")
    
    print("\n--- List comprehension ---")
    print("\n[x**2 for x in range(5)]")
    carres = [x**2 for x in range(5)]
    print(f"→ Résultat: {carres}")
    
    print("\n[x for x in range(10) if x % 2 == 0]")
    pairs = [x for x in range(10) if x % 2 == 0]
    print(f"→ Résultat: {pairs}")


def test_tuples():
    """5. TUPLES"""
    section("5. TUPLES (immutables)")
    
    coordonnees = (10, 20)
    print("Code: coordonnees = (10, 20)")
    print(f"→ Résultat: {coordonnees}")
    
    print("\ncoordonnees[0]  (premier élément)")
    print(f"→ Résultat: {coordonnees[0]}")
    
    # Unpacking
    print("\n--- Unpacking ---")
    print("\nx, y = coordonnees")
    x, y = coordonnees
    print(f"→ Résultat: x={x}, y={y}")
    
    # Tuple vs Liste
    print("\n--- Différence avec les listes ---")
    print("• Les tuples sont immutables (ne peuvent pas être modifiés)")
    print("• Utilisés pour des données qui ne doivent pas changer")
    print("• Plus rapides que les listes")


def test_dictionnaires():
    """6. DICTIONNAIRES"""
    section("6. DICTIONNAIRES")
    
    personne = {
        "nom": "Dupont",
        "prenom": "Jean",
        "age": 30,
        "ville": "Paris"
    }
    
    print("Code:")
    print('personne = {')
    print('    "nom": "Dupont",')
    print('    "prenom": "Jean",')
    print('    "age": 30,')
    print('    "ville": "Paris"')
    print('}')
    print(f"→ Résultat: {personne}")
    
    print("\n--- Accès aux valeurs ---")
    print("\npersonne['nom']")
    print(f"→ Résultat: {personne['nom']}")
    
    print("\npersonne.get('age')")
    print(f"→ Résultat: {personne.get('age')}")
    
    print("\npersonne.get('pays', 'France')  (avec valeur par défaut)")
    print(f"→ Résultat: {personne.get('pays', 'France')}")
    
    print("\n--- Modifications ---")
    personne_copy = personne.copy()
    print("\npersonne['age'] = 31")
    personne_copy['age'] = 31
    print(f"→ Résultat: age modifié à {personne_copy['age']}")
    
    print("\npersonne['email'] = 'jean@example.com'")
    personne_copy['email'] = "jean@example.com"
    print(f"→ Résultat: {personne_copy}")
    
    print("\n--- Méthodes ---")
    print("\npersonne.keys()")
    print(f"→ Résultat: {list(personne.keys())}")
    
    print("\npersonne.values()")
    print(f"→ Résultat: {list(personne.values())}")
    
    print("\npersonne.items()")
    print(f"→ Résultat: {list(personne.items())}")
    
    print("\n--- Dict comprehension ---")
    print("\n{x: x**2 for x in range(5)}")
    carres_dict = {x: x**2 for x in range(5)}
    print(f"→ Résultat: {carres_dict}")


def test_ensembles():
    """7. ENSEMBLES (SETS)"""
    section("7. ENSEMBLES (SETS)")
    
    couleurs = {"rouge", "vert", "bleu"}
    print('Code: couleurs = {"rouge", "vert", "bleu"}')
    print(f"→ Résultat: {couleurs}")
    
    print("\ncouleurs.add('jaune')")
    couleurs_copy = couleurs.copy()
    couleurs_copy.add("jaune")
    print(f"→ Résultat: {couleurs_copy}")
    
    print("\n--- Opérations sur ensembles ---")
    a = {1, 2, 3, 4}
    b = {3, 4, 5, 6}
    print(f"\na = {a}")
    print(f"b = {b}")
    
    print("\na | b  (union)")
    print(f"→ Résultat: {a | b}")
    
    print("\na & b  (intersection)")
    print(f"→ Résultat: {a & b}")
    
    print("\na - b  (différence)")
    print(f"→ Résultat: {a - b}")
    
    print("\na ^ b  (différence symétrique)")
    print(f"→ Résultat: {a ^ b}")


def test_conditions():
    """8. STRUCTURES CONDITIONNELLES"""
    section("8. STRUCTURES CONDITIONNELLES")
    
    age = 18
    print(f"Variable: age = {age}")
    
    print("\n--- Structure if/elif/else ---")
    print("\nCode:")
    print("if age < 18:")
    print("    statut = 'Mineur'")
    print("elif age == 18:")
    print("    statut = 'Tout juste majeur'")
    print("else:")
    print("    statut = 'Majeur'")
    
    if age < 18:
        statut = "Mineur"
    elif age == 18:
        statut = "Tout juste majeur"
    else:
        statut = "Majeur"
    
    print(f"\n→ Résultat: statut = '{statut}'")
    
    # Opérateur ternaire
    print("\n--- Opérateur ternaire ---")
    print("\nresultat = 'Pair' if age % 2 == 0 else 'Impair'")
    resultat = "Pair" if age % 2 == 0 else "Impair"
    print(f"→ Résultat: '{resultat}'")
    
    # Conditions multiples
    print("\n--- Conditions multiples (ternaire chaîné) ---")
    note = 15
    print(f"\nVariable: note = {note}")
    print("\nmention = ('Excellent' if note >= 16 else")
    print("          'Bien' if note >= 14 else")
    print("          'Assez bien' if note >= 12 else")
    print("          'Passable')")
    mention = "Excellent" if note >= 16 else "Bien" if note >= 14 else "Assez bien" if note >= 12 else "Passable"
    print(f"→ Résultat: '{mention}'")


def test_boucles():
    """9. BOUCLES"""
    section("9. BOUCLES")
    
    print("--- Boucle for avec range ---")
    print("\nCode:")
    print("for i in range(5):")
    print("    print(i, end=' ')")
    print("\n→ Résultat: ", end="")
    for i in range(5):
        print(f"{i}", end=" ")
    print()
    
    print("\n--- Boucle for sur liste ---")
    fruits = ["pomme", "banane", "orange"]
    print(f"\nfruits = {fruits}")
    print("\nCode:")
    print("for fruit in fruits:")
    print("    print(f'  - {fruit}')")
    print("\n→ Résultat:")
    for fruit in fruits:
        print(f"  - {fruit}")
    
    print("\n--- Boucle avec enumerate ---")
    print("\nCode:")
    print("for index, fruit in enumerate(fruits, start=1):")
    print("    print(f'{index}. {fruit}')")
    print("\n→ Résultat:")
    for index, fruit in enumerate(fruits, start=1):
        print(f"  {index}. {fruit}")
    
    print("\n--- Boucle while ---")
    print("\nCode:")
    print("compteur = 0")
    print("while compteur < 3:")
    print("    print(f'Compteur: {compteur}')")
    print("    compteur += 1")
    print("\n→ Résultat:")
    compteur = 0
    while compteur < 3:
        print(f"  Compteur: {compteur}")
        compteur += 1
    
    print("\n--- Break et Continue ---")
    print("\nCode:")
    print("for i in range(10):")
    print("    if i == 3:")
    print("        continue  # Saute 3")
    print("    if i == 7:")
    print("        break  # Arrête à 7")
    print("    print(i, end=' ')")
    print("\n→ Résultat: ", end="")
    for i in range(10):
        if i == 3:
            continue
        if i == 7:
            break
        print(f"{i}", end=" ")
    print()


def test_fonctions():
    """10. FONCTIONS"""
    section("10. FONCTIONS")
    
    print("--- Fonction simple ---")
    print("\nCode:")
    print("def saluer(nom, message='Bonjour'):")
    print("    return f'{message} {nom}!'")
    
    def saluer(nom, message="Bonjour"):
        """Fonction simple avec paramètre par défaut"""
        return f"{message} {nom}!"
    
    print("\nsaluer('Alice')")
    print(f"→ Résultat: {saluer('Alice')}")
    
    print("\nsaluer('Bob', 'Salut')")
    print(f"→ Résultat: {saluer('Bob', 'Salut')}")
    
    print("\n--- Fonction avec *args ---")
    print("\nCode:")
    print("def somme(*args):")
    print("    return sum(args)")
    
    def somme(*args):
        """Fonction avec nombre variable d'arguments"""
        return sum(args)
    
    print("\nsomme(1, 2, 3, 4, 5)")
    print(f"→ Résultat: {somme(1, 2, 3, 4, 5)}")
    
    print("\n--- Fonction avec **kwargs ---")
    print("\nCode:")
    print("def afficher_infos(**kwargs):")
    print("    for cle, valeur in kwargs.items():")
    print("        print(f'{cle}: {valeur}')")
    
    def afficher_infos(**kwargs):
        """Fonction avec arguments nommés variables"""
        for cle, valeur in kwargs.items():
            print(f"  {cle}: {valeur}")
    
    print("\nafficher_infos(nom='Alice', age=25, ville='Paris')")
    print("→ Résultat:")
    afficher_infos(nom='Alice', age=25, ville='Paris')
    
    # Lambda
    print("\n--- Fonctions lambda ---")
    print("\nCode:")
    print("carre = lambda x: x**2")
    carre = lambda x: x**2
    
    print("\ncarre(5)")
    print(f"→ Résultat: {carre(5)}")


def test_comprehensions():
    """11. COMPRÉHENSIONS DE LISTE/DICT/SET"""
    section("11. COMPRÉHENSIONS")
    
    print("--- List comprehension ---")
    print("\n[x**2 for x in range(10)]")
    carres = [x**2 for x in range(10)]
    print(f"→ Résultat: {carres}")
    
    print("\n[x for x in range(20) if x % 2 == 0]")
    pairs = [x for x in range(20) if x % 2 == 0]
    print(f"→ Résultat: {pairs}")
    
    print("\n--- Dict comprehension ---")
    print("\n{x: x**2 for x in range(5)}")
    carres_dict = {x: x**2 for x in range(5)}
    print(f"→ Résultat: {carres_dict}")
    
    print("\n--- Set comprehension ---")
    print("\n{c.lower() for c in 'Hello World'}")
    lettres = {c.lower() for c in "Hello World"}
    print(f"→ Résultat: {lettres}")


def test_gestion_erreurs():
    """12. GESTION DES ERREURS"""
    section("12. GESTION DES ERREURS")
    
    print("--- Exemple 1: Division par zéro ---")
    print("\nCode:")
    print("try:")
    print("    resultat = 10 / 0")
    print("except ZeroDivisionError as e:")
    print("    print(f'Erreur: {e}')")
    
    print("\n→ Résultat:")
    try:
        resultat = 10 / 0
    except ZeroDivisionError as e:
        print(f"  Erreur capturée: {e}")
    
    print("\n--- Exemple 2: Conversion impossible ---")
    print("\nCode:")
    print("try:")
    print("    nombre = int('abc')")
    print("except ValueError as e:")
    print("    print(f'Erreur: {e}')")
    
    print("\n→ Résultat:")
    try:
        nombre = int("abc")
    except ValueError as e:
        print(f"  Erreur capturée: {e}")
    
    print("\n--- Exemple 3: Avec finally ---")
    print("\nCode:")
    print("try:")
    print("    fichier = 'test'")
    print("    print(f'Ouverture de {fichier}')")
    print("except Exception as e:")
    print("    print(f'Erreur: {e}')")
    print("finally:")
    print("    print('Nettoyage (toujours exécuté)')")
    
    print("\n→ Résultat:")
    try:
        fichier = "test"
        print(f"  Ouverture de {fichier}")
    except Exception as e:
        print(f"  Erreur: {e}")
    finally:
        print("  Bloc finally exécuté (nettoyage)")


def test_fichiers():
    """13. MANIPULATION DE FICHIERS"""
    section("13. MANIPULATION DE FICHIERS")
    
    print("--- Écriture dans un fichier ---")
    print("\nCode:")
    print("with open('exemple.txt', 'w', encoding='utf-8') as f:")
    print("    f.write('Ligne 1\\n')")
    print("    f.write('Ligne 2\\n')")
    print("    f.write('Ligne 3\\n')")
    
    with open("exemple.txt", "w", encoding="utf-8") as f:
        f.write("Ligne 1\n")
        f.write("Ligne 2\n")
        f.write("Ligne 3\n")
    print("\n→ Résultat: ✓ Fichier exemple.txt créé")
    
    print("\n--- Lecture du fichier ---")
    print("\nCode:")
    print("with open('exemple.txt', 'r', encoding='utf-8') as f:")
    print("    contenu = f.read()")
    print("    print(contenu)")
    
    print("\n→ Résultat:")
    with open("exemple.txt", "r", encoding="utf-8") as f:
        contenu = f.read()
        for ligne in contenu.split('\n'):
            if ligne:
                print(f"  {ligne}")
    
    print("\n--- Lecture ligne par ligne ---")
    print("\nCode:")
    print("with open('exemple.txt', 'r', encoding='utf-8') as f:")
    print("    for i, ligne in enumerate(f, 1):")
    print("        print(f'Ligne {i}: {ligne.strip()}')")
    
    print("\n→ Résultat:")
    with open("exemple.txt", "r", encoding="utf-8") as f:
        for i, ligne in enumerate(f, 1):
            print(f"  Ligne {i}: {ligne.strip()}")


def test_classes():
    """14. PROGRAMMATION ORIENTÉE OBJET"""
    section("14. PROGRAMMATION ORIENTÉE OBJET")
    
    print("--- Définition d'une classe ---")
    print("\nCode:")
    print("class Personne:")
    print("    def __init__(self, nom, age):")
    print("        self.nom = nom")
    print("        self.age = age")
    print("")
    print("    def se_presenter(self):")
    print("        return f'Je m\\'appelle {self.nom} et j\\'ai {self.age} ans'")
    print("")
    print("    def vieillir(self):")
    print("        self.age += 1")
    
    class Personne:
        """Classe exemple pour démontrer l'OOP"""
        
        def __init__(self, nom, age):
            self.nom = nom
            self.age = age
        
        def se_presenter(self):
            return f"Je m'appelle {self.nom} et j'ai {self.age} ans"
        
        def vieillir(self):
            self.age += 1
    
    print("\n--- Création d'instances ---")
    print("\nalice = Personne('Alice', 25)")
    alice = Personne("Alice", 25)
    
    print("\nalice.se_presenter()")
    print(f"→ Résultat: {alice.se_presenter()}")
    
    print("\nalice.vieillir()")
    alice.vieillir()
    
    print("alice.se_presenter()")
    print(f"→ Résultat: {alice.se_presenter()}")
    
    # Héritage
    print("\n--- Héritage ---")
    print("\nCode:")
    print("class Etudiant(Personne):")
    print("    def __init__(self, nom, age, ecole):")
    print("        super().__init__(nom, age)")
    print("        self.ecole = ecole")
    print("")
    print("    def se_presenter(self):")
    print("        return f'{super().se_presenter()} et j\\'étudie à {self.ecole}'")
    
    class Etudiant(Personne):
        def __init__(self, nom, age, ecole):
            super().__init__(nom, age)
            self.ecole = ecole
        
        def se_presenter(self):
            return f"{super().se_presenter()} et j'étudie à {self.ecole}"
    
    print("\nbob = Etudiant('Bob', 20, 'Université de Paris')")
    bob = Etudiant("Bob", 20, "Université de Paris")
    
    print("\nbob.se_presenter()")
    print(f"→ Résultat: {bob.se_presenter()}")


def test_modules():
    """15. MODULES ET IMPORTS"""
    section("15. MODULES ET IMPORTS")
    
    print("Code:")
    print("import math")
    print("import random")
    print("from datetime import datetime")
    
    import math
    import random
    from datetime import datetime
    
    print("\n--- Utilisation des modules ---")
    print("\nmath.pi")
    print(f"→ Résultat: {math.pi}")
    
    print("\nmath.sqrt(16)")
    print(f"→ Résultat: {math.sqrt(16)}")
    
    print("\nrandom.randint(1, 10)")
    print(f"→ Résultat: {random.randint(1, 10)}")
    
    print("\ndatetime.now().strftime('%Y-%m-%d %H:%M:%S')")
    print(f"→ Résultat: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")


def test_utilitaires():
    """16. FONCTIONS UTILITAIRES"""
    section("16. FONCTIONS UTILITAIRES")
    
    nombres = [1, 2, 3, 4, 5]
    print(f"Variable: nombres = {nombres}")
    
    print("\n--- Fonctions de base ---")
    print("\nlen(nombres)")
    print(f"→ Résultat: {len(nombres)}")
    
    print("\nsum(nombres)")
    print(f"→ Résultat: {sum(nombres)}")
    
    print("\nmin(nombres)")
    print(f"→ Résultat: {min(nombres)}")
    
    print("\nmax(nombres)")
    print(f"→ Résultat: {max(nombres)}")
    
    print("\nsorted(nombres, reverse=True)")
    print(f"→ Résultat: {sorted(nombres, reverse=True)}")
    
    print("\n--- Fonctions avancées ---")
    print("\nlist(map(lambda x: x**2, nombres))")
    print(f"→ Résultat: {list(map(lambda x: x**2, nombres))}")
    
    print("\nlist(filter(lambda x: x % 2 == 0, nombres))")
    print(f"→ Résultat: {list(filter(lambda x: x % 2 == 0, nombres))}")
    
    print("\n--- zip() ---")
    noms = ["Alice", "Bob", "Charlie"]
    ages = [25, 30, 35]
    print("\nCode:")
    print(f"noms = {noms}")
    print(f"ages = {ages}")
    print("for nom, age in zip(noms, ages):")
    print("    print(f'{nom}: {age} ans')")
    print("\n→ Résultat:")
    for nom, age in zip(noms, ages):
        print(f"  {nom}: {age} ans")
    
    print("\n--- any() et all() ---")
    print("\nCode:")
    print("any([False, False, True])")
    print(f"→ Résultat: {any([False, False, True])}")
    
    print("\nCode:")
    print("all([True, True, False])")
    print(f"→ Résultat: {all([True, True, False])}")


def main():
    """Fonction principale qui exécute tous les tests"""
    print("""
╔════════════════════════════════════════════════════════════╗
║                   PYTHON MEMORY                            ║
║          Guide complet des bases de Python                 ║
╚════════════════════════════════════════════════════════════╝
    """)
    
    # Exécuter tous les tests
    test_variables_et_types()
    test_operateurs()
    test_chaines()
    test_listes()
    test_tuples()
    test_dictionnaires()
    test_ensembles()
    test_conditions()
    test_boucles()
    test_fonctions()
    test_comprehensions()
    test_gestion_erreurs()
    test_fichiers()
    test_classes()
    test_modules()
    test_utilitaires()
    
    section("FIN DU GUIDE")
    print("\n✨ Tous les concepts de base ont été testés et recensés!")
    print("📚 Ce fichier peut servir de référence rapide pour Python")
    print("🚀 Bon apprentissage!\n")


"""
======================================================================================================
======================================================================================================
======================================================================================================
"""

"""
MENU INTERACTIF PYTHON MEMORY
==============================
Menu de navigation pédagogique pour explorer les concepts Python
"""

def clear_screen():
    """Efface l'écran du terminal"""
    os.system('cls' if os.name == 'nt' else 'clear')


def afficher_titre():
    """Affiche le titre principal du menu"""
    print("""
╔════════════════════════════════════════════════════════════════════╗
║                                                                    ║
║                    🐍  PYTHON MEMORY  🐍                          ║
║                                                                    ║
║              Guide Interactif des Bases de Python                 ║
║                                                                    ║
╚════════════════════════════════════════════════════════════════════╝
    """)


def afficher_menu_principal():
    """Affiche le menu principal avec toutes les options"""
    print("\n📚 MENU PRINCIPAL - Choisissez un concept à explorer :\n")
    print("  [1]  Variables et Types de Données")
    print("  [2]  Opérateurs (arithmétiques, comparaison, logiques)")
    print("  [3]  Chaînes de Caractères")
    print("  [4]  Listes")
    print("  [5]  Tuples")
    print("  [6]  Dictionnaires")
    print("  [7]  Ensembles (Sets)")
    print("  [8]  Structures Conditionnelles")
    print("  [9]  Boucles (for, while)")
    print("  [10] Fonctions")
    print("  [11] Compréhensions (List/Dict/Set)")
    print("  [12] Gestion des Erreurs")
    print("  [13] Manipulation de Fichiers")
    print("  [14] Programmation Orientée Objet")
    print("  [15] Modules et Imports")
    print("  [16] Fonctions Utilitaires")
    print("\n" + "─" * 70)
    print("\n  [17] 🎯 TOUT EXÉCUTER (mode démo complet)")
    print("  [18] ℹ️  À propos de Python Memory")
    print("  [0]  ❌ Quitter")
    print("\n" + "─" * 70)


def attendre_utilisateur():
    """Pause pour permettre à l'utilisateur de lire"""
    print("\n" + "═" * 70)
    input("\n⏎  Appuyez sur ENTRÉE pour revenir au menu...")


def afficher_a_propos():
    """Affiche les informations sur Python Memory"""
    clear_screen()
    afficher_titre()
    
    print("""
╔════════════════════════════════════════════════════════════════════╗
║                      À PROPOS DE PYTHON MEMORY                     ║
╚════════════════════════════════════════════════════════════════════╝

📖 QU'EST-CE QUE PYTHON MEMORY ?

Python Memory est un guide interactif conçu pour :
  • Apprendre les bases de Python de manière progressive
  • Servir de référence rapide pour les concepts fondamentaux
  • Visualiser le code ET ses résultats côte à côte
  • Pratiquer avec des exemples concrets et testés

🎯 POUR QUI ?

  ✓ Débutants en programmation Python
  ✓ Développeurs souhaitant réviser les bases
  ✓ Étudiants préparant des examens
  ✓ Toute personne cherchant une référence rapide

🚀 COMMENT L'UTILISER ?

  1. Naviguez dans le menu pour choisir un concept
  2. Lisez le code Python affiché
  3. Observez les résultats de l'exécution
  4. Expérimentez en modifiant le code dans votre éditeur
  5. Revenez au menu pour explorer d'autres concepts

📦 CONTENU

16 sections couvrant :
  • Types de données et structures
  • Opérations et contrôle de flux
  • Fonctions et programmation orientée objet
  • Gestion d'erreurs et manipulation de fichiers
  • Et bien plus encore !

📝 LICENCE

MIT License - Libre d'utilisation et de modification

👥 AUTEUR

Communauté Python Memory
Contribuez sur GitHub : github.com/votre-repo/python_memory

💡 ASTUCE

Pour une expérience optimale, agrandissez votre terminal en plein écran !
    """)


def executer_section(choix):
    """Exécute la section choisie par l'utilisateur"""
    clear_screen()
    afficher_titre()
    
    sections = {
        1: ("Variables et Types de Données", test_variables_et_types),
        2: ("Opérateurs", test_operateurs),
        3: ("Chaînes de Caractères", test_chaines),
        4: ("Listes", test_listes),
        5: ("Tuples", test_tuples),
        6: ("Dictionnaires", test_dictionnaires),
        7: ("Ensembles (Sets)", test_ensembles),
        8: ("Structures Conditionnelles", test_conditions),
        9: ("Boucles", test_boucles),
        10: ("Fonctions", test_fonctions),
        11: ("Compréhensions", test_comprehensions),
        12: ("Gestion des Erreurs", test_gestion_erreurs),
        13: ("Manipulation de Fichiers", test_fichiers),
        14: ("Programmation Orientée Objet", test_classes),
        15: ("Modules et Imports", test_modules),
        16: ("Fonctions Utilitaires", test_utilitaires),
    }
    
    if choix in sections:
        titre, fonction = sections[choix]
        print(f"\n🎓 Vous explorez : {titre}\n")
        print("─" * 70 + "\n")
        fonction()
        attendre_utilisateur()
    elif choix == 17:
        executer_tout()
    elif choix == 18:
        afficher_a_propos()
        attendre_utilisateur()
    elif choix == 0:
        return False
    else:
        print("\n❌ Choix invalide. Veuillez entrer un nombre entre 0 et 18.")
        attendre_utilisateur()
    
    return True


def executer_tout():
    """Exécute toutes les sections en mode démo"""
    clear_screen()
    afficher_titre()
    
    print("\n🎯 MODE DÉMO COMPLET")
    print("─" * 70)
    print("\nVous allez voir TOUTES les sections défiler.")
    print("Prenez le temps de lire chaque concept !\n")
    
    confirmation = input("Voulez-vous continuer ? (o/n) : ").strip().lower()
    
    if confirmation != 'o':
        print("\n✋ Retour au menu principal...")
        attendre_utilisateur()
        return
    
    clear_screen()
    afficher_titre()
    
    sections_liste = [
        ("Variables et Types", test_variables_et_types),
        ("Opérateurs", test_operateurs),
        ("Chaînes", test_chaines),
        ("Listes", test_listes),
        ("Tuples", test_tuples),
        ("Dictionnaires", test_dictionnaires),
        ("Ensembles", test_ensembles),
        ("Conditions", test_conditions),
        ("Boucles", test_boucles),
        ("Fonctions", test_fonctions),
        ("Compréhensions", test_comprehensions),
        ("Gestion Erreurs", test_gestion_erreurs),
        ("Fichiers", test_fichiers),
        ("POO", test_classes),
        ("Modules", test_modules),
        ("Utilitaires", test_utilitaires),
    ]
    
    for i, (titre, fonction) in enumerate(sections_liste, 1):
        print(f"\n\n{'='*70}")
        print(f"📌 Section {i}/16 : {titre}")
        print('='*70)
        fonction()
        
        if i < len(sections_liste):
            print("\n" + "─" * 70)
            choix = input(f"\n⏎  ENTRÉE pour continuer  |  'q' pour quitter : ").strip().lower()
            if choix == 'q':
                print("\n🛑 Arrêt de la démo. Retour au menu...")
                attendre_utilisateur()
                return
    
    print("\n\n" + "="*70)
    print("✨ FÉLICITATIONS ! Vous avez parcouru tous les concepts !")
    print("="*70)
    attendre_utilisateur()


def menu_interactif():
    """Fonction principale du menu interactif"""
    continuer = True
    
    while continuer:
        clear_screen()
        afficher_titre()
        afficher_menu_principal()
        
        try:
            choix = input("\n👉 Votre choix : ").strip()
            
            if choix == '':
                continue
                
            choix_int = int(choix)
            
            if choix_int == 0:
                clear_screen()
                afficher_titre()
                print("\n👋 Merci d'avoir utilisé Python Memory !")
                print("\n💡 N'oubliez pas : la pratique est la clé de la maîtrise !")
                print("\n🚀 Bon coding !\n")
                continuer = False
            else:
                continuer = executer_section(choix_int)
                
        except ValueError:
            print("\n❌ Erreur : Veuillez entrer un nombre valide.")
            attendre_utilisateur()
        except KeyboardInterrupt:
            clear_screen()
            afficher_titre()
            print("\n\n🛑 Programme interrompu par l'utilisateur.")
            print("\n👋 À bientôt !\n")
            sys.exit(0)
        except Exception as e:
            print(f"\n⚠️  Une erreur inattendue s'est produite : {e}")
            attendre_utilisateur()


if __name__ == "__main__":
    menu_interactif()
