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

### REGLES A RESPECTER

L'utilisateur ne peut :

- Importer des fichiers dont l'extentions est differentes de celles accepter par l'application. Exemple :
  notes_de_cours.pdf;
- Modifier l'image d'origine;
- Le filtre doit etre appliquer et confirmer pour etre appliquer definitivement;
- Un filtre en apercu a la fois;
- Si aucun filtre n'est appliquer en apercu il sera impossible de faire un retour en arriere;
- Depasser les limites fixes d;un filtre;

### MAQUETTE D'APPLICATION

![Maquette de l'editeur d'images](src/tp_2/image/img.png)

## DIAGRAMME UML

```
PlantUML
@startuml
skinparam classAttributeIconSize 0


abstract class Filtre {
  # _nom : str
  + {abstract} appliquer(image : Image) : Image
}

class Luminosite{
  -_intensite: int
  +appliquer(image : Image) : Image
}

class NoirEtBlanc{
  +appliquer(image : Image) : Image
}

class Rotation{
  -_angle_rotation : int
  +appliquer(image : Image) : Image
}

class EffetMiroir{
  -_est_en_vertical : bool
  +appliquer(image : Image) :image
}

class Contraste{
 -_intensite: int
  +appliquer(image : Image) : Image
}

Filtre <|-- Luminosite
Filtre <|-- NoirEtBlanc
Filtre <|-- Rotation
Filtre <|-- EffetMiroir
Filtre <|-- Contraste



enum FormatImage{
    JPEG
    PNG
    WEBP
}

enum TypeFiltre {
    LUMINOSITE
    NOIR_ET_BLANC
    ROTATION
    EFFET_MIROIR
    CONTRASTE
}

class DonneeEditeur {
    - _image_originale : Image
    -_chemin : Path
    - _filtres_appliques : list[Filtre]
    - _filtre_apercu : Filtre
    - _format : FormatImage
    + previsualiser(filtre : Filtre) : None
    + confirmer_apercu() : None
}

class GestionnaireImage{
    -_donnee_editeur : DonneeEditeur
    +charger (chemin)
    +enregistrer_sous (image, chemin, format)
    +enregistrer()
}
class detailsImage{
}

class ImageException{
}

class LimiteException{
}




@enduml
```

