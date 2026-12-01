# EDITEUR D'IMAGE

**Auteur :** Stephane Waren Mbianjeu Ndje\
**Numero de DA :** 2455762\
**Github :** Stephane-Waren\

## OBJECTIF DE L'APPLICATION

Mon editeur d'image est une application Qt qui gere l'exportation d'image locale et leur modification sur une copie de
cette a l'aide d'application de filtres divers style photoshop.L'utilisateur pourrait importer des fichiers images d'un
certain type d'extentions (JPEG, PNG,...). L'imae modifier pourrait soit ecraser l'image d'origine ou juste etre
sauvegarder a part de celle-ci. Il peut decider d'aplliquer des filtres en fonctions du rendu a l'ecran qui est en
quelques sortes ephemeres.L'utilisateur pourra choisir d'annuler les dernieres modifications en cours a l'aide d'un
Ctrl+Z.

### Regles a respecter

L'utilisateur ne peut :

- Importer des fichiers dont l'extentions est differentes de celles accepter par l'application. Exemple :
  notes_de_cours.pdf;
- Modifier l'image d'origine;
- Le filtre doit etre appliquer et confirmer pour etre appliquer definitivement;
- Un filtre en apercu a la fois;
- Si aucun filtre n'est appliquer en apercu il sera impossible de faire un retour en arriere;
- Depasser les limites fixes d;un filtre;

## DIAGRAMME UML

```
PlantUML
@startuml
skinparam classAttributeIconSize 0


abstract class Filtre {
  # _nom : str
  + {abstract} appliquer(image : Image) : Image
}

enum FormatImage{
    JPEG
    PNG
    JPG
    WEBP
    GIF
}

enum TypesFiltre {
    LUMINOSITE
    NOIR_ET_BLANC
    ROTATION
    EFFET_MIROIR
    CONTRASTE
}

class Document {
    - _image_originale : Image
    -_chemin : path
    - _filtres_appliques : list[Filtre]
    - _filtre_apercu : Filtre
    - _format : FormatImage
    + previsualiser(filtre : Filtre) : None
    + confirmer_apercu() : None
}

class GestionnaireImage{
    -_document : Document
    +charger (chemin)
    +sauvegarder_sous (image, chemin, format)
    +sauvegarder()
}



@enduml
```

