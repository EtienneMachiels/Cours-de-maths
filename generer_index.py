import os
from pathlib import Path

# Dossier de base
docs_folder = Path("docs/2025-2026")

# Parcourir tous les dossiers
for niveau_folder in docs_folder.iterdir():
    if not niveau_folder.is_dir():
        continue
    
    for chapitre_folder in niveau_folder.iterdir():
        if not chapitre_folder.is_dir():
            continue
        
        # Ignorer les dossiers qui ne commencent pas par "Chapitre"
        if not chapitre_folder.name.startswith("Chapitre"):
            continue
        
        # Lister les fichiers PDF
        pdfs = list(chapitre_folder.glob("*.pdf"))
        
        if len(pdfs) == 0:
            continue
        
        # Créer le contenu du index.md
        index_path = chapitre_folder / "index.md"
        
        # Récupérer le nom du chapitre
        nom_chapitre = chapitre_folder.name
        
        # Générer le contenu en fonction des fichiers présents
        if "Cours.pdf" in [p.name for p in pdfs] and "TD.pdf" in [p.name for p in pdfs]:
            # Cas normal : deux fichiers séparés
            contenu = f"""# {nom_chapitre}

## 📚 Cours
[📄 Télécharger le cours](Cours.pdf)

## ✏️ Travaux dirigés
[📄 Télécharger les TD](TD.pdf)
"""
        elif "Cours TD.pdf" in [p.name for p in pdfs]:
            # Cas spécial : un seul fichier
            contenu = f"""# {nom_chapitre}

[📄 Télécharger le cours et les TD](Cours%20TD.pdf)
"""
        else:
            # Cas par défaut (au cas où)
            contenu = f"""# {nom_chapitre}

Ressources :
"""
            for pdf in pdfs:
                contenu += f"\n- [📄 {pdf.name}]({pdf.name})"
        
        # Écrire le fichier
        with open(index_path, "w", encoding="utf-8") as f:
            f.write(contenu)
        
        print(f"✅ {index_path}")

print("\n🎉 Tous les index.md ont été générés !")