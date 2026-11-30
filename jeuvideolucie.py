
import pygame

pygame.init()

# FENÊTRE DU JEU
LARGEUR_ECRAN = 1280
HAUTEUR_ECRAN = 720

fenetre = pygame.display.set_mode((LARGEUR_ECRAN, HAUTEUR_ECRAN))
pygame.display.set_caption("Jeu NSI")

horloge = pygame.time.Clock()


# PERSONNAGE

largeur_personnage = 50
longueur_personnage = 100
vitesse = 10

sol_y = HAUTEUR_ECRAN-longueur_personnage

# x = 640 / y=360
x = 0
y = sol_y

# VIE
vie_max = 100
vie_actuelle = 100

dernier_degat_temps = 0
delai_invincibilite = 1000

# CLASSE OBJET
class Objet:
    def __init__(self, x, y, largeur, longueur, image):
        self.x = x
        self.y = y
        self.largeur = largeur
        self.longueur = longueur
        self.image = image
        self.vitesse = 3

    def draw(self):
        image_redimensionnee = pygame.transform.scale(self.image,(self.largeur, self.longueur))
        fenetre.blit(image_redimensionnee,(self.x, self.y))

    def move(self):
        self.x += self.vitesse

        # Rebond à droite
        if self.x + self.largeur >= LARGEUR_ECRAN:
            self.x = LARGEUR_ECRAN - self.largeur
            self.vitesse = -abs(self.vitesse)

        # Rebond à gauche
        if self.x <= 0:
            self.x = 0
            self.vitesse = abs(self.vitesse)

# CHARGEMENT DE L'ENNEMI
try:
    image_ennemi = pygame.image.load(
        "C:/Users/lucie/Documents/jeuvideo/crabeau.png.png"
    ).convert_alpha()

except (pygame.error, FileNotFoundError):
    image_ennemi = pygame.Surface((275, 183))
    image_ennemi.fill((255, 0, 0))

ennemiX = LARGEUR_ECRAN - 100
ennemiY = 400

#objet_test = Objet(320, 180, 50, 50, image_ennemi)
objet_test = Objet(ennemiX, ennemiY, 275, 183, image_ennemi)


# BARRE DE VIE
def dessiner_barre_de_vie(surface, x, y, vie, vie_max):
    if vie_max <= 0:
        return
    vie = max(0, min(vie, vie_max))
    largeur_barre = 200
    hauteur_barre = 25

    pourcentage = vie / vie_max
    largeur_verte = int(largeur_barre * pourcentage)

    if pourcentage > 0.5:
        couleur = (0, 255, 0)
    elif pourcentage > 0.2:
        couleur = (255, 165, 0)
    else:
        couleur = (255, 0, 0)

    # Fond
    pygame.draw.rect(surface,(50, 0, 0),(x, y, largeur_barre, hauteur_barre))

    # Vie restante
    pygame.draw.rect(surface,couleur,(x, y, largeur_verte, hauteur_barre))

    # Bordure
    pygame.draw.rect(surface,(0, 0, 0),(x, y, largeur_barre, hauteur_barre),2)


# BOUCLE PRINCIPALE
jeu = True

police = pygame.font.Font(None, 28)
police_game_over = pygame.font.Font(None, 80)

gravite = 1.5
au_sol = True

while jeu:

    horloge.tick(100)

    # Événements
    for evenement in pygame.event.get():
        if evenement.type == pygame.QUIT:
            jeu = False

    if not jeu:
        break

    # Fond blanc
    fenetre.fill((255, 255, 255))

    # DÉPLACEMENT DU JOUEUR
    touches = pygame.key.get_pressed()

    if touches[pygame.K_LEFT]:
        x -= vitesse

    if touches[pygame.K_RIGHT]:
        x += vitesse

    if touches[pygame.K_UP]:
        y -= vitesse
        #au_sol = False

    if touches[pygame.K_DOWN]:
        y += vitesse

    if touches[pygame.K_SPACE] and au_sol:
        y -= (vitesse*2)

    #vitesse += gravite
    y += gravite

    # Empêcher de sortir de l'écran
    x = max(0, min(x, LARGEUR_ECRAN - largeur_personnage))
    y = max(0, min(y, HAUTEUR_ECRAN - longueur_personnage))

    if y >= sol_y:
        y = sol_y
        au_sol = True

    # Rectangle du joueur
    rect_joueur = pygame.Rect(x,y,largeur_personnage,longueur_personnage)


    # DÉPLACEMENT DE L'ENNEMI
    objet_test.move()
    objet_test.draw()

    # Création du rectangle de l'ennemi
    rect_ennemi = pygame.Rect(objet_test.x,objet_test.y,objet_test.largeur,objet_test.longueur)


    # COLLISION
    if rect_joueur.colliderect(rect_ennemi):
        temps_actuel = pygame.time.get_ticks()
        if (temps_actuel - dernier_degat_temps>= delai_invincibilite):
            vie_actuelle = max(0, vie_actuelle - 10)

            dernier_degat_temps = temps_actuel
            print(f"Collision ! Vie restante : {vie_actuelle}")

    # AFFICHAGE DU JOUEUR
    pygame.draw.rect(
fenetre,(0, 0, 0), rect_joueur)

    # BARRE DE VIE
    dessiner_barre_de_vie(fenetre,20,20,vie_actuelle,vie_max)

    texte_vie = police.render(f"Vie : {vie_actuelle}/{vie_max}",True,(0, 0, 0))
    fenetre.blit(texte_vie, (20, 50))


    # GAME OVER
    if vie_actuelle <= 0:
        texte_game_over = police_game_over.render("GAME OVER",True,(255, 0, 0))

        rect_texte = texte_game_over.get_rect(center=( LARGEUR_ECRAN // 2,HAUTEUR_ECRAN // 2))

        fenetre.blit(texte_game_over,rect_texte)
    txt_coord = police.render( f"x={x} - y={y}",True,(255, 0, 0) )
    fenetre.blit(txt_coord, (500, 50))

    # Actualisation de l'écran
    pygame.display.flip()

pygame.quit()
