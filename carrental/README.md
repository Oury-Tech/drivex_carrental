# 🚗 DriveX — Application de Location de Voitures

Une application web Django complète et moderne pour la gestion d'une agence de location de voitures.

## ✨ Fonctionnalités

- **Catalogue de véhicules** avec filtres avancés (catégorie, prix, transmission, énergie, places)
- **Fiche détaillée** par véhicule avec galerie, équipements, avis clients
- **Système de réservation** avec calcul de prix en temps réel, options (assurance, GPS, siège enfant)
- **Espace client** : inscription, connexion, profil, historique des réservations
- **Administration Django** complète pour gérer le catalogue et les réservations
- **Design sombre premium** responsive avec animations fluides

## 🛠️ Installation

### 1. Prérequis

```bash
Python 3.10+
pip
```

### 2. Installer les dépendances

```bash
cd carrental
pip install -r requirements.txt
```

### 3. Initialiser la base de données

```bash
python manage.py migrate
```

### 4. Charger les données d'exemple (optionnel)

```bash
python manage.py loaddata fixtures/initial_data.json
```

### 5. Créer un superutilisateur (admin)

```bash
python manage.py createsuperuser
```

### 6. Lancer le serveur

```bash
python manage.py runserver
```

Rendez-vous sur **http://127.0.0.1:8000/**

## 📁 Structure du projet

```
carrental/
├── carrental/          # Configuration Django
│   ├── settings.py
│   └── urls.py
├── cars/               # Application véhicules
│   ├── models.py       # Car, Category, Review
│   ├── views.py
│   └── urls.py
├── bookings/           # Application réservations
│   ├── models.py       # Booking
│   ├── views.py
│   └── urls.py
├── accounts/           # Application utilisateurs
│   ├── views.py
│   └── urls.py
├── templates/          # Templates HTML
│   ├── base.html
│   ├── home.html
│   ├── cars/
│   │   ├── car_list.html
│   │   └── car_detail.html
│   ├── bookings/
│   │   ├── booking_list.html
│   │   ├── booking_detail.html
│   │   └── booking_form.html
│   └── accounts/
│       ├── login.html
│       ├── register.html
│       └── profile.html
├── fixtures/
│   └── initial_data.json  # Données d'exemple
├── manage.py
└── requirements.txt
```

## 🎨 Design

- **Thème sombre** élégant avec accents rouge vif
- **Police** : Syne (titres) + DM Sans (texte)
- **Responsive** : mobile, tablette, desktop
- **Animations** : transitions fluides, flottement, scroll reveal

## 🔧 Administration

L'interface d'administration Django est accessible sur `/admin/` après connexion avec un superutilisateur.

Vous pouvez y gérer :
- Les véhicules (ajout, modification, photos, disponibilité)
- Les catégories
- Les réservations et leur statut
- Les avis clients

## 📝 Modèles de données

### Car
- Marque, modèle, année, catégorie
- Prix par jour
- Sièges, portes, transmission, carburant
- Description, équipements
- Photo, disponibilité, mise en avant

### Booking
- Voiture réservée, utilisateur
- Dates début/fin, lieux de prise en charge
- Options (assurance, GPS, siège enfant)
- Prix total calculé automatiquement
- Statut : pending → confirmed → active → completed / cancelled

### Review
- Voiture, utilisateur, note (1-5), commentaire
