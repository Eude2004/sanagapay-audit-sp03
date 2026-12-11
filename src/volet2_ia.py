"""
Volet 2 — IA et données.

Calcule et produit :
  - onglet 'Cloud'        : entraînement, rythme réel, stockage, coût
  - onglet 'Modele_fraude' : notation, alertes, précision, coût par requête
  - onglet 'Donnees'      : sauvegardes, journaux, débogage

Sortie : met à jour output/calculs.xlsx (ajout des onglets).

Usage :
    python -m src.volet2_ia
"""

from pathlib import Path
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side


# ============================================================
# 0. CONSTANTES (extraites des pièces P04, P07, P08, P09, P10, P13)
# ============================================================

# --- P08 : Facture cloud (mois, exécutions, h-GPU, To-mois, EUR HT) ---
FACTURE_CLOUD = [
    ("janvier",    32, 896, 54.0, 2820),
    ("février",    30, 840, 54.8, 2662),
    ("mars",       31, 868, 55.6, 2747),
    ("avril",      30, 840, 56.4, 2670),
    ("mai",        31, 868, 57.2, 2755),
    ("juin",       31, 868, 58.0, 2759),
    ("juillet",    31, 868, 58.8, 2763),
    ("août",       31, 868, 59.6, 2767),
    ("septembre",  31, 868, 60.4, 2771),
    ("octobre",    30, 840, 61.2, 2694),
    ("novembre",   31, 868, 62.0, 2780),
    ("décembre",   31, 868, 62.8, 2784),
]

# --- P10 : Statistiques 2025 ---
OPERATIONS_2025 = {
    "transferts":         87_528_256,
    "retraits":           55_281_006,
    "depots":             41_460_752,
    "paiements_marchands": 27_640_502,
    "paiements_factures": 18_427_002,
    "consultations_solde": 157_597_973,
    "requetes_notees":    387_935_491,
}

# --- P07 : Modèle de fraude ---
MODELE = {
    "taux_alerte_pct": 2.1,
    "precision_pct": 7.0,
    "rappel_pct": 81.0,
    "serveurs_dedies": 4,
    "puissance_serveurs_w": 1563,   # P04 : 4 serveurs fraude = 1 563 W
    "latence_ms": 38,
}

# --- P13 : DSI ---
DSI = {
    "rappels_mois": 23_900,
    "liberation_heures": 24,
}

# --- P09 : Sauvegardes et journaux ---
SAUVEGARDE = {
    "duree_politique_jours": 45,
    "volume_utilise_to": 463,     # P04 : baie de sauvegarde
    "taille_base_to": 10.5,       # P04 : base du grand livre
    "capacite_baie_to": 480,
}
JOURNAUX = {
    "volume_go_jour": 153,
    "duree_depuis": 2019,
    "volume_utilise_to": 154,     # P04 : baie d'archives SIEM
    "capacite_baie_to": 400,
    "part_debogage_pct": 50.0,    # P13 : "un peu plus de la moitié"
}

# --- Constantes ---
HEURES_AN = 8760
PUE_CLOUD = 1.2                # P08
PUISSANCE_GPU_KW = 0.4         # P08 : accélérateur 80 Go, 400 W
INTENSITE_ALLEMAGNE = 415 / 1000   # kgCO2e/kWh (Francfort, mix 2025)
FACTEUR_GAZOLE_CENTRAL = 3.16       # kgCO2e/L
PUISSANCE_IT_DOUALA_W = 19_357     # cf. Volet 1
PUE_DOUALA = 2.18                  # cf. Volet 1
CAPACITE_BAIE_SAUVEGARDE_TO = 480
CAPACITE_BAIE_SIEM_TO = 400
NB_JOURS_AN = 365


# ============================================================
# 1. CALCULS
# ============================================================

def totaux_cloud():
    """Somme des colonnes P08."""
    executions = sum(e for _, e, _, _, _ in FACTURE_CLOUD)
    heures_gpu = sum(h for _, _, h, _, _ in FACTURE_CLOUD)
    stockage = sum(s for _, _, _, s, _ in FACTURE_CLOUD)
    cout = sum(c for _, _, _, _, c in FACTURE_CLOUD)
    return {
        "executions": executions,
        "heures_gpu": heures_gpu,
        "stockage_to_mois": stockage,
        "cout_eur": cout,
    }


def empreinte_entrainement():
    """Émissions de l'entraînement cloud (tCO2e), 3 scénarios."""
    t = totaux_cloud()
    # Énergie GPU
    kwh_gpu = t["heures_gpu"] * PUISSANCE_GPU_KW
    # × PUE pour avoir énergie totale du datacenter
    kwh_total = kwh_gpu * PUE_CLOUD
    # Émissions
    central = kwh_total * INTENSITE_ALLEMAGNE / 1000
    # Fourchettes
    bas = kwh_total * (300 / 1000) / 1000 * 1000  # 300 g/kWh
    haut = kwh_total * (420 / 1000) / 1000 * 1000
    return {
        "kwh_gpu": kwh_gpu,
        "kwh_total": kwh_total,
        "bas": kwh_total * 0.300 / 1000,
        "central": central,
        "haut": kwh_total * 0.420 / 1000,
    }


def rythme_entrainement():
    """Compare le rythme réel (P08) au rythme annoncé (P07)."""
    t = totaux_cloud()
    executions_reelles = t["executions"]
    executions_annoncees = 52  # hebdo
    ratio = executions_reelles / executions_annoncees
    # Économie si on revenait à l'hebdomadaire
    h_gpu_hebdo = 52 * 28  # 28 h-GPU / entraînement (P07)
    h_gpu_reel = t["heures_gpu"]
    h_gpu_economisees = h_gpu_reel - h_gpu_hebdo
    kwh_economises = h_gpu_economisees * PUISSANCE_GPU_KW * PUE_CLOUD
    tco2_economises = kwh_economises * INTENSITE_ALLEMAGNE / 1000
    # Coût économisé : proportionnel aux heures-GPU
    cout_total = t["cout_eur"]
    cout_economise = cout_total * h_gpu_economisees / h_gpu_reel
    return {
        "executions_reelles": executions_reelles,
        "executions_annoncees": executions_annoncees,
        "ratio": ratio,
        "h_gpu_hebdo": h_gpu_hebdo,
        "h_gpu_economisees": h_gpu_economisees,
        "kwh_economises": kwh_economises,
        "tco2_economises": tco2_economises,
        "cout_economise_eur": cout_economise,
    }


def cout_notation():
    """Énergie et émissions de la notation de fraude (4 serveurs)."""
    kwh_it = MODELE["puissance_serveurs_w"] * HEURES_AN / 1000
    kwh_total = kwh_it * PUE_DOUALA
    tco2_usage = kwh_total * 226 / 1000 / 1000  # 226 g/kWh → t

    # Fabrication amortie des 4 serveurs (Boavizta, 900 kgCO2e/serveur, 5 ans)
    # + baie de stockage principal (2 400 W → 2 serveurs équivalents)
    nb_serveurs_equiv = MODELE["serveurs_dedies"] + 1  # 4 serveurs + 1 baie
    fabrication_kg = nb_serveurs_equiv * 900
    tco2_fabrication = fabrication_kg / 1000 / 5  # tCO2e/an sur 5 ans

    tco2_total = tco2_usage + tco2_fabrication

    # Coût par requête
    requetes = OPERATIONS_2025["requetes_notees"]
    wh_par_requete = kwh_total * 1000 / requetes
    gco2_par_requete = tco2_total * 1_000_000 / requetes
    part_soldes = OPERATIONS_2025["consultations_solde"] / requetes
    tco2_soldes = tco2_total * part_soldes
    return {
        "kwh_it": kwh_it,
        "kwh_total": kwh_total,
        "tco2_usage": tco2_usage,
        "tco2_fabrication": tco2_fabrication,
        "tco2": tco2_total,
        "wh_par_requete": wh_par_requete,
        "gco2_par_requete": gco2_par_requete,
        "part_soldes": part_soldes,
        "tco2_soldes": tco2_soldes,
        "requetes": requetes,
    }
    """Énergie et émissions de la notation de fraude (4 serveurs)."""
    kwh_it = MODELE["puissance_serveurs_w"] * HEURES_AN / 1000
    kwh_total = kwh_it * PUE_DOUALA
    tco2 = kwh_total * 226 / 1000 / 1000  # 226 g/kWh → t
    # Coût par requête
    requetes = OPERATIONS_2025["requetes_notees"]
    wh_par_requete = kwh_total * 1000 / requetes  # Wh
    gco2_par_requete = tco2 * 1_000_000 / requetes  # g
    # Part des soldes
    part_soldes = OPERATIONS_2025["consultations_solde"] / requetes
    tco2_soldes = tco2 * part_soldes
    return {
        "kwh_it": kwh_it,
        "kwh_total": kwh_total,
        "tco2": tco2,
        "wh_par_requete": wh_par_requete,
        "gco2_par_requete": gco2_par_requete,
        "part_soldes": part_soldes,
        "tco2_soldes": tco2_soldes,
        "requetes": requetes,
    }


def alertes_et_fraudes():
    """Analyse des alertes du modèle."""
    # Opérations financières uniquement (sans soldes)
    ops = sum(v for k, v in OPERATIONS_2025.items()
              if k not in ("consultations_solde", "requetes_notees"))
    # Alertes = 2,1 % des opérations
    alertes_mois = ops / 12 * MODELE["taux_alerte_pct"] / 100
    # Précision 7 % → vraies fraudes
    vraies_fraudes = alertes_mois * MODELE["precision_pct"] / 100
    fausses_alertes = alertes_mois - vraies_fraudes
    # Rappel 81 % → fraudes ratées
    fraudes_totales = vraies_fraudes / (MODELE["rappel_pct"] / 100)
    fraudes_ratees = fraudes_totales - vraies_fraudes
    # Rappels DSI
    rappels = DSI["rappels_mois"]
    alertes_non_traitees = alertes_mois - rappels
    # Fraudes libérées (hypothèse : même taux que la précision)
    # Sur les alertes NON rappelées, seules 7% sont de vraies fraudes
    fraudes_liberees_min = alertes_non_traitees * MODELE["precision_pct"] / 100
    fraudes_liberees_max = alertes_non_traitees * (MODELE["rappel_pct"] / 100)
    return {
        "ops_an": ops,
        "alertes_mois": alertes_mois,
        "vraies_fraudes_mois": vraies_fraudes,
        "fausses_alertes_mois": fausses_alertes,
        "fraudes_totales_mois": fraudes_totales,
        "fraudes_ratees_mois": fraudes_ratees,
        "rappels_mois": rappels,
        "alertes_non_traitees_mois": alertes_non_traitees,
        "fraudes_liberees_min": fraudes_liberees_min,
        "fraudes_liberees_max": fraudes_liberees_max,
    }


def analyse_sauvegardes():
    """Sauvegardes : volume vs politique."""
    volume = SAUVEGARDE["volume_utilise_to"]
    base = SAUVEGARDE["taille_base_to"]
    # Nombre de "pleins" équivalents (chaque sauvegarde complète = 1 plein)
    pleins = volume / base
    # 45 jours = ~6,4 semaines → 6 sauvegardes complètes + 39 incrémentales
    # Hypothèse incrémentale : 2 % du plein
    attendu_pleins = 6 + 39 * 0.02  # 6,78 pleins
    attendu_to = attendu_pleins * base
    exces = volume - attendu_to
    # Durée estimée : 1 plein/semaine + 6 incrémentales de 2 %
    # → 1 semaine = 1 + 6×0.02 = 1.12 pleins
    semaines = pleins / 1.12
    saturation = volume / SAUVEGARDE["capacite_baie_to"] * 100
    return {
        "volume": volume,
        "base": base,
        "pleins": pleins,
        "semaines_estimees": semaines,
        "attendu_to": attendu_to,
        "exces_to": exces,
        "saturation_pct": saturation,
    }
    """Sauvegardes : volume vs politique."""
    volume = SAUVEGARDE["volume_utilise_to"]
    base = SAUVEGARDE["taille_base_to"]
    # Nombre de "pleins" équivalents
    pleins = volume / base
    # Durée estimée : 1 plein/semaine + incrémentales
    # Hypothèse : 1 plein/semaine + 6 incrémentales de 2 % du plein
    # → 1 semaine = 1 + 6×0.02 = 1.12 pleins
    semaines = pleins / 1.12
    # 45 jours = 6,43 semaines
    attendu = 45 / 7 * 1.12  # pleins attendus
    exces = volume - attendu * base
    # Saturation
    saturation = volume / SAUVEGARDE["capacite_baie_to"] * 100
    return {
        "volume": volume,
        "base": base,
        "pleins": pleins,
        "semaines_estimees": semaines,
        "attendu_to": attendu * base,
        "exces_to": exces,
        "saturation_pct": saturation,
    }


def analyse_journaux():
    """Journaux : volume vs capacité, part du débogage."""
    volume_go = JOURNAUX["volume_go_jour"]
    volume_an_to = volume_go * NB_JOURS_AN / 1000
    # Depuis 2019 (7 ans)
    annees = 2026 - 2019
    volume_cumule_to = volume_an_to * annees
    # Volume utilisé réel
    utilise = JOURNAUX["volume_utilise_to"]
    # Part du débogage
    debogage_go = volume_go * JOURNAUX["part_debogage_pct"] / 100
    # Durée réelle couverte par le volume utilisé
    duree_reelle_ans = utilise / volume_an_to
    # Saturation
    saturation = utilise / JOURNAUX["capacite_baie_to"] * 100
    return {
        "volume_go_jour": volume_go,
        "volume_an_to": volume_an_to,
        "volume_cumule_to": volume_cumule_to,
        "utilise": utilise,
        "duree_reelle_ans": duree_reelle_ans,
        "debogage_go_jour": debogage_go,
        "saturation_pct": saturation,
    }


# ============================================================
# 2. GÉNÉRATION DES ONGLETS
# ============================================================

def _styles():
    return {
        "header_font": Font(bold=True, color="FFFFFF"),
        "header_fill": PatternFill("solid", fgColor="1F4E79"),
        "section_font": Font(bold=True, size=11, color="1F4E79"),
        "section_fill": PatternFill("solid", fgColor="DDEBF7"),
        "warn_fill": PatternFill("solid", fgColor="FFE699"),
        "border": Border(
            left=Side(style="thin", color="BFBFBF"),
            right=Side(style="thin", color="BFBFBF"),
            top=Side(style="thin", color="BFBFBF"),
            bottom=Side(style="thin", color="BFBFBF"),
        ),
        "center": Alignment(horizontal="center", vertical="center"),
    }


def _ajoute_ou_remplace(wb, nom):
    if nom in wb.sheetnames:
        del wb[nom]
    return wb.create_sheet(nom)


def onglet_cloud(wb):
    st = _styles()
    ws = _ajoute_ou_remplace(wb, "Cloud")
    ws["A1"] = "Volet 2 — Cloud (entraînement et stockage)"
    ws["A1"].font = Font(bold=True, size=13, color="1F4E79")
    ws["A2"] = "Sources : P08 (facture), P07 (fiche modèle), P04 (stockage local), P13"
    ws["A2"].font = Font(italic=True, size=10)

    t = totaux_cloud()
    em = empreinte_entrainement()
    ry = rythme_entrainement()

    r = 4
    ws.cell(row=r, column=1, value="1. Entraînement (P08)").font = st["section_font"]
    ws.cell(row=r, column=1).fill = st["section_fill"]
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=3)
    r += 1
    lignes = [
        ("Exécutions facturées 2025", f"{t['executions']}", "P08, page 1"),
        ("Heures-GPU facturées", f"{t['heures_gpu']:,} h-GPU", "P08, page 1"),
        ("h-GPU par exécution", f"{t['heures_gpu']/t['executions']:.1f}", "cohérent P07 (28 h)"),
        ("Énergie GPU", f"{em['kwh_gpu']:,.0f} kWh", f"× {PUISSANCE_GPU_KW*1000:.0f} W"),
        ("Énergie totale (PUE {:.1f})".format(PUE_CLOUD),
         f"{em['kwh_total']:,.0f} kWh", "× PUE"),
        ("Émissions bas", f"{em['bas']:.2f} t", "300 g/kWh"),
        ("Émissions central", f"{em['central']:.2f} t", "350 g/kWh"),
        ("Émissions haut", f"{em['haut']:.2f} t", "420 g/kWh"),
        ("Coût total 2025", f"{t['cout_eur']:,} € HT", "P08"),
    ]
    for label, val, source in lignes:
        ws.cell(row=r, column=1, value=label).border = st["border"]
        ws.cell(row=r, column=2, value=val).border = st["border"]
        ws.cell(row=r, column=3, value=source).border = st["border"]
        r += 1

    r += 1
    ws.cell(row=r, column=1, value="2. Rythme réel vs annoncé").font = st["section_font"]
    ws.cell(row=r, column=1).fill = st["section_fill"]
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=3)
    r += 1
    lignes2 = [
        ("Exécutions réelles 2025", f"{ry['executions_reelles']}", "P08"),
        ("Exécutions annoncées (hebdo)", f"{ry['executions_annoncees']}", "P07"),
        ("Ratio", f"× {ry['ratio']:.1f}", "réel / annoncé"),
        ("h-GPU si hebdo", f"{ry['h_gpu_hebdo']:,} h-GPU", "52 × 28 h"),
        ("h-GPU économisées", f"{ry['h_gpu_economisees']:,} h-GPU", "réel − hebdo"),
        ("kWh économisés", f"{ry['kwh_economises']:,.0f} kWh", ""),
        ("Émissions économisées", f"{ry['tco2_economises']:.2f} t", "350 g/kWh"),
        ("Coût économisé", f"{ry['cout_economise_eur']:,.0f} €", "proportionnel h-GPU"),
    ]
    for label, val, source in lignes2:
        ws.cell(row=r, column=1, value=label).border = st["border"]
        ws.cell(row=r, column=2, value=val).border = st["border"]
        ws.cell(row=r, column=3, value=source).border = st["border"]
        r += 1

    r += 1
    ws.cell(row=r, column=1, value="3. Stockage archive (P08)").font = st["section_font"]
    ws.cell(row=r, column=1).fill = st["section_fill"]
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=3)
    r += 1
    lignes3 = [
        ("Stockage total 2025", f"{t['stockage_to_mois']:.1f} To-mois", "P08"),
        ("Stockage moyen", f"{t['stockage_to_mois']/12:.1f} To", ""),
        ("Croissance mensuelle", f"{(62.8-54.0)/12:.2f} To/mois", "P08"),
        ("Taille base grand livre (P04)", "10,5 To", "P04"),
        ("Ratio archive / base", f"{t['stockage_to_mois']/12/10.5:.1f}×", "anormal"),
        ("Émissions stockage (estimation)", "0,40 t (central)", "cf. référence commune"),
    ]
    for label, val, source in lignes3:
        ws.cell(row=r, column=1, value=label).border = st["border"]
        ws.cell(row=r, column=2, value=val).border = st["border"]
        ws.cell(row=r, column=3, value=source).border = st["border"]
        r += 1

    for i, w in enumerate([38, 22, 30], start=1):
        ws.column_dimensions[chr(64 + i)].width = w
    return ws


def onglet_modele(wb):
    st = _styles()
    ws = _ajoute_ou_remplace(wb, "Modele_fraude")
    ws["A1"] = "Volet 2 — Modèle de détection de fraude"
    ws["A1"].font = Font(bold=True, size=13, color="1F4E79")
    ws["A2"] = "Sources : P07 (fiche), P04 (serveurs), P10 (requêtes), P13 (DSI)"
    ws["A2"].font = Font(italic=True, size=10)

    cn = cout_notation()
    al = alertes_et_fraudes()

    r = 4
    ws.cell(row=r, column=1, value="1. Notation de chaque requête").font = st["section_font"]
    ws.cell(row=r, column=1).fill = st["section_fill"]
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=3)
    r += 1
    lignes = [
        ("Requêtes notées 2025", f"{cn['requetes']:,}", "P10"),
        ("dont consultations de solde", f"{OPERATIONS_2025['consultations_solde']:,}", "P10"),
        ("Part des soldes", f"{cn['part_soldes']*100:.1f} %", "P10 + P13"),
        ("Serveurs dédiés (P07)", f"{MODELE['serveurs_dedies']}", "P07"),
        ("Puissance serveurs fraude", f"{MODELE['puissance_serveurs_w']} W", "P04"),
        ("Énergie IT notation", f"{cn['kwh_it']:,.0f} kWh", "× 8760 h"),
        ("Énergie totale (PUE {:.2f})".format(PUE_DOUALA),
         f"{cn['kwh_total']:,.0f} kWh", "× PUE"),
        ("Émissions central", f"{cn['tco2']:.1f} t", "226 g/kWh"),
        ("Énergie par requête", f"{cn['wh_par_requete']:.4f} Wh", ""),
        ("Émissions par requête", f"{cn['gco2_par_requete']:.3f} gCO2e", ""),
        ("Émissions imputables aux soldes", f"{cn['tco2_soldes']:.1f} t", "gain possible si exclus"),
    ]
    for label, val, source in lignes:
        ws.cell(row=r, column=1, value=label).border = st["border"]
        ws.cell(row=r, column=2, value=val).border = st["border"]
        ws.cell(row=r, column=3, value=source).border = st["border"]
        if "soldes" in label.lower() and "gain" in source.lower():
            ws.cell(row=r, column=2).fill = st["warn_fill"]
        r += 1

    r += 1
    ws.cell(row=r, column=1, value="2. Alertes et précision").font = st["section_font"]
    ws.cell(row=r, column=1).fill = st["section_fill"]
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=3)
    r += 1
    lignes2 = [
        ("Opérations financières 2025", f"{al['ops_an']:,}", "P10"),
        ("Taux d'alerte (P07)", "2,1 %", ""),
        ("Alertes par mois", f"{al['alertes_mois']:,.0f}", ""),
        ("Vraies fraudes / mois", f"{al['vraies_fraudes_mois']:,.0f}", "précision 7 %"),
        ("Fausses alertes / mois", f"{al['fausses_alertes_mois']:,.0f}", "93 % des alertes"),
        ("Fraudes totales / mois", f"{al['fraudes_totales_mois']:,.0f}", "rappel 81 %"),
        ("Fraudes ratées / mois", f"{al['fraudes_ratees_mois']:,.0f}", ""),
        ("Rappels DSI / mois", f"{al['rappels_mois']:,}", "P13"),
        ("Alertes non traitées / mois", f"{al['alertes_non_traitees_mois']:,.0f}", "libérées après 24 h"),
        ("Fraudes libérées (min) / mois", f"{al['fraudes_liberees_min']:,.0f}", "si taux=précision"),
        ("Fraudes libérées (max) / mois", f"{al['fraudes_liberees_max']:,.0f}", "borne haute"),
    ]
    for label, val, source in lignes2:
        ws.cell(row=r, column=1, value=label).border = st["border"]
        ws.cell(row=r, column=2, value=val).border = st["border"]
        ws.cell(row=r, column=3, value=source).border = st["border"]
        if "libérées" in label or "ratées" in label:
            ws.cell(row=r, column=2).fill = st["warn_fill"]
        r += 1

    r += 1
    ws.cell(row=r, column=1, value="3. Conclusion sur la valeur du modèle").font = st["section_font"]
    ws.cell(row=r, column=1).fill = st["section_fill"]
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=3)
    r += 1
    conclusions = [
        "Rappel 81 % : trouve 81 fraudes sur 100.",
        "Précision 7 % : 93 alertes sur 100 sont fausses.",
        "Gain du réentraînement non mesuré (P07), < 0,3 pt de rappel/sem (P13).",
        "Seules 6 % des alertes sont rappelées (P13).",
        "Les autres sont libérées après 24 h → blocage inutile.",
        "Recommandation : régler le seuil, traiter les alertes, exclure les soldes",
        "avant d'ajouter un grand modèle de langage (cours diapo 65).",
    ]
    for txt in conclusions:
        ws.cell(row=r, column=1, value="• " + txt).border = st["border"]
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=3)
        r += 1

    for i, w in enumerate([40, 22, 30], start=1):
        ws.column_dimensions[chr(64 + i)].width = w
    return ws


def onglet_donnees(wb):
    st = _styles()
    ws = _ajoute_ou_remplace(wb, "Donnees")
    ws["A1"] = "Volet 2 — Sauvegardes et journaux"
    ws["A1"].font = Font(bold=True, size=13, color="1F4E79")
    ws["A2"] = "Sources : P04, P09, P13"
    ws["A2"].font = Font(italic=True, size=10)

    sv = analyse_sauvegardes()
    jn = analyse_journaux()

    r = 4
    ws.cell(row=r, column=1, value="1. Sauvegardes").font = st["section_font"]
    ws.cell(row=r, column=1).fill = st["section_fill"]
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=3)
    r += 1
    lignes = [
        ("Politique affichée (P09)", f"{SAUVEGARDE['duree_politique_jours']} jours", "P09"),
        ("Volume utilisé (P04)", f"{sv['volume']} To", "P04 onglet Stockage"),
        ("Base du grand livre (P04)", f"{sv['base']} To", "P04"),
        ("Nombre de « pleins »", f"{sv['pleins']:.1f}", "volume / base"),
        ("Durée estimée", f"{sv['semaines_estimees']:.1f} semaines", "vs 45 j = 6,4 sem"),
        ("Volume attendu (45 j)", f"{sv['attendu_to']:.1f} To", "1,12 plein/sem"),
        ("Excès", f"{sv['exces_to']:.1f} To", "à purger"),
        ("Saturation baie", f"{sv['saturation_pct']:.1f} %", "capacité 480 To"),
        ("⚠ Incohérence P09 vs P04", "OUI", "politique non respectée"),
    ]
    for label, val, source in lignes:
        ws.cell(row=r, column=1, value=label).border = st["border"]
        ws.cell(row=r, column=2, value=val).border = st["border"]
        ws.cell(row=r, column=3, value=source).border = st["border"]
        if "⚠" in label:
            ws.cell(row=r, column=2).fill = st["warn_fill"]
        r += 1

    r += 1
    ws.cell(row=r, column=1, value="2. Journaux (SIEM)").font = st["section_font"]
    ws.cell(row=r, column=1).fill = st["section_fill"]
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=3)
    r += 1
    lignes2 = [
        ("Volume reçu / jour", f"{jn['volume_go_jour']} Go", "P09"),
        ("Volume annuel", f"{jn['volume_an_to']:.1f} To/an", ""),
        ("Politique affichée", "tous depuis 2019", "P09"),
        ("Volume cumulé théorique", f"{jn['volume_cumule_to']:.0f} To", "7 ans × annuel"),
        ("Volume utilisé (P04)", f"{jn['utilise']} To", "P04 onglet Stockage"),
        ("Durée réelle couverte", f"{jn['duree_reelle_ans']:.1f} ans", "utilisé / annuel"),
        ("Capacité baie", f"{JOURNAUX['capacite_baie_to']} To", "P04"),
        ("Saturation baie", f"{jn['saturation_pct']:.1f} %", ""),
        ("Part du débogage", f"{JOURNAUX['part_debogage_pct']} %", "P13"),
        ("Volume débogage / jour", f"{jn['debogage_go_jour']:.1f} Go", "à couper en prod"),
    ]
    for label, val, source in lignes2:
        ws.cell(row=r, column=1, value=label).border = st["border"]
        ws.cell(row=r, column=2, value=val).border = st["border"]
        ws.cell(row=r, column=3, value=source).border = st["border"]
        r += 1

    r += 1
    ws.cell(row=r, column=1, value="3. Recommandations").font = st["section_font"]
    ws.cell(row=r, column=1).fill = st["section_fill"]
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=3)
    r += 1
    recos = [
        "Appliquer réellement les 45 jours de sauvegarde (P09).",
        "Désactiver les journaux de débogage en production (P13).",
        "Fixer une durée de conservation par type de journal [À SOURCER].",
        "Compresser, dédupliquer, tester la restauration.",
        "Vérifier la durée légale avant de purger (P13 : DSI ne sait pas).",
    ]
    for txt in recos:
        ws.cell(row=r, column=1, value="• " + txt).border = st["border"]
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=3)
        r += 1

    for i, w in enumerate([42, 25, 30], start=1):
        ws.column_dimensions[chr(64 + i)].width = w
    return ws


# ============================================================
# 3. MAIN
# ============================================================

def main():
    output = Path("output/calculs.xlsx")
    if not output.exists():
        raise FileNotFoundError(
            f"{output} introuvable. Lance d'abord `python -m src.hypotheses`."
        )

    wb = load_workbook(output)
    onglet_cloud(wb)
    onglet_modele(wb)
    onglet_donnees(wb)
    wb.save(output)

    # Affichage console
    print(f"[OK] Volet 2 ajouté à {output.resolve()}")
    print(f"      Onglets : {', '.join(wb.sheetnames)}")
    print()
    print("=== Résultats clés ===")
    t = totaux_cloud()
    em = empreinte_entrainement()
    ry = rythme_entrainement()
    cn = cout_notation()
    al = alertes_et_fraudes()
    sv = analyse_sauvegardes()
    jn = analyse_journaux()
    print(f"Exécutions entraînement  : {t['executions']} (annoncé 52 → ×{ry['ratio']:.1f})")
    print(f"Heures-GPU               : {t['heures_gpu']:,} h")
    print(f"Empreinte entraînement   : {em['central']:.2f} t (bas {em['bas']:.2f}, haut {em['haut']:.2f})")
    print(f"Économie si hebdo        : {ry['tco2_economises']:.2f} t et {ry['cout_economise_eur']:,.0f} €")
    print(f"Notation fraude          : {cn['kwh_total']:,.0f} kWh, {cn['tco2']:.1f} t")
    print(f"Coût par requête         : {cn['wh_par_requete']:.4f} Wh, {cn['gco2_par_requete']:.3f} gCO2e")
    print(f"Part soldes              : {cn['part_soldes']*100:.1f} % → {cn['tco2_soldes']:.1f} t")
    print(f"Alertes / mois           : {al['alertes_mois']:,.0f} (dont {al['fausses_alertes_mois']:,.0f} fausses)")
    print(f"Fraudes ratées / mois    : {al['fraudes_ratees_mois']:,.0f}")
    print(f"Fraudes libérées / mois  : {al['fraudes_liberees_min']:,.0f} à {al['fraudes_liberees_max']:,.0f}")
    print(f"Sauvegardes              : {sv['volume']} To vs {sv['attendu_to']:.1f} To attendus ({sv['semaines_estimees']:.1f} sem)")
    print(f"Journaux                 : {jn['utilise']} To, {jn['duree_reelle_ans']:.1f} ans couverts")
    print(f"Débogage / jour          : {jn['debogage_go_jour']:.1f} Go (>50 % du volume)")


if __name__ == "__main__":
    main()