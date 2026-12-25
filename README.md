<p align="center"><img src="icone.svg" width="96" alt=""></p>

# Vigie

Avions, hélicoptères, navires, satellites, météo et carte du ciel, sur Android. Sans compte, sans clé, sans publicité. En français et en anglais.

*Vigie tracks planes, helicopters, ships, satellites and weather on Android, with no account and no ads. The app is available in English: it follows your phone's language.*

**[Télécharger Vigie](https://github.com/KevVal/vigie/raw/main/Vigie.apk)** (version et nouveautés dans [version.json](version.json))

## Installer

1. Ouvrez le lien ci-dessus sur votre téléphone, puis touchez le fichier `Vigie.apk` téléchargé.
2. Android demande d'autoriser votre navigateur à installer des applications : acceptez, puis validez.
3. Pour une mise à jour, installez par-dessus l'ancienne version. Vos réglages restent.

Il faut Android 7 ou plus récent. L'application n'est pas sur le Play Store : votre téléphone peut donc afficher un avertissement. Ne l'installez que depuis cette page.

## Ce que fait Vigie

- **Trafic :** avions, hélicoptères et navires, avec trajet, photos en grand, suivis et alertes
- **Filtres :** par type d'appareil, compagnie ou service (militaire, médical, garde-côtes, police, pompiers, NASA)
- **Vues :** carte, globe, vue 3D, cockpit et passerelle, vue AR
- **Météo :** température, vent, pluie, radar, foudre et plus, à superposer
- **Aéroports :** plan, météo, et carte officielle pour la France
- **Catastrophes naturelles :** séismes, tsunamis, volcans, cyclones et inondations, avec les zones touchées et des images satellite récentes
- **Suivi d'actualité :** les derniers titres sur un événement au choix, les sources officielles et des alertes
- **Espace :** ISS, Tiangong et satellites, avec vue 3D rapprochée, prochains passages, lancements de fusées et sites de lancement
- **Carte du ciel :** étoiles, constellations, planètes, galaxies et nébuleuses, en suivant les mouvements du téléphone
- **Univers en 3D :** planètes et lunes avec leur vraie surface, étoiles et galaxies, trous noirs, exoplanètes, astéroïdes et comètes, de 1800 à 2050
- **Photos de l'espace :** galerie de vraies photos (Webb, Hubble, sondes de la NASA)
- **Histoire :** 198 lieux, navires et sous-marins perdus, catastrophes aériennes, accidents spatiaux, cimetières d'avions et de navires
- **Caméras :** vidéos publiques en direct
- **Signalement de bug :** message, photos et vidéo envoyés depuis l'appli, réponse dans l'appli

## À savoir

- Les positions viennent de réseaux de récepteurs, souvent bénévoles. Il peut manquer des appareils, surtout au large.
- Ne pas utiliser pour piloter ni pour naviguer.
- Les catastrophes affichées ne remplacent pas les alertes officielles. En cas de danger, suivez les consignes des autorités.
- Pour le trafic, la météo et l'espace, Vigie ne passe par aucun serveur à elle : le téléphone interroge directement les fournisseurs de données, qui voient donc son adresse IP et la zone affichée. Vos suivis et réglages restent sur le téléphone, sauf les sujets d'actualité suivis : ils sont envoyés à Google Actualités (ou à GDELT en secours) et à Wikipédia pour la recherche.
- Un signalement de bug est envoyé seulement si vous le décidez, à un relais hébergé chez Cloudflare et lu par le responsable de Vigie. Il contient votre message, les photos ou la vidéo choisies, la version de Vigie, le modèle du téléphone et les réglages activés, jamais votre position ni vos suivis. Photos et vidéos sont effacées au bout de 7 jours ; le reste est effacé par le responsable.
- Les titres d'actualité viennent de Google Actualités, pour un usage personnel et non commercial. Les articles s'ouvrent chez leurs éditeurs.
- Une fois par jour, l'application regarde ici si une nouvelle version existe. C'est désactivable dans Réglages.

## Vérifier le fichier

Empreinte SHA-256 du certificat de signature, identique pour toutes les versions :

`0bc6c351a30626054c4a94f344256586c64e1e0992f9aaf455177ce2d4766eb3`

## Sources et licences

Les sources de données sont citées dans l'application (Réglages). Les licences des composants sont dans [LICENCES-TIERS.txt](LICENCES-TIERS.txt).

Le catalogue du ciel (`ciel.json`, dans l'application) est tiré de HYG et d'OpenNGC, et reste partagé sous licence CC BY-SA 4.0.

Les lieux d'histoire sont recoupés avec Wikipédia et Wikidata. Leurs photos viennent de Wikimedia Commons, avec l'auteur et la licence affichés dans l'application.

Les maquettes d'avions viennent de FlightGear, FGMEMBERS et des dépôts [fr24-3d-models](https://github.com/Flightradar24/fr24-3d-models) et [FlightAirMap-3dmodels](https://github.com/Ysurac/FlightAirMap-3dmodels), sous licence GPL v2. Les versions modifiées pour Vigie sont dans [maquettes-3d](maquettes-3d), avec [la licence](maquettes-3d/LICENCE.txt).

Vigie est un projet personnel, sans lien avec Flightradar24, ADS-B Exchange ou VesselFinder.

## Contact

Un bug ou une idée : dans Vigie, Réglages, puis « Signaler un bug ou une idée ». Vous pouvez aussi ouvrir une [issue](https://github.com/KevVal/vigie/issues).
