# -*- coding: utf-8 -*-
from pathlib import Path

path = Path(__file__).with_name("index.html")
html = path.read_text(encoding="utf-8")

repls = [
    ("BS2 AP — Setup", "BS1 AP — Setup"),
    (
        "BioShock 2 Remastered Archipelago client — download, install, and join the community.",
        "BioShock 1 Remastered Archipelago client — download, install, and join the community.",
    ),
    (">BS2 AP<", ">BS1 AP<"),
    ('alt="BioShock 2 AP"', 'alt="BioShock 1 AP"'),
    ("BioShock 2<br><span>Remastered AP</span>", "BioShock 1<br><span>Remastered AP</span>"),
    ("page_id=LechapelierHD.bioshock2ap", "page_id=LechapelierHD.bioshock1ap"),
    ("assets/logo.png?v=3", "assets/logo.png?v=1"),
    ("<strong>BS2 AP Client</strong>", "<strong>BS1 AP Client</strong>"),
    ("<strong>BS2 AP Source code</strong>", "<strong>BS1 AP Source code</strong>"),
    ("<strong>BS2 AP Patch</strong>", "<strong>BS1 AP Patch</strong>"),
    ("bs2ap_lang", "bs1ap_lang"),
    (
        'const CLIENT_DOWNLOAD_URL = "https://github.com/LechapelierHD/BioShock2-AP-site/releases/download/v1.0.0/BS2_AP_Client_1.0.0.zip";',
        'const CLIENT_DOWNLOAD_URL = "https://github.com/LechapelierHD/BioShock-1-Remastered";',
    ),
    ('const CLIENT_VERSION = "1.0.0";', 'const CLIENT_VERSION = "0.2.0";'),
    (
        'const SOURCE_DOWNLOAD_URL = "https://github.com/LechapelierHD/BioShock2-AP-site/releases/download/v1.0.0/BS2_AP_Source_1.0.0.zip";',
        'const SOURCE_DOWNLOAD_URL = "https://github.com/LechapelierHD/BioShock-1-Remastered";',
    ),
    ('const SOURCE_VERSION = "1.0.0";', 'const SOURCE_VERSION = "0.2.0";'),
    (
        'const PATCH_DOWNLOAD_URL = "https://github.com/LechapelierHD/BioShock2-AP-site/releases/download/v1.0.0/bs2ap_patch_1.0.0-alpha.zip";',
        'const PATCH_DOWNLOAD_URL = "";',
    ),
    ('const PATCH_VERSION = "1.0.0-alpha";', 'const PATCH_VERSION = "";'),
    ('title: "BS2 AP — Configuration",', 'title: "BS1 AP — Configuration",'),
    (
        'tagline: "Guide rapide pour le client BioShock 2 Archipelago.",',
        'tagline: "Guide rapide pour le client BioShock 1 Archipelago.",',
    ),
    (
        'client_desc: "Client WPF + pont dinput8.dll + apworld. Installe le mod dans Build\\\\Final.",',
        'client_desc: "Client WPF + dinput8.dll + apworld pour BioShock Remastered.",',
    ),
    (
        'source_desc: "Client C#, pont dinput8 (bs2live) et apworld Python — zip séparé du client.",',
        'source_desc: "Client C#, pont dinput8 (bs1live) et apworld Python — dépôt GitHub.",',
    ),
    (
        'hint_source_ready: "Sources client + DLL + apworld.",',
        'hint_source_ready: "Le code du projet est sur GitHub.",',
    ),
    ('hint_patch_ready: "Patch Use + radar + give.",', 'hint_patch_ready: "Patch prêt.",'),
    (
        'install_p: "Installe <strong>BioShock 2 Remastered</strong> (Steam), télécharge le <strong>client</strong>, lance <code>BioShock 2 AP.exe</code>, puis clique <strong>Installer</strong> le mod.",',
        'install_p: "Installe <strong>BioShock Remastered</strong> (Steam), télécharge le <strong>client</strong>, lance <code>BioShock AP.exe</code>, puis clique <strong>Mettre à jour le mod</strong>.",',
    ),
    (
        'install_hint: "Le client copie dinput8.dll dans Build\\\\Final. Relance le jeu après l’install.",',
        'install_hint: "Le client copie dinput8.dll à côté de BioshockHD.exe (Build\\\\Final). Copie aussi bioshock.apworld dans custom_worlds d’Archipelago.",',
    ),
    (
        'play_p: "<strong>Check</strong> : approche un pickup AP et appuie sur <strong>Use (F/E)</strong> — le check part au serveur.<br><strong>Chapitres</strong> : ouverts par des billets (Adonis → … → Inner Persephone ; Minerva en option).<br><strong>Goal</strong> : recevoir <strong>Escape Rapture</strong> (placé à Inner Persephone).",',
        'play_p: "<strong>Check</strong> : ramasse, fouille et ouvre les coffres — chaque emplacement randomisé part à la room.<br><strong>Goal</strong> : vaincre <strong>Fontaine</strong> (boss final). La victoire est envoyée automatiquement.",',
    ),
    (
        'play_hint: "Le radar du client n’affiche que les checks AP encore ouverts.",',
        'play_hint: "Garde le client ouvert pendant toute la partie. Version alpha : bugs possibles.",',
    ),
    (
        'connect_p: "Génère le multiworld avec Archipelago (jeu <strong>BioShock 2 Remastered</strong>). Dans le client : adresse, nom du slot, mot de passe → <strong>Connecter</strong>.",',
        'connect_p: "Génère le multiworld avec Archipelago (jeu <strong>BioShock Remastered</strong> / YAML Splicer). Dans le client : adresse, nom du slot, mot de passe → <strong>Connecter</strong>.",',
    ),
    (
        'connect_hint: "Exemple : <code>archipelago.gg:38281</code>. Lance le jeu pour que le pont Bs2Live réponde.",',
        'connect_hint: "Exemple : <code>archipelago.gg:12345</code>. Lance BioShock Remastered pour que le pont Bs1Live réponde.",',
    ),
    (
        'bug_hint: "Joignez si possible les logs du client et précisez si le grant / le check Use / le radar est en cause. Serveur : <a href=\\"https://lechapelierhd.github.io/synthetic-shores/\\" target=\\"_blank\\" rel=\\"noopener noreferrer\\">Synthetic Shores</a>.",',
        'bug_hint: "Joignez si possible <code>bs1live.log</code> (dossier Build\\\\Final) et les logs du client. Serveur : <a href=\\"https://lechapelierhd.github.io/synthetic-shores/\\" target=\\"_blank\\" rel=\\"noopener noreferrer\\">Synthetic Shores</a>.",',
    ),
    (
        'meta: "Dossier client : <code>BioShock 2 AP</code> · jeu AP : <code>BioShock 2 Remastered</code> · version <code>1.0.0</code>",',
        'meta: "Dossier client : <code>BS1_AP_Client_0.2.0</code> · jeu AP : <code>BioShock Remastered</code> · version <code>0.2.0</code>",',
    ),
    ('title: "BS2 AP — Setup",', 'title: "BS1 AP — Setup",'),
    (
        'tagline: "Quick guide for the BioShock 2 Archipelago client.",',
        'tagline: "Quick guide for the BioShock 1 Archipelago client.",',
    ),
    (
        'client_desc: "WPF client + dinput8.dll bridge + apworld. Installs the mod into Build\\\\Final.",',
        'client_desc: "WPF client + dinput8.dll + apworld for BioShock Remastered.",',
    ),
    (
        'source_desc: "C# client, dinput8 bridge (bs2live), and Python apworld — separate from the client zip.",',
        'source_desc: "C# client, dinput8 bridge (bs1live), and Python apworld — GitHub repository.",',
    ),
    (
        'hint_source_ready: "Client + DLL + apworld sources.",',
        'hint_source_ready: "The project source is on GitHub.",',
    ),
    (
        'install_p: "Install <strong>BioShock 2 Remastered</strong> (Steam), download the <strong>client</strong>, run <code>BioShock 2 AP.exe</code>, then click <strong>Install</strong> the mod.",',
        'install_p: "Install <strong>BioShock Remastered</strong> (Steam), download the <strong>client</strong>, run <code>BioShock AP.exe</code>, then click <strong>Update mod</strong>.",',
    ),
    (
        'install_hint: "The client copies dinput8.dll into Build\\\\Final. Relaunch the game after install.",',
        'install_hint: "The client copies dinput8.dll next to BioshockHD.exe (Build\\\\Final). Also copy bioshock.apworld into Archipelago custom_worlds.",',
    ),
    (
        'play_p: "<strong>Check</strong>: walk up to an AP pickup and press <strong>Use (F/E)</strong> — the location is sent to the server.<br><strong>Chapters</strong>: unlocked with tickets (Adonis → … → Inner Persephone; optional Minerva).<br><strong>Goal</strong>: receive <strong>Escape Rapture</strong> (placed in Inner Persephone).",',
        'play_p: "<strong>Check</strong>: pick up, loot, and open safes — each randomized location is sent to the room.<br><strong>Goal</strong>: defeat <strong>Fontaine</strong> (final boss). Victory is sent automatically.",',
    ),
    (
        'play_hint: "The client radar only shows still-open AP checks.",',
        'play_hint: "Keep the client open for the whole run. Alpha build: bugs are possible.",',
    ),
    (
        'connect_p: "Generate the multiworld with Archipelago (game <strong>BioShock 2 Remastered</strong>). In the client: address, slot name, password → <strong>Connect</strong>.",',
        'connect_p: "Generate the multiworld with Archipelago (game <strong>BioShock Remastered</strong> / Splicer YAML). In the client: address, slot name, password → <strong>Connect</strong>.",',
    ),
    (
        'connect_hint: "Example: <code>archipelago.gg:38281</code>. Launch the game so the Bs2Live bridge answers.",',
        'connect_hint: "Example: <code>archipelago.gg:12345</code>. Launch BioShock Remastered so the Bs1Live bridge answers.",',
    ),
    (
        'bug_hint: "If possible, attach client logs and say whether grant / Use check / radar is involved. Server: <a href=\\"https://lechapelierhd.github.io/synthetic-shores/\\" target=\\"_blank\\" rel=\\"noopener noreferrer\\">Synthetic Shores</a>.",',
        'bug_hint: "If possible, attach <code>bs1live.log</code> (Build\\\\Final folder) and client logs. Server: <a href=\\"https://lechapelierhd.github.io/synthetic-shores/\\" target=\\"_blank\\" rel=\\"noopener noreferrer\\">Synthetic Shores</a>.",',
    ),
    (
        'meta: "Client folder: <code>BioShock 2 AP</code> · AP game: <code>BioShock 2 Remastered</code> · version <code>1.0.0</code>",',
        'meta: "Client folder: <code>BS1_AP_Client_0.2.0</code> · AP game: <code>BioShock Remastered</code> · version <code>0.2.0</code>",',
    ),
    (
        'id="sourceDownloadBtn" href="#" target="_blank" rel="noopener noreferrer" data-i18n="btn_download"',
        'id="sourceDownloadBtn" href="#" target="_blank" rel="noopener noreferrer" data-i18n="btn_github"',
    ),
    ('btn_download: "Télécharger",', 'btn_download: "Télécharger",\n            btn_github: "GitHub",'),
    ('btn_download: "Download",', 'btn_download: "Download",\n            btn_github: "GitHub",'),
]

missing = []
for old, new in repls:
    if old not in html:
        missing.append(old[:80])
    else:
        html = html.replace(old, new)

path.write_text(html, encoding="utf-8")
print("done")
print("missing:", len(missing))
for m in missing:
    print(" -", m)
# leftover BS2 refs
left = [line.strip() for line in html.splitlines() if "BS2" in line or "BioShock 2" in line or "bs2" in line.lower()]
print("leftover:", len(left))
for line in left[:20]:
    print(" |", line[:140])
