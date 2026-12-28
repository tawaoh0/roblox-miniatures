#!/usr/bin/env python3
"""Assemble des prompts de miniatures Roblox. Sans dépendance.

prompt.py --scenes GENRE [GENRE]     liste courte des scènes
prompt.py --styles [GENRE]           styles visuels par genre
prompt.py -o FICHIER.md < demande    écrit les prompts complets (JSON sur l'entrée standard)
prompt.py --copier FICHIER.md N      copie le prompt N dans le presse-papiers
"""
import json, os, re, subprocess, sys

ICI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BACON = "a classic blocky Roblox avatar: shiny brown wavy bacon-style hair, light grey blocky head, arms and hands, open black jacket over a blue t-shirt, dark jeans, light grey shoes"
CORPS = "ROBLOX BODY (most important rule): every human character is a Roblox avatar drawn in this style. Arms and legs are straight rectangular blocks, the torso is a simple box, the head is a rounded block. Each hand is just the plain square end of the block arm: no fingers, no thumb, no nails, no knuckles. Weapons are held against this square block hand. No realistic anatomy, no detailed muscles: chest and muscles are only painted flat on the box torso. Only the face, hair and clothes are detailed. If an attached image shows fingers or realistic arms, do not copy them: replace them with Roblox block arms."
STYLES = {
    "roblox": "Typical popular Roblox game thumbnail, clean 3D render of blocky Roblox characters and simple objects, smooth plastic look, soft studio light, very bright saturated colors, thin white outline around the main elements.",
    "pixel": "Clean high-quality pixel art, visible chunky pixels, limited saturated palette, thick white sticker outline with a thin dark edge around each element.",
    "anime": "Explosive anime key visual, sharp cel shading, thick black outlines, dramatic rim light, strong glow in one single color, deep blacks, extremely saturated colors.",
    "cartoon": "Bold 2D cartoon illustration, thick clean outlines, exaggerated expressions, flat saturated colors with simple two-tone shading.",
}
SOMBRES = {"nuit", "lave", "toxique"}


def lire(*p):
    with open(os.path.join(ICI, "references", *p), encoding="utf-8") as f:
        return f.read()


def lumieres():
    return dict(re.findall(r"^- (\w+) : `(.+)`$", lire("variantes.md").split("## Lieux")[0], re.M))


def styles():
    """{genre: {"vu", "heros", "1", "2"}} depuis references/styles.md."""
    res = {}
    for bloc in re.split(r"^## ", lire("styles.md"), flags=re.M)[1:]:
        champ = lambda motif: (re.search(motif, bloc, re.M) or [None, ""])[1]
        res[bloc.split("\n")[0].strip()] = {"vu": champ(r"^Vu : (.+)$"), "heros": champ(r"^- Héros : (.+)$"),
                                            **dict(re.findall(r"^- (\d) : `(.+)`$", bloc, re.M))}
    return res


def lister_styles(genres):
    st = styles()
    for g in genres or st:
        if g not in st:
            sys.exit(f"Genre inconnu : {g}. Possibles : {' '.join(st)}")
        print(f"{g} : {st[g]['vu']}")
        if genres:
            print("".join(f"  {g}/{n} : {st[g][n]}\n" for n in "12"), end="")


def choisir_style(demande, genre, alertes):
    """Renvoie (rendu, héros du genre). demande : nom général, genre, genre/2 ou description libre."""
    st = styles()
    if demande in STYLES:
        return STYLES[demande], ""
    nom, _, n = (demande or genre).partition("/")
    if nom in st:
        if (n or "1") not in "12":
            sys.exit(f"Style inconnu : {demande}. Possibles : {nom}/1 {nom}/2")
        return st[nom][n or "1"], st[nom]["heros"]
    if demande:
        return demande, ""
    alertes.append("pas de genre : style roblox général")
    return STYLES["roblox"], ""


def scenes(genre):
    chemin = os.path.join(ICI, "references", "scenes", genre + ".md")
    if not os.path.exists(chemin):
        dispo = sorted(f[:-3] for f in os.listdir(os.path.dirname(chemin)) if f.endswith(".md"))
        sys.exit(f"Genre inconnu : {genre}. Possibles : {' '.join(dispo)}")
    res = {}
    for bloc in re.split(r"^## ", lire("scenes", genre + ".md"), flags=re.M)[1:]:
        m = re.match(r"(\d+)\. (.+)\n(.+)", bloc)
        champ = lambda nom: (re.search(rf"^- {nom} : (.+)$", bloc, re.M) or [None, ""])[1]
        t = champ("Texte")
        res[m[1]] = dict(titre=m[2], idee=m[3], scene=champ("Scène"), vide=champ(r"Sans héros \(à poser après\)"),
                         texte="" if t == "aucun" else t, lumiere=champ("Lumière"))
    return res


def lister(genres):
    for g in genres:
        for n, s in scenes(g).items():
            trous = " ; ".join(f"{a}={b}" for a, b in re.findall(r"\{([VEWF]):([^}]+)\}", s["scene"]))
            print(f"{g}/{n} {s['titre']} : {s['idee']} [{trous or '-'}]{' (sans héros possible)' if s['vide'] else ''}")


def assembler(d, im, lum):
    """Renvoie (titre, idée, scène courte, prompt, alertes)."""
    alertes, base, genre = [], {}, ""
    if im.get("base"):
        genre, _, n = im["base"].partition("/")
        base = scenes(genre).get(n) or sys.exit(f"Scène inconnue : {im['base']}")
    poser = im.get("sans_heros")
    scene = im.get("scene") or (base.get("vide") if poser else base.get("scene"))
    if not scene:
        sys.exit(f"« {im.get('titre', im.get('base', '?'))} » : pas de scène" + (" sans héros" if poser else ""))

    def trou(m):
        if im.get(m[1]):
            v = im[m[1]]
            debut = m.start() == 0 or re.search(r"[.:] $", scene[:m.start()])
            return v[0].upper() + v[1:] if debut else v
        alertes.append(f"{m[1]} garde l'exemple « {m[2]} » : existe-t-il dans le jeu ?")
        return m[2]
    scene = re.sub(r"\{([VEWF]):([^}]+)\}", trou, scene)
    courte = scene
    for nom, desc in d.get("objets", {}).items():
        scene = scene.replace("{" + nom + "}", desc)
    if re.search(r"[{}\[\]]", scene):
        alertes.append("accolade ou crochet restant dans la scène")

    icone = im.get("format") == "icone"
    cle = im.get("lumiere") or base.get("lumiere") or "azur"
    if cle not in lum:
        alertes.append(f"lumière « {cle} » inconnue, prise telle quelle")
    sombre = cle in SOMBRES or genre in ("horreur", "survie")
    texte = im.get("texte", "" if icone else base.get("texte", ""))
    if im.get("texte") and len(texte.split()) > 3:
        alertes.append("texte de plus de 3 mots")
    if d.get("genre") and d["genre"] not in styles():
        sys.exit(f"Genre inconnu : {d['genre']}. Possibles : {' '.join(styles())}")
    rendu, heros = choisir_style(im.get("style") or d.get("style") or "", d.get("genre") or genre, alertes)
    fond = im.get("fond") or ("plain bright color" if icone else "only what the scene describes")

    L = [f"Create a professional Roblox game {'icon, square 1:1, 1024x1024' if icone else 'thumbnail, 16:9, 1920x1080'}, for a game about: {d['pitch'].rstrip('.')}.",
         f"Scene: {scene}"]
    if poser:
        L.append(f"Do not draw any main character: I will add mine afterwards. Keep a clear empty space {poser}, with visible ground under it and soft even light.")
    elif re.search(r"\bhero\b", scene):
        L.append(f"The hero: {(d.get('heros') or heros or BACON).rstrip('.')}.")
    if im.get("camera"):
        L.append(f"Camera: {im['camera']}.")
    L.append(f"Background: {fond}{'' if icone else ', simple and slightly blurred so that the main subject stands out'}.")
    L.append(f"Light and colors: {lum.get(cle, cle)}. Strong contrast between the subject and the background, warm colors against cool colors. "
             + ("Dark mood, but the subject itself stays bright and readable." if sombre else "Bright, saturated image, never dull or murky."))
    L.append("Style: " + rendu)
    if d.get("corps") != "libre" and im.get("corps") != "libre":
        L.append(CORPS)
    L.append(f'Text: only "{texte}", in huge chunky rounded letters, white to yellow, very thick dark outline, slightly tilted, about 5% of the image, in the emptiest area, never over a face, perfectly spelled. No other words.'
             if texte else "No text at all, no letters, no numbers.")
    L.append("If images are attached, they show the real characters and objects of the game: keep their recognizable shapes, colors and outfits, but redraw them in the style described above.")
    non = [] if re.search(r"spark|lightning|ember|explo", scene, re.I) else ["no sparks or lightning everywhere"]
    non.append("no small details")
    if not re.search(r"crowd|circle of|horde|dozens|rows of|three |twelve|workers|customers", scene, re.I):
        non.append("no extra characters")
    n = ", ".join(non)
    L.append(f"VERY SIMPLE: one single idea, {'one subject only' if icone else 'three elements at most'}, main subject gigantic (it fills almost half of the image), strong and readable emotion, understood in one second on a phone. {n[0].upper() + n[1:]}. "
             "Original characters and creatures, not from any existing anime, film or game. No logo, no watermark, no game interface, no frame."
             + ("" if icone else " Nothing important in the bottom 12% or at the very edges."))
    return im.get("titre") or base.get("titre", "Miniature"), im.get("idee") or base.get("idee", ""), courte, "\n".join(L), alertes


def ecrire(sortie):
    try:
        d = json.load(sys.stdin)
        d["pitch"], d["images"]
    except (ValueError, KeyError, TypeError) as e:
        sys.exit(f"Demande illisible (il faut du JSON avec pitch et images) : {e}")
    racine, ext = os.path.splitext(sortie)
    i = 2
    while os.path.exists(sortie):
        sortie, i = f"{racine}-{i}{ext}", i + 1
    lum = lumieres()
    o = [f"# {d.get('jeu', 'Jeu')} : prompts de miniatures\n\nUne nouvelle conversation par image."]
    for k, im in enumerate(d["images"], 1):
        titre, idee, scene, prompt, alertes = assembler(d, im, lum)
        joindre = f"\nÀ joindre : {im['joindre']}" if im.get("joindre") else ""
        o.append(f"## {k}. {titre}\n{idee}{joindre}\n\n```text\n{prompt}\n```")
        print(f"{k}. {titre} : {scene}")
        for a in alertes:
            print(f"   ! {a}")
    if os.path.dirname(sortie):
        os.makedirs(os.path.dirname(sortie), exist_ok=True)
    with open(sortie, "w", encoding="utf-8") as f:
        f.write("\n\n".join(o) + "\n")
    print("Écrit :", sortie)


def copier(fichier, n):
    blocs = re.findall(r"```text\n(.*?)\n```", open(fichier, encoding="utf-8").read(), re.S)
    if not n.isdigit() or not 1 <= int(n) <= len(blocs):
        sys.exit(f"Choisis un numéro entre 1 et {len(blocs)}")
    for cmd in (["pbcopy"], ["clip"], ["wl-copy"], ["xclip", "-selection", "clipboard"]):
        try:
            subprocess.run(cmd, input=blocs[int(n) - 1].encode("utf-16" if cmd[0] == "clip" else "utf-8"), check=True)
            return print(f"Prompt {n} copié")
        except (OSError, subprocess.CalledProcessError):
            pass
    sys.exit("Pas de presse-papiers ici")


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) >= 2 and a[0] == "--scenes": lister(a[1:])
    elif a and a[0] == "--styles": lister_styles(a[1:])
    elif len(a) == 2 and a[0] == "-o": ecrire(a[1])
    elif len(a) == 3 and a[0] == "--copier": copier(a[1], a[2])
    else: sys.exit(__doc__)
