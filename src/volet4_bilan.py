"""
Volet 4 — Bilan 2025, plan d'action et réponse au DG.

Calcule et produit :
  - onglet 'Bilan'        : bilan CO2e 2025 par poste, fourchettes, indicateur par opération
  - onglet 'Plan_action'  : 11 actions priorisées (gain, coût, difficulté, sécurité)
  - onglet 'Projets_DG'   : réponse argumentée aux 4 projets de P11

Sortie : met à jour output/calculs.xlsx (ajout des onglets).

Usage :
    python -m src.volet4_bilan
"""

from pathlib import Path
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter


# ============================================================
# 0. FACTEURS ET CONSTANTES
# ============================================================

# Facteurs carbone
INTENSITE_CAMEROUN = 0.226          # kgCO2e/kWh
INTENSITE_ALLEMAGNE = 0.415          # kgCO2e/kWh
FACTEUR_GAZOLE = 3.16                # kgCO2e/L
FACTEUR_SMARTPHONE = 79.3            # kgCO2e/unité
FACTEUR_SERVEUR = 900                # kgCO2e/unité
FACTEUR_TPE = 79.3                   # assimilé smartphone (hypothèse)

# Consommations (cf. volets 1, 2, 3)
RESEAU_DOUALA_KWH = 306_781
RESEAU_YAOUNDE_KWH = 80_341
GAZOLE_L = 21_680
CLOUD_ENTRAINEMENT_T = 2.46          # tCO2e central
CLOUD_ARCHIVES_T = 0.40              # tCO2e central
LOT_2023_TELEPHONES = 13_242
LOT_2023_AMORTI_2025_T = 350.0       # tCO2e central
TPE_EN_SERVICE = 1_900
TPE_AMORTI_2025_T = 30.1
SERVEURS_DOUALA = 31
SERVEURS_YAOUNDE = 10
BAIES_RESEAU_DOUALA = 3 + 3 + 3 + 1  # 3 baies + 1 réseau = 4 équipements (×2 serveurs)
BAIES_RESEAU_YAOUNDE = 2             # baie + réseau (×2 serveurs)
RECHARGE_KWH_PAR_TERMINAL = 7        # kWh/an/terminal
DUREE_VIE_SERVEUR_ANS = 5

# Opérations financières (P10)
OPS_FINANCIERES_AN = 230_337_518

# Parc téléphones
PARCOURU_TELEPHONES_AGENTS = 14_000
TPE = 1_900


# ============================================================
# 1. CALCULS DU BILAN (bas, central, haut)
# ============================================================

def calc_reseau(kwh, facteur_bas, facteur_central, facteur_haut):
    """Émissions réseau (tCO2e), 3 scénarios."""
    return {
        "bas": kwh * facteur_bas / 1000,
        "central": kwh * facteur_central / 1000,
        "haut": kwh * facteur_haut / 1000,
    }


def bilan_2025():
    """
    Bilan complet 2025 en tCO2e.
    Cible : 573 t (423 à 761).
    """
    # 1. Réseau Douala (226 g/kWh → ± 10 %)
    r_douala = calc_reseau(RESEAU_DOUALA_KWH, 0.216, 0.226, 0.290)

    # 2. Réseau Yaoundé
    r_yaounde = calc_reseau(RESEAU_YAOUNDE_KWH, 0.216, 0.226, 0.290)

    # 3. Groupe électrogène (gazole ± 10 %)
    g_bas = GAZOLE_L * 2.7 / 1000
    g_central = GAZOLE_L * 3.16 / 1000
    g_haut = GAZOLE_L * 3.3 / 1000

    # 4. Cloud entraînement (déjà calculé dans Volet 2)
    c_entr = {"bas": 1.5, "central": 2.46, "haut": 3.8}

    # 5. Cloud archives
    c_arch = {"bas": 0.2, "central": 0.4, "haut": 0.8}

    # 6. Fabrication smartphones agents (LOT-2023 amorti 2025)
    # 13 242 × 40/79,3/90 kg / 3 ans
    fab_bas = LOT_2023_TELEPHONES * 40 / 1000 / 3
    fab_central = LOT_2023_TELEPHONES * 79.3 / 1000 / 3
    fab_haut = LOT_2023_TELEPHONES * 90 / 1000 / 3

    # 7. Fabrication TPE (1 900, achetés 06/2023, amortis 5 ans)
    tpe_bas = TPE * 40 / 1000 / 5
    tpe_central = TPE * 79.3 / 1000 / 5
    tpe_haut = TPE * 90 / 1000 / 5

    # 8. Recharge smartphones et TPE (7 kWh/an × nombre)
    # 14 000 téléphones + 1 900 TPE = 15 900 terminaux
    recharge_kwh = (PARCOURU_TELEPHONES_AGENTS + TPE) * 7
    recharge = calc_reseau(recharge_kwh, 0.216, 0.226, 0.290)

    # 9. Fabrication serveurs (41 serveurs / 5 ans = 8,2/an)
    # 900 kgCO2e/serveur, fourchette 460-2 087
    serveurs_an = (SERVEURS_DOUALA + SERVEURS_YAOUNDE) / DUREE_VIE_SERVEUR_ANS
    srv_bas = serveurs_an * 460 / 1000
    srv_central = serveurs_an * 900 / 1000
    srv_haut = serveurs_an * 2087 / 1000

    # 10. Fabrication baies et réseau
    # Baies = 2 serveurs équivalents (hypothèse)
    # Douala : 4 équipements (3 baies + réseau) × 2 = 8 serveurs
    # Yaoundé : 2 équipements (1 baie + réseau) × 2 = 4 serveurs
    # Total 12 serveurs équivalents / 5 ans
    baies_serveurs_equiv = 8 + 4
    baies_an = baies_serveurs_equiv / DUREE_VIE_SERVEUR_ANS
    baies_bas = baies_an * 460 / 1000
    baies_central = baies_an * 900 / 1000
    baies_haut = baies_an * 2087 / 1000

    # --- Tableau par poste ---
    postes = [
        ("Réseau Douala",              r_douala,    "P05"),
        ("Groupe électrogène",          {"bas": g_bas, "central": g_central, "haut": g_haut}, "P06"),
        ("Réseau Yaoundé",             r_yaounde,   "P05"),
        ("Cloud entraînement",          c_entr,      "P08"),
        ("Cloud archives",              c_arch,      "P08"),
        ("Fabrication smartphones",     {"bas": fab_bas, "central": fab_central, "haut": fab_haut}, "P04"),
        ("Fabrication TPE",             {"bas": tpe_bas, "central": tpe_central, "haut": tpe_haut}, "P04"),
        ("Recharge smartphones + TPE",  recharge,    "Hypothèse"),
        ("Fabrication serveurs",        {"bas": srv_bas, "central": srv_central, "haut": srv_haut}, "P04 + Boavizta"),
        ("Fabrication baies et réseau", {"bas": baies_bas, "central": baies_central, "haut": baies_haut}, "P04 + Boavizta"),
    ]

    # Totaux
    total_bas = sum(p[1]["bas"] for p in postes)
    total_central = sum(p[1]["central"] for p in postes)
    total_haut = sum(p[1]["haut"] for p in postes)

    # Pourcentages (central)
    for nom, vals, src in postes:
        vals["part_pct"] = vals["central"] / total_central * 100

    # Indicateur par opération
    gco2_par_op_bas = total_bas * 1_000_000 / OPS_FINANCIERES_AN
    gco2_par_op_central = total_central * 1_000_000 / OPS_FINANCIERES_AN
    gco2_par_op_haut = total_haut * 1_000_000 / OPS_FINANCIERES_AN

    # Sous-total énergie
    energie_bas = r_douala["bas"] + g_bas + r_yaounde["bas"] + c_entr["bas"] + c_arch["bas"]
    energie_central = r_douala["central"] + g_central + r_yaounde["central"] + c_entr["central"] + c_arch["central"]
    energie_haut = r_douala["haut"] + g_haut + r_yaounde["haut"] + c_entr["haut"] + c_arch["haut"]

    return {
        "postes": postes,
        "total_bas": total_bas,
        "total_central": total_central,
        "total_haut": total_haut,
        "energie_bas": energie_bas,
        "energie_central": energie_central,
        "energie_haut": energie_haut,
        "gco2_par_op_bas": gco2_par_op_bas,
        "gco2_par_op_central": gco2_par_op_central,
        "gco2_par_op_haut": gco2_par_op_haut,
    }


# ============================================================
# 2. PLAN D'ACTION
# ============================================================

PLAN_ACTIONS = [
    {
        "prio": 1, "action": "Effacer les disques stockés et les téléphones avant sortie ; filière agréée",
        "gain": "risque supprimé", "cout": "faible", "difficulte": "faible",
        "securite": "forte amélioration", "quand": "0-1 mois",
    },
    {
        "prio": 2, "action": "Revoir le traitement des alertes : ne plus libérer sans contrôle, prioriser les appels, régler le seuil",
        "gain": "fraudes évitées", "cout": "moyen", "difficulte": "moyenne",
        "securite": "à tester avant déploiement", "quand": "0-3 mois",
    },
    {
        "prio": 3, "action": "Smartphones 60 mois, réparation batterie et écran, reconditionnement",
        "gain": "148 t/an", "cout": "faible, économise des achats", "difficulte": "moyenne",
        "securite": "exige correctifs Android jusqu'au bout", "quand": "décider en 2027",
    },
    {
        "prio": 4, "action": "Éteindre les 4 anciens serveurs (après effacement)",
        "gain": "jusqu'à 5,2 t/an", "cout": "nul", "difficulte": "faible",
        "securite": "moins de surface d'attaque", "quand": "0-1 mois",
    },
    {
        "prio": 5, "action": "Dev/test éteints hors heures ouvrées",
        "gain": "4,4 t/an", "cout": "nul", "difficulte": "faible",
        "securite": "aucun effet sur la production", "quand": "0-1 mois",
    },
    {
        "prio": 6, "action": "Réentraînement hebdomadaire, avec mesure du rappel",
        "gain": "2,1 t/an et 25 300 €", "cout": "nul", "difficulte": "faible",
        "securite": "surveiller la dérive, relancer si besoin", "quand": "0-1 mois",
    },
    {
        "prio": 7, "action": "Débogage désactivé en production, durée par type de journal, sauvegardes à 45 j",
        "gain": "stockage libéré", "cout": "faible", "difficulte": "moyenne",
        "securite": "vérifier durée légale ; tester restauration", "quand": "1-6 mois",
    },
    {
        "prio": 8, "action": "Yaoundé en veille tiède (base répliquée, apps éteintes) et exercice annuel",
        "gain": "6,6 t/an", "cout": "faible", "difficulte": "moyenne",
        "securite": "reprise testée sous 4 h", "quand": "3-6 mois",
    },
    {
        "prio": 9, "action": "Sortir les consultations de solde du modèle (règle simple à la place)",
        "gain": "≈ 2,8 t/an", "cout": "faible", "difficulte": "moyenne",
        "securite": "garder un contrôle d'accès au compte", "quand": "3-6 mois",
    },
    {
        "prio": 10, "action": "Climatisation : sous-compteur, allées chaudes/froides, consigne ; PUE 1,6",
        "gain": "36,8 t/an", "cout": "moyen", "difficulte": "moyenne",
        "securite": "surveiller les températures", "quand": "6-18 mois",
    },
    {
        "prio": 11, "action": "Groupe adapté à la charge réelle",
        "gain": "15,8 t/an", "cout": "élevé", "difficulte": "élevée",
        "securite": "garder une marge et la redondance", "quand": "12-36 mois",
    },
]


# ============================================================
# 3. RÉPONSE AU DG
# ============================================================

PROJETS_DG = [
    {
        "projet": "1. Assistant conversationnel IA (plus grand modèle)",
        "avis": "Non sous cette forme",
        "chiffre": "10 944 kWh/an contre 230 avec un petit modèle (× 47), ≈ 3,6 t ; 70 % des opérations en USSD ; données transférées à l'extérieur",
        "alternative": "FAQ et menus, puis petit modèle sur un pilote mesuré (cours, diapos 53 et 55)",
    },
    {
        "projet": "2. Vidéos promotionnelles en lecture automatique",
        "avis": "Non",
        "chiffre": "≈ 331 To/an téléchargés (hyp. 5 Mo, 10 ouvertures/mois) ; coût de données pour le client",
        "alternative": "image légère WebP, vidéo seulement au clic (cours, diapo 31)",
    },
    {
        "projet": "3. Réentraînement du modèle de fraude toutes les heures",
        "avis": "Non",
        "chiffre": "245 280 h-GPU, 28 GPU occupés en permanence, 58 t (× 24), ≈ 698 000 €",
        "alternative": "hebdomadaire, déclenchement si la dérive est mesurée",
    },
    {
        "projet": "4. Remplacement anticipé de tous les smartphones",
        "avis": "Non",
        "chiffre": "parc acheté en octobre 2026 (2 mois), 1 110 t = près de 2 ans de bilan",
        "alternative": "garder 60 mois ; image de marque par l'app ou une coque",
    },
]


# ============================================================
# 4. GÉNÉRATION DES ONGLETS
# ============================================================

def _styles():
    return {
        "header_font": Font(bold=True, color="FFFFFF"),
        "header_fill": PatternFill("solid", fgColor="1F4E79"),
        "section_font": Font(bold=True, size=11, color="1F4E79"),
        "section_fill": PatternFill("solid", fgColor="DDEBF7"),
        "total_fill": PatternFill("solid", fgColor="FFF2CC"),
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


def onglet_bilan(wb):
    st = _styles()
    ws = _ajoute_ou_remplace(wb, "Bilan")
    ws["A1"] = "Volet 4 — Bilan CO2e 2025 de SanagaPay (SP-03)"
    ws["A1"].font = Font(bold=True, size=14, color="1F4E79")
    ws["A2"] = "Unité fonctionnelle : une opération financière (230 337 518 opérations en 2025, P10)"
    ws["A2"].font = Font(italic=True, size=10)
    ws["A3"] = "Méthode SCI : (E × I + M) / R, avec R = une opération financière"
    ws["A3"].font = Font(italic=True, size=10)

    b = bilan_2025()

    r = 5
    headers = ["Poste", "Bas (tCO2e)", "Central (tCO2e)", "Haut (tCO2e)",
               "Part %", "Source"]
    for c, h in enumerate(headers, start=1):
        cell = ws.cell(row=r, column=c, value=h)
        cell.font = st["header_font"]; cell.fill = st["header_fill"]
        cell.alignment = st["center"]; cell.border = st["border"]
    r += 1

    for nom, vals, src in b["postes"]:
        ws.cell(row=r, column=1, value=nom).border = st["border"]
        ws.cell(row=r, column=2, value=round(vals["bas"], 2)).border = st["border"]
        ws.cell(row=r, column=3, value=round(vals["central"], 2)).border = st["border"]
        ws.cell(row=r, column=4, value=round(vals["haut"], 2)).border = st["border"]
        ws.cell(row=r, column=5, value=round(vals["part_pct"], 1)).border = st["border"]
        ws.cell(row=r, column=6, value=src).border = st["border"]
        # Colorer les 2 gros postes
        if vals["part_pct"] > 30:
            ws.cell(row=r, column=5).fill = st["warn_fill"]
        r += 1

    # Totaux
    ws.cell(row=r, column=1, value="TOTAL 2025").font = Font(bold=True, size=11)
    ws.cell(row=r, column=1).fill = st["total_fill"]
    ws.cell(row=r, column=2, value=round(b["total_bas"], 0)).font = Font(bold=True)
    ws.cell(row=r, column=2).fill = st["total_fill"]
    ws.cell(row=r, column=3, value=round(b["total_central"], 0)).font = Font(bold=True)
    ws.cell(row=r, column=3).fill = st["total_fill"]
    ws.cell(row=r, column=4, value=round(b["total_haut"], 0)).font = Font(bold=True)
    ws.cell(row=r, column=4).fill = st["total_fill"]
    ws.cell(row=r, column=5, value=100).fill = st["total_fill"]
    ws.cell(row=r, column=6, value="somme").fill = st["total_fill"]
    for c in range(1, 7):
        ws.cell(row=r, column=c).border = st["border"]
    r += 2

    # Indicateur par opération
    ws.cell(row=r, column=1, value="Indicateur par opération financière").font = st["section_font"]
    ws.cell(row=r, column=1).fill = st["section_fill"]
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=6)
    r += 1
    lignes = [
        ("Opérations financières 2025", f"{OPS_FINANCIERES_AN:,}", "P10"),
        ("gCO2e par opération (bas)", f"{b['gco2_par_op_bas']:.2f} g", "total bas / opérations"),
        ("gCO2e par opération (central)", f"{b['gco2_par_op_central']:.2f} g", "total central / opérations"),
        ("gCO2e par opération (haut)", f"{b['gco2_par_op_haut']:.2f} g", "total haut / opérations"),
        ("Dont électricité + gazole + cloud (bas)", f"{b['energie_bas']:.0f} t", "postes 1-5"),
        ("Dont électricité + gazole + cloud (central)", f"{b['energie_central']:.0f} t", "postes 1-5"),
        ("Dont électricité + gazole + cloud (haut)", f"{b['energie_haut']:.0f} t", "postes 1-5"),
    ]
    for label, val, source in lignes:
        ws.cell(row=r, column=1, value=label).border = st["border"]
        ws.cell(row=r, column=2, value=val).border = st["border"]
        ws.cell(row=r, column=3, value=source).border = st["border"]
        r += 1

    # Note sur le périmètre
    r += 1
    ws.cell(row=r, column=1, value="Périmètre et exclusions").font = st["section_font"]
    ws.cell(row=r, column=1).fill = st["section_fill"]
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=6)
    r += 1
    notes = [
        "Exclus : réseaux des opérateurs télécoms (USSD, SMS : 2,3 SMS/opération).",
        "Exclus : téléphones des clients (hors périmètre P01).",
        "Exclus : bureaux et déplacements, transport et fin de vie.",
        "La fabrication des téléphones agents (350 t) est le premier poste (61 %).",
        "Le cloud pèse moins de 1 % du bilan, contrairement à l'intuition du DSI (P13).",
    ]
    for txt in notes:
        ws.cell(row=r, column=1, value="• " + txt).border = st["border"]
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=6)
        r += 1

    widths = [30, 14, 16, 14, 10, 40]
    for i, w in enumerate(widths, start=1):
        ws.column_dimensions[get_column_letter(i)].width = w
    return ws


def onglet_plan_action(wb):
    st = _styles()
    ws = _ajoute_ou_remplace(wb, "Plan_action")
    ws["A1"] = "Volet 4 — Plan d'action priorisé"
    ws["A1"].font = Font(bold=True, size=13, color="1F4E79")
    ws["A2"] = "Les gains ne s'additionnent pas (certains se recouvrent). Coûts qualitatifs (sauf cloud)."
    ws["A2"].font = Font(italic=True, size=10)

    r = 4
    headers = ["Prio", "Action", "Gain/an", "Coût", "Difficulté",
               "Sécurité et qualité de service", "Quand"]
    for c, h in enumerate(headers, start=1):
        cell = ws.cell(row=r, column=c, value=h)
        cell.font = st["header_font"]; cell.fill = st["header_fill"]
        cell.alignment = st["center"]; cell.border = st["border"]
    r += 1

    for p in PLAN_ACTIONS:
        ws.cell(row=r, column=1, value=p["prio"]).border = st["border"]
        ws.cell(row=r, column=2, value=p["action"]).border = st["border"]
        ws.cell(row=r, column=3, value=p["gain"]).border = st["border"]
        ws.cell(row=r, column=4, value=p["cout"]).border = st["border"]
        ws.cell(row=r, column=5, value=p["difficulte"]).border = st["border"]
        ws.cell(row=r, column=6, value=p["securite"]).border = st["border"]
        ws.cell(row=r, column=7, value=p["quand"]).border = st["border"]
        if p["prio"] <= 3:
            ws.cell(row=r, column=1).fill = st["warn_fill"]
        r += 1

    widths = [6, 45, 20, 18, 12, 35, 14]
    for i, w in enumerate(widths, start=1):
        ws.column_dimensions[get_column_letter(i)].width = w
    return ws


def onglet_projets_dg(wb):
    st = _styles()
    ws = _ajoute_ou_remplace(wb, "Projets_DG")
    ws["A1"] = "Volet 4 — Réponse au courriel du DG (P11, 18/11/2026)"
    ws["A1"].font = Font(bold=True, size=13, color="1F4E79")
    ws["A2"] = "Structure : avis + chiffre + alternative. Aucun projet n'est refusé en bloc."
    ws["A2"].font = Font(italic=True, size=10)

    r = 4
    headers = ["Projet", "Avis", "Chiffre", "Alternative"]
    for c, h in enumerate(headers, start=1):
        cell = ws.cell(row=r, column=c, value=h)
        cell.font = st["header_font"]; cell.fill = st["header_fill"]
        cell.alignment = st["center"]; cell.border = st["border"]
    r += 1

    for p in PROJETS_DG:
        ws.cell(row=r, column=1, value=p["projet"]).border = st["border"]
        avis = ws.cell(row=r, column=2, value=p["avis"])
        avis.border = st["border"]
        avis.fill = st["warn_fill"]
        ws.cell(row=r, column=3, value=p["chiffre"]).border = st["border"]
        ws.cell(row=r, column=4, value=p["alternative"]).border = st["border"]
        r += 1

    r += 2
    ws.cell(row=r, column=1, value="Message clé au DG").font = st["section_font"]
    ws.cell(row=r, column=1).fill = st["section_fill"]
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=4)
    r += 1
    msg = [
        "Les 4 projets sont réalisables, mais pas sous leur forme actuelle.",
        "Chacun peut être fait en version sobre, sans empêcher l'innovation.",
        "Le projet 4 (remplacement des téléphones) est le plus coûteux : 1 110 t,",
        "soit près de 2 ans du bilan 2025.",
        "Le cloud est un levier mineur (< 1 % du bilan) : le DSI se trompe de cible (P13).",
    ]
    for txt in msg:
        ws.cell(row=r, column=1, value="• " + txt).border = st["border"]
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=4)
        r += 1

    widths = [35, 22, 50, 45]
    for i, w in enumerate(widths, start=1):
        ws.column_dimensions[get_column_letter(i)].width = w
    return ws


# ============================================================
# 5. MAIN
# ============================================================

def main():
    output = Path("output/calculs.xlsx")
    if not output.exists():
        raise FileNotFoundError(
            f"{output} introuvable. Lance d'abord `python -m src.hypotheses`."
        )

    wb = load_workbook(output)
    onglet_bilan(wb)
    onglet_plan_action(wb)
    onglet_projets_dg(wb)
    wb.save(output)

    print(f"[OK] Volet 4 ajouté à {output.resolve()}")
    print(f"      Onglets : {', '.join(wb.sheetnames)}")
    print()
    print("=== Résultats clés ===")
    b = bilan_2025()
    print(f"Bilan 2025 (bas)        : {b['total_bas']:.0f} tCO2e")
    print(f"Bilan 2025 (central)    : {b['total_central']:.0f} tCO2e")
    print(f"Bilan 2025 (haut)       : {b['total_haut']:.0f} tCO2e")
    print(f"gCO2e / opération       : {b['gco2_par_op_central']:.2f} g (central)")
    print(f"Énergie + cloud (central) : {b['energie_central']:.0f} t")
    print()
    print("Top 3 postes :")
    sorted_postes = sorted(b["postes"], key=lambda x: x[1]["central"], reverse=True)
    for nom, vals, _ in sorted_postes[:3]:
        print(f"  - {nom:30} : {vals['central']:6.1f} t ({vals['part_pct']:.1f} %)")


if __name__ == "__main__":
    main()