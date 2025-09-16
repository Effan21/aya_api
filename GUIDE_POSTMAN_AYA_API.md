# 🚀 Guide d'utilisation Postman - API AYA

## 📋 Vue d'ensemble

Cette collection Postman contient tous les endpoints de l'API AYA pour le service d'authentification. Elle est prête à l'emploi avec des exemples de données, des tests automatiques et une gestion intelligente des tokens.

## 🛠️ Installation et Configuration

### 1. Importer la collection
1. Ouvrez Postman
2. Cliquez sur **Import**
3. Sélectionnez le fichier `AYA_API_Postman_Collection.json`
4. La collection "AYA API - Collection Complète" apparaîtra dans votre workspace

### 2. Importer l'environnement
1. Cliquez sur l'icône **Environments** (🌍) dans la barre latérale
2. Cliquez sur **Import**
3. Sélectionnez le fichier `AYA_API_Environment.json`
4. L'environnement "AYA API - Environment" sera créé

### 3. Sélectionner l'environnement
1. Dans le coin supérieur droit, cliquez sur le dropdown d'environnement
2. Sélectionnez **"AYA API - Environment"**

## 🚀 Démarrage de l'API

Avant d'utiliser la collection, assurez-vous que votre API AYA est démarrée :

```bash
# Option 1: Avec Docker Compose (recommandé)
docker-compose up -d

# Option 2: Directement avec Python
pip install -r requirements.txt
uvicorn aya_api.main:app --reload --host 0.0.0.0 --port 8000
```

L'API sera accessible sur : `http://localhost:8000`

## 📚 Structure de la Collection

### 🏠 API Root
- **Test API** : Vérification que l'API fonctionne

### 🔐 Authentication
- **Register User** : Inscription d'un nouvel utilisateur
- **Login User** : Connexion et récupération du token JWT
- **Get Current User Profile** : Récupération du profil utilisateur connecté

### 🧪 Test Scenarios
- **Complete Authentication Flow** : Scénario complet d'authentification

## 🎯 Utilisation Recommandée

### Scénario 1 : Test Rapide
1. Exécutez **"Test API"** pour vérifier que l'API fonctionne
2. Exécutez **"Register User"** pour créer un compte
3. Exécutez **"Login User"** pour vous connecter
4. Exécutez **"Get Current User Profile"** pour voir votre profil

### Scénario 2 : Test Automatique
1. Exécutez **"Complete Authentication Flow"** qui exécute automatiquement :
   - Inscription d'un utilisateur de test
   - Connexion avec cet utilisateur
   - Récupération du profil

## 🔧 Fonctionnalités Avancées

### Variables Automatiques
La collection gère automatiquement :
- **`access_token`** : Token JWT généré lors du login
- **`user_id`** : ID de l'utilisateur connecté
- **`user_email`** : Email de l'utilisateur connecté

### Tests Automatiques
Chaque requête inclut des tests qui vérifient :
- Le code de statut HTTP
- La structure de la réponse
- La cohérence des données

### Gestion des Erreurs
La collection inclut des exemples de réponses d'erreur pour :
- Email déjà enregistré (400)
- Identifiants incorrects (401)
- Token invalide (401)

## 📊 Exemples de Réponses

### ✅ Inscription Réussie
```json
{
    "id": "123e4567-e89b-12d3-a456-426614174000",
    "email": "john.doe@example.com",
    "first_name": "John",
    "last_name": "Doe",
    "created_at": "2024-01-15T10:30:00Z"
}
```

### ✅ Connexion Réussie
```json
{
    "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
    "token_type": "bearer",
    "user": {
        "id": "123e4567-e89b-12d3-a456-426614174000",
        "email": "john.doe@example.com",
        "first_name": "John",
        "last_name": "Doe"
    }
}
```

### ❌ Erreur d'Authentification
```json
{
    "detail": "Incorrect email or password"
}
```

## 🔍 Debugging

### Console Postman
Ouvrez la console Postman (View → Show Postman Console) pour voir :
- Les logs d'exécution des requêtes
- Les variables automatiquement définies
- Les résultats des tests

### Variables d'Environnement
Vérifiez que les variables sont correctement définies :
- `base_url` : `http://localhost:8000`
- `access_token` : Généré automatiquement
- `user_id` : Généré automatiquement

## 🚨 Dépannage

### Problème : "Could not get any response"
- Vérifiez que l'API est démarrée
- Vérifiez l'URL dans la variable `base_url`

### Problème : "401 Unauthorized"
- Vérifiez que vous avez exécuté le login avant d'accéder aux routes protégées
- Vérifiez que le token n'a pas expiré (30 minutes par défaut)

### Problème : "400 Bad Request"
- Vérifiez le format des données envoyées
- Vérifiez que l'email n'est pas déjà enregistré

## 📈 Personnalisation

### Modifier les Données de Test
Vous pouvez modifier les données dans les requêtes :
- **Register User** : Changez l'email, mot de passe, nom, prénom
- **Login User** : Utilisez les mêmes identifiants

### Ajouter de Nouveaux Endpoints
1. Créez une nouvelle requête dans la collection
2. Utilisez `{{base_url}}` pour l'URL de base
3. Utilisez `{{access_token}}` pour l'authentification

## 🎉 Conclusion

Cette collection Postman vous permet de tester facilement votre API AYA sans avoir à configurer manuellement les headers, tokens ou données. Tout est automatisé pour une expérience de test fluide !

---

**💡 Astuce** : Utilisez le **Collection Runner** de Postman pour exécuter tous les tests en une seule fois et générer un rapport complet.
