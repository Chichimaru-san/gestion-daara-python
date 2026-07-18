# Suivi des Intégrations Front-End (Backlog des TODOs)

Ce document répertorie l'ensemble des tâches d'intégration et de dynamisation à effectuer sur les templates HTML pour chaque module du projet.

---

## 📋 Global & Layout (`base.html`)
- [x] Mettre en place le changement de classe dynamique `active` sur les liens de la `sidebar` en utilisant `request.endpoint` ou un script de détection JavaScript. *(chichimaru: après que la logique python soit intégrée)*

---

## 👥 Module : Talibés

### Liste (`liste.html` & `_carte_talibe.html`)
- [x] Configurer la route et le lien dynamique sur le bouton `+ Nouveau Talibe` pour rediriger vers le formulaire de création.
- [x] Connecter le champ de recherche textuel pour filtrer la liste des talibés par nom (côté serveur ou via JavaScript).
- [x] Configurer le lien d'édition `<a href="...">` dans la cellule des actions en y injectant le `talibe.matricule`.
- [x] Configurer le lien de suppression `<a href="...">` dans la cellule des actions en y injectant le `talibe.matricule`.

### Formulaire (`formulaire.html`)
- [ ] Configurer l'attribut `action` de la balise `<form>` avec la route de soumission appropriée.
- [x] Remplacer les options statiques de la balise `<select name="classe_code">` par une boucle dynamique `{% for classe in classes %}` afin d'afficher les codes de classes disponibles en base de données.
- [x] Ajouter la redirection sur le bouton `Annuler` (vers la liste des talibés).

---

## 🕋 Module : Classes

### Liste (`classes.html` & `_carte_classe.html`)
- [ ] Configurer le lien dynamique sur le bouton `+ Nouvelle Classe` pour pointer vers le formulaire de création de classe.
- [ ] Connecter le champ de recherche textuel pour filtrer par libellé.
- [ ] Configurer le lien d'édition de la ligne en injectant la clé primaire `c.code`.
- [ ] Configurer le lien de suppression de la ligne en injectant la clé primaire `c.code`.

### Formulaire (`form_classe.html`)
- [ ] Configurer l'attribut `action` de la balise `<form>`.
- [ ] Remplacer les options statiques de la balise `<select name="maitre_matricule">` par une boucle dynamique `{% for m in maitres %}` pour lister les maîtres enseignants enregistrés.
- [ ] Ajouter la redirection sur le bouton `Annuler` (vers la liste des classes).

---

## 🎓 Module : Maîtres

### Liste (`maitres.html` & `_carte_maitre.html`)
- [ ] Configurer le lien dynamique sur le bouton `+ Nouveau Maître`.
- [ ] Connecter la barre de recherche (filtrage par nom).
- [ ] Insérer l'URL dynamique d'édition avec `m.matricule`.
- [ ] Insérer l'URL dynamique de suppression avec `m.matricule`.

### Formulaire (`form_maitre.html`)
- [ ] Configurer l'attribut `action` de la balise `<form>`.
- [ ] Ajouter la redirection sur le bouton `Annuler` (vers la liste des maîtres).

---

## 📖 Module : Progressions

### Liste (`progressions.html` & `_carte_progression.html`)
- [ ] Configurer le lien dynamique sur le bouton `+ Nouvelle Évaluation`.
- [ ] Connecter la barre de recherche (filtrage par matricule de talibé ou par sourate).
- [ ] Configurer le lien d'édition en injectant l'identifiant auto-incrémenté `p.id`.
- [ ] Configurer le lien de suppression en injectant l'identifiant auto-incrémenté `p.id`.

### Formulaire (`form_progression.html`)
- [ ] Configurer l'attribut `action` de la balise `<form>`.
- [ ] Remplacer l'option de démonstration de la balise `<select name="talibe_matricule">` par une boucle dynamique `{% for t in talibes %}` afin d'afficher la liste complète des talibés.
- [ ] Ajouter la redirection sur le bouton `Annuler` (vers la liste des progressions).