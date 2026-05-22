# 🧠 Skills disponibles

Ce document décrit les capacités (skills) utilisables par l’agent IA.

---

## 🔢 Skill : calculateur_js

### Description  
Permet d’effectuer des calculs mathématiques simples ou complexes.

### Type  
Tool (function calling)

### Entrée  
JSON attendu :  
{
  "expression": "string"
}

### Exemples d’utilisation  
- 2 + 2  
- 100 * 5  
- (45 + 10) / 5  

### Comportement  
- Nettoie l’expression pour éviter les injections  
- Exécute le calcul via un moteur sécurisé  
- Retourne le résultat sous forme de chaîne  

### Cas d’usage  
- Addition  
- Soustraction  
- Multiplication  
- Division  
- Expressions mathématiques  

### Logs associés  
🧠 [SKILL] calculateur_js appelé  
🧮 Expression reçue : ...  
✅ Résultat calcul : ...  

---

## 🌐 Skill : fetch_web

### Description  
Récupère et nettoie le contenu texte d’une page web.

### Type  
Skill interne (exécuté côté Python)

### Entrée  
URL (string)

### Fonctionnement  
1. Envoie une requête HTTP avec headers navigateur  
2. Parse le HTML avec BeautifulSoup  
3. Supprime : script, style, meta, noscript  
4. Extrait le texte brut  
5. Nettoie les lignes vides  

### Sortie  
- Texte brut nettoyé  
- ou None si erreur ou blocage  

### Cas d’échec  
- 403 / 401 → site bloqué  
- 429 → rate limit  
- timeout réseau  

### Logs associés  
🌐 [SKILL] fetch_web appelé sur : ...  
✅ fetch_web terminé  
⚠️ Accès bloqué  
❌ fetch_web erreur : ...  

---

## 🔁 Boucle agent (Agent Loop)

### Description  
Le moteur IA fonctionne en boucle avec un maximum de 5 tours.

### Étapes  
1. Envoi du prompt + system prompt  
2. Réponse du modèle  
3. Si tool_call :  
   - exécution du skill  
   - injection du résultat  
4. Reboucle jusqu’à réponse finale  

### Logs  
🔁 TOUR 1  
🧠 Tool détecté : calculateur_js  
📥 Arguments tool : ...  

---

## 🧩 Architecture globale  

Utilisateur  
↓  
Input (URL ou prompt)  
↓  
fetch_web (si URL)  
↓  
Prompt enrichi  
↓  
ask_mistral (loop)  
↓  
Tool (calculateur_js si besoin)  
↓  
Réponse finale  
↓  
Markdown (result.md)  

---

## ⚠️ Limitations actuelles  

- fetch_web n’est pas un tool IA (exécuté côté Python uniquement)  
- certains sites bloquent (Reddit, etc.)  
- pas de parsing avancé (prix, visiteurs, etc.)  
- pas de multi-tools dynamique  

---

## 🚀 Évolutions possibles  

- transformer fetch_web en vrai tool IA  
- ajouter des skills (extract_price, extract_data, etc.)  
- ajouter mémoire conversationnelle  
- orchestration multi-tools  

---

## 🧠 Résumé  

calculateur_js → calcul mathématique  
fetch_web → récupération de contenu web  