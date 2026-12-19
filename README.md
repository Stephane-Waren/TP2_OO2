# EDITEUR D'IMAGE

**Auteur :** Stephane Waren Mbianjeu Ndje\
**Numero de DA :** 2455762\
**Github :** https://github.com/Stephane-Waren/TP2_OO2.git

## OBJECTIF DE L'APPLICATION

Mon editeur d'image est une application Qt qui gere l'exportation d'image locale et leur modification sur une copie de
cette a l'aide d'application de filtres divers style photoshop.L'utilisateur pourrait importer des fichiers images d'un
certain type d'extentions (JPEG, PNG,...). L'imae modifier pourrait soit ecraser l'image d'origine ou juste etre
sauvegarder a part de celle-ci. Il peut decider d'aplliquer des filtres en fonctions du rendu a l'ecran qui est en
quelques sortes ephemeres.L'utilisateur pourra choisir d'annuler les dernieres modifications en cours a l'aide d'un
Ctrl+Z.

### FONCTIONNALITES DE L'EDITEUR
L'utilisateur peut:
- **Importer** des imgages;
- **Enregistrer**, **Enregistrer_sous** des images modifiees ;
- **Appliquer des filtres** a une image;
- **Dessiner** sur une image. *NB*: le dessin est aussi un filtre;

### REGLES A RESPECTER

L'utilisateur ne peut :

- Importer des fichiers dont l'extentions est differentes de celles accepter par l'application. Exemple :
  notes_de_cours.pdf;
- Modifier l'image d'origine;
- Le filtre doit etre appliquer et confirmer pour etre appliquer definitivement;
- Un filtre en apercu a la fois;
- Si aucun filtre n'est appliquer en apercu il sera impossible de faire un retour en arriere;
- Depasser les limites fixees par un filtre;
- Il ne peut pas apporter des modifications a une image qui a recu des dessins sans l'avoir appliquer ;

### MAQUETTE D'APPLICATION

![Maquette de l'editeur d'images](src/tp_2/image/maquette.png)

## DIAGRAMME UML

```plantUML
@startuml
skinparam classAttributeIconSize 0


abstract class Filtre {
    -nom:str
    +{abstract} appliquer(image:Image.Image):Image.Image
}

class Luminosite{
    -intensite: int
    +appliquer(image : Image.Image) : Image.Image
}

class NoirEtBlanc{
  +appliquer(image : Image.Image) : Image.Image
}

class Rotation{
  -angle_rotation : int
  +appliquer(image : Image.Image) : Image.Image
}

class EffetMiroir{
  -est_en_vertical : bool
  +appliquer(image : Image.Image) :Image.Image
}

class Contraste{
    -intensite: int
    +appliquer(image : Image.Image) : Image.Image
}

class Dessiner{
    - image : Image.Image
    + appliquer(image : Image.Image) : Image.Image
}

Filtre <|-- Luminosite
Filtre <|-- NoirEtBlanc
Filtre <|-- Rotation
Filtre <|-- EffetMiroir
Filtre <|-- Contraste
Filtre <|-- Dessiner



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
    DESSINER
}

class DonneeEditeur {
    + image_originel : Image.Image
    + chemin_fichier : Path
    + format_image: FormatImage
}

class GestionnaireImage{
    - apercu : Apercu 
    + charger (chemin_fichier : Path| str) : Apercu
    + enregistrer(): None
    + enregistrer_sous(chemin_fichier : Path| str) : None
    -sauvegarder(chemin_fichier : Path| str,image : Image.Image, format_img : FormatImage) : None
    
}
class Apercu{
    -donnee_editeur : DonneeEditeur
    -liste_filtre_appliquer : list[Filtre]
    -filtre_apercu : Filtre | None
    + previsualiser(filtre : Filtre): None
    +confirmer_apercu():None
    +abandonner_apercu():None
    + image_modifier(): Image.Image
    +image_en_apercu():Image.Image
    +annuler_derniere_modification():None
    +restaurer():None
    +previsualiser_dessin(image : Image.Image): None

}
class ImageException{
    +chemin_fichier : Path|None
    +message : str
    
}

class LimiteException{
    +valeur : int|float
    +message : str
}

Apercu"1" --> "1..*" Filtre :utilise
GestionnaireImage  ..>  Apercu : utilise
Apercu "1" --* "1" DonneeEditeur : contient


class View{
    -gestionnaire_image: GestionnaireImage
    -apercu : Apercu
    + init_ui():None
    -creer_menu():None
    -creer_toolbar():None
    +creer_filtre_dialog():str
    -importer():None
    -gerer_affichage():None
    -enregistrer():None
    -enregistrer_sous():None
    -gerer_filtre(type_filtre: TypeFiltre, valeur:int):None
    -appliquer():None
    -annuler():None
    -restaurer():None
    -met_a_jour_statusBar():None
    +closeEvent(event:QCloseEvent):None
    -ouvrir_fenetre_dessin():None   
}

View --> Apercu : utilise
View --> GestionnaireImage : utilise

class ImageView{
    + afficher_image(image : Image.Image): None
    +paintEvent(event:QPaintEvent) : None
}

'Ici les methodes sont privees mais cest pas necessaire
class DessinView{
    -image : Image.Image
    +init_ui():None
    -changer_mode_dessin(mode:str):None
    -choisir_couleur():None
    -modifie_image():None
    +closeEvent(event:QCloseEvent):None
}

class FiltreView{    
    +init_ui():None
    -diminuer_slider(slider:QSlider) -> None
    -augmenter_slider(slider:QSlider)->None
    -envoyer_donnees(type_filtre:TypeFiltre, valeur : int) -> None
    +degriser()->None
    
}
class CanvasWidget{
    -image: Image.Image
    +image_modifier()->Image.Image
    +modifier_epaisseur_stylo(epaisseur : int)->None
    +modifier_couleur_stylo(couleur:QColor)->None
    +modifier_mode_stylo(mode:str)->None
    +paintEvent(event:QPaintEvent) -> None
    +mousePressEvent(event: QMouseEvent)->None
    +mouseMoveEvent(event: QMouseEvent)->None
    +mouseReleaseEvent(event: QMouseEvent)->None
}

DessinView "1" --o "1" View : agrège
FiltreView "1" --o "1" View : agrège
ImageView "1" --o "1" View : agrège
CanvasWidget "1" --o "1" DessinView : agrège




@enduml
```

## INSTALLATION
Pour lancer l'application , l'utilisateur peut suivre les etapes suivantes:

1. Installer ou mettre a jour les dependances de son IDE:
```bash
uv add pyside6 # ajoute les dependances de pyside6 
uv add pytest # pour les test
uv add mypy # pour les verifications de types
```
2. Cloner le depot sur votre machine:
```
git clone lien_du_depot
```
3. Sur pycharm 
```
Executer le fichier main.py qui se trouve dans src\tp_2
```
4. En ligne de commande
```bash
uv run python src/main.py #Pour lancer l'app
uv run pytest  # pour les test
uv run mypy src # pour les verifications de types
```

## FONCTIONNEMENT
Une fois l'application lancee:
- Aucun bouton ne fonctionne car aucune image n'est en apercu ,cela evite quelques message d'erreur ;
- Importer n'importe qu'elle image sur votre pc;
- Vous pouvez voir n filtre en cliquant sur le bouton **Apercu** ou juste en cliquant sur le filtre par exemple NoirEtBlanc;
- Pour enregistrer une modification sur l'image, le filtre doit etre appliquer en cliquant sur **Appliquer**;
- On peut annuler un filtre appliquer ou en apercu a l'aide du bouton **Annuler**;
- On peut aussi restaurer l'image d'origine a l'aide du bouton **Restaurer**
- Le bouton **Dessiner** ouvre une petite interface de dialogue qui permet de dessiner sur une image , puis on peut appuyer sur **Appliquer** ce qui permet de quitter l'interface a l'aide du bouton **fermer** et mettre la nouvelle image en apercu. *NB :* Ce n'est qu'un apercu


