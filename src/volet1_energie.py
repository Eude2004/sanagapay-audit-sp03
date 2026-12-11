"""
Volet 1 — Infrastructure et énergie.

Calcule et produit :
  - onglet 'Electricite'       : puissance IT Douala + Yaoundé, énergie annuelle
  - onglet 'Groupe'            : gazole, heures, kWh produits, émissions, charge
  - onglet 'Serveurs_sous_utilises' : serveurs ≤10% CPU, anciens 2016, gain arrêt
  - onglet 'Yaounde'           : rôle réel, énergie, PUE, alternatives

Sortie : met à jour output/calculs.xlsx (ajout des onglets).

Usage :
    python -m src.volet1_energie
"""

from pathlib import Path
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side


# ============================================================
# 0. CONSTANTES (extraites des pièces P04, P05, P06, P13)
# ============================================================

# --- P04 : Serveurs Douala (31) ---
# (id, rôle, année, cpu_%, watts)
SERVEURS_DOUALA = [
    ("DLA-SRV-01", "Grand livre",      2022, 66, 430),
    ("DLA-SRV-02", "Grand livre",      2020, 55, 390),
    ("DLA-SRV-03", "Grand livre",      2024, 58, 395),
    ("DLA-SRV-04", "Grand livre",      2020, 61, 396),
    ("DLA-SRV-05", "API",              2020, 42, 339),
    ("DLA-SRV-06", "API",              2024, 45, 346),
    ("DLA-SRV-07", "API",              2023, 43, 360),
    ("DLA-SRV-08", "API",              2021, 40, 315),
    ("DLA-SRV-09", "API",              2018, 40, 318),
    ("DLA-SRV-10", "API",              2020, 39, 345),
    ("DLA-SRV-11", "USSD/SMS",         2023, 45, 335),
    ("DLA-SRV-12", "USSD/SMS",         2020, 49, 362),
    ("DLA-SRV-13", "Fraude",           2022, 54, 385),
    ("DLA-SRV-14", "Fraude",           2022, 52, 363),
    ("DLA-SRV-15", "Fraude",           2021, 62, 429),
    ("DLA-SRV-16", "Fraude",           2024, 55, 386),
    ("DLA-SRV-17", "SIEM",             2024, 45, 325),
    ("DLA-SRV-18", "SIEM",             2019, 34, 307),
    ("DLA-SRV-19", "SIEM",             2021, 42, 348),
    ("DLA-SRV-20", "Sauvegarde",       2018, 34, 318),
    ("DLA-SRV-21", "Sauvegarde",       2023, 26, 282),
    ("DLA-SRV-22", "Décisionnel",      2022, 10, 236),
    ("DLA-SRV-23", "Décisionnel",      2024, 21, 276),
    ("DLA-SRV-24", "Dev/test",         2018,  9, 206),
    ("DLA-SRV-25", "Dev/test",         2023, 10, 213),
    ("DLA-SRV-26", "Dev/test",         2024,  4, 224),
    ("DLA-SRV-27", "Dev/test",         2020,  7, 244),
    ("DLA-SRV-28", "Ancienne plateforme", 2016, 1, 199),
    ("DLA-SRV-29", "Ancienne plateforme", 2016, 2, 181),
    ("DLA-SRV-30", "Ancienne plateforme", 2016, 2, 178),
    ("DLA-SRV-31", "Ancienne plateforme", 2016, 1, 176),
]

# --- P04 : Serveurs Yaoundé (10) ---
SERVEURS_YAOUNDE = [
    ("YDE-SRV-01", 2020, 7, 223),
    ("YDE-SRV-02", 2022, 7, 201),
    ("YDE-SRV-03", 2021, 4, 191),
    ("YDE-SRV-04", 2020, 4, 210),
    ("YDE-SRV-05", 2020, 7, 215),
    ("YDE-SRV-06", 2020, 8, 231),
    ("YDE-SRV-07", 2022, 9, 223),
    ("YDE-SRV-08", 2020, 9, 224),
    ("YDE-SRV-09", 2020, 9, 212),
    ("YDE-SRV-10", 2020, 9, 234),
]

# --- P04 onglet Stockage et réseau ---
STOCKAGE_DOUALA = [
    ("Baie de stockage principale", 2400),
    ("Baie de sauvegarde",          3100),
    ("Baie d'archives du SIEM",     2600),
    ("Réseau Douala",               1650),
]
STOCKAGE_YAOUNDE = [
    ("Baie de réplique", 900),
    ("Réseau Yaoundé",   1100),
]

# --- P05 : Relevés compteurs 2025 ---
# (mois, douala_kwh, yaounde_kwh)
COMPTEURS_2025 = [
    ("janvier",    27_334, 6_759),
    ("février",    24_378, 6_177),
    ("mars",       26_594, 6_841),
    ("avril",      25_044, 6_705),
    ("mai",        25_792, 6_781),
    ("juin",       24_545, 6_550),
    ("juillet",    24_957, 6_879),
    ("août",       25_787, 6_867),
    ("septembre",  23_620, 6_553),
    ("octobre",    26_123, 6_749),
    ("novembre",   25_751, 6_614),
    ("décembre",   26_856, 6_866),
]

# --- P06 : Bons de gazole 2025 ---
BONS_GAZOLE = [1_430, 1_390, 1_650, 1_830, 1_930, 2_060,
               2_140, 2_020, 2_250, 1_890, 1_540, 1_550]

# --- Fiche technique groupe (P06 p.2) : (charge%, L/h) ---
COURBE_GROUPE = [(25, 16.5), (50, 28.0), (75, 39.5), (100, 52.0)]

# --- Constantes ---
HEURES_AN = 8760
PUISSANCE_GROUPE_KW = 200          # P06 p.2 : puissance continue 200 kW
CAPACITE_CUVE_L = 2000             # P06 p.1

# --- Facteurs (repris de l'onglet Hypotheses) ---
INTENSITE_CAMEROUN = 226 / 1000   # kgCO2e/kWh
FACTEUR_GAZOLE = 3.16              # kgCO2e/L (central)
FACTEUR_GAZOLE_BAS = 2.7
FACTEUR_GAZOLE_HAUT = 3.3


# ============================================================
# 1. CALCULS
# ============================================================

def puissance_it_douala():
    """Puissance IT Douala = serveurs + stockage + réseau (W)."""
    serveurs = sum(w for _, _, _, _, w in SERVEURS_DOUALA)
    stockage = sum(w for _, w in STOCKAGE_DOUALA)
    return serveurs, stockage, serveurs + stockage


def puissance_it_yaounde():
    """Puissance IT Yaoundé = serveurs + stockage + réseau (W)."""
    serveurs = sum(w for _, _, _, w in SERVEURS_YAOUNDE)
    stockage = sum(w for _, w in STOCKAGE_YAOUNDE)
    return serveurs, stockage, serveurs + stockage


def energie_it_annuelle(puissance_w):
    """Énergie IT annuelle en kWh (24/7)."""
    return puissance_w * HEURES_AN / 1000


def totaux_compteurs():
    """Somme des relevés P05."""
    douala = sum(k for _, k, _ in COMPTEURS_2025)
    yaounde = sum(k for _, _, k in COMPTEURS_2025)
    return douala, yaounde


def resoudre_groupe():
    """
    Résout le système pour reconstituer P (kW bâtiment) et H (heures groupe).
    Réseau : P × (8760 − H) = 306 781
    Gazole : (4,5 + 0,236 × P) × H = 21 680
    """
    E_reseau_douala, _ = totaux_compteurs()
    gazole = sum(BONS_GAZOLE)

    # Approximation linéaire de la courbe : (L/h) ≈ 4.5 + 0.236 × P
    # On résout numériquement par itération (Newton simple sur H)
    P = 42.0  # point de départ (kW)
    for _ in range(50):
        H = HEURES_AN - E_reseau_douala / P
        f = (4.5 + 0.236 * P) * H - gazole
        dH = E_reseau_douala / P**2
        df = 0.236 * H + (4.5 + 0.236 * P) * dH
        P = P - f / df
        if abs(f) < 1:
            break
    H = HEURES_AN - E_reseau_douala / P
    E_groupe = P * H
    return P, H, E_groupe


def pue():
    """Calcule le PUE réel de Douala (3 variantes)."""
    E_it_kwh = energie_it_annuelle(puissance_it_douala()[2])
    E_reseau_douala, _ = totaux_compteurs()
    P, H, E_groupe = resoudre_groupe()

    pue_reseau = E_reseau_douala / E_it_kwh
    pue_total = (E_reseau_douala + E_groupe) / E_it_kwh
    pue_total_haut = (E_reseau_douala + E_groupe * 1.2) / E_it_kwh

    return {
        "E_it_kwh": E_it_kwh,
        "E_reseau": E_reseau_douala,
        "E_groupe": E_groupe,
        "P": P,
        "H": H,
        "pue_reseau": pue_reseau,
        "pue_total": pue_total,
        "pue_total_haut": pue_total_haut,
    }


def pue_yaounde():
    """PUE Yaoundé."""
    E_it = energie_it_annuelle(puissance_it_yaounde()[2])
    _, E_reseau_yde = totaux_compteurs()
    return E_reseau_yde / E_it


def emissions_groupe():
    """Émissions du groupe (bas, central, haut) en tCO2e."""
    gazole = sum(BONS_GAZOLE)
    return {
        "bas":    gazole * FACTEUR_GAZOLE_BAS / 1000,
        "central": gazole * FACTEUR_GAZOLE / 1000,
        "haut":   gazole * FACTEUR_GAZOLE_HAUT / 1000,
    }


def serveurs_sous_utilises(seuil_cpu=10):
    """Liste des serveurs (Douala + Yaoundé) ≤ seuil % CPU."""
    resultat = []
    for s in SERVEURS_DOUALA:
        if s[3] <= seuil_cpu:
            resultat.append(("Douala",) + s)
    for s in SERVEURS_YAOUNDE:
        if s[2] <= seuil_cpu:
            resultat.append(("Yaoundé", s[0], "Site de secours", s[1], s[2], s[3]))
    return resultat


def anciens_2016():
    """Serveurs 2016 à décommissionner."""
    return [s for s in SERVEURS_DOUALA if s[2] == 2016]


def charge_groupe(P_kw):
    """Charge moyenne du groupe en % de sa puissance nominale 200 kW."""
    return P_kw / PUISSANCE_GROUPE_KW * 100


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


def onglet_electricite(wb):
    st = _styles()
    ws = _ajoute_ou_remplace(wb, "Electricite")
    ws["A1"] = "Volet 1 — Puissance IT et énergie annuelle"
    ws["A1"].font = Font(bold=True, size=13, color="1F4E79")
    ws["A2"] = "Sources : P04 (inventaire, mesures PDU oct. 2026), P05 (relevés 2025), P13"
    ws["A2"].font = Font(italic=True, size=10)

    r = 4
    ws.cell(row=r, column=1, value="Douala (Akwa)").font = st["section_font"]
    ws.cell(row=r, column=1).fill = st["section_fill"]
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=4)
    r += 1
    headers = ["Poste", "Puissance (W)", "Énergie (kWh/an)", "Source"]
    for c, h in enumerate(headers, start=1):
        cell = ws.cell(row=r, column=c, value=h)
        cell.font = st["header_font"]; cell.fill = st["header_fill"]
        cell.alignment = st["center"]; cell.border = st["border"]
    r += 1

    serveurs_dla, stockage_dla, total_dla = puissance_it_douala()
    for label, w in [
        ("Serveurs (31)", serveurs_dla),
        ("Baies + réseau", stockage_dla),
        ("TOTAL IT Douala", total_dla),
    ]:
        e = w * HEURES_AN / 1000
        ws.cell(row=r, column=1, value=label).border = st["border"]
        ws.cell(row=r, column=2, value=w).border = st["border"]
        ws.cell(row=r, column=3, value=round(e, 1)).border = st["border"]
        ws.cell(row=r, column=4, value="P04 onglet Serveurs + Stockage").border = st["border"]
        r += 1

    r += 1
    ws.cell(row=r, column=1, value="Yaoundé (Bastos)").font = st["section_font"]
    ws.cell(row=r, column=1).fill = st["section_fill"]
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=4)
    r += 1
    for c, h in enumerate(headers, start=1):
        cell = ws.cell(row=r, column=c, value=h)
        cell.font = st["header_font"]; cell.fill = st["header_fill"]
        cell.alignment = st["center"]; cell.border = st["border"]
    r += 1

    serveurs_yde, stockage_yde, total_yde = puissance_it_yaounde()
    for label, w in [
        ("Serveurs (10)", serveurs_yde),
        ("Baie + réseau", stockage_yde),
        ("TOTAL IT Yaoundé", total_yde),
    ]:
        e = w * HEURES_AN / 1000
        ws.cell(row=r, column=1, value=label).border = st["border"]
        ws.cell(row=r, column=2, value=w).border = st["border"]
        ws.cell(row=r, column=3, value=round(e, 1)).border = st["border"]
        ws.cell(row=r, column=4, value="P04 onglet Serveurs + Stockage").border = st["border"]
        r += 1

    for i, w in enumerate([28, 14, 18, 40], start=1):
        ws.column_dimensions[chr(64 + i)].width = w
    return ws


def onglet_groupe(wb):
    st = _styles()
    ws = _ajoute_ou_remplace(wb, "Groupe")
    ws["A1"] = "Volet 1 — Groupe électrogène de Douala"
    ws["A1"].font = Font(bold=True, size=13, color="1F4E79")
    ws["A2"] = "Sources : P06 (bons + fiche technique), P13 (cuve pleine 1/1 et 31/12), P02 (heures annoncées)"
    ws["A2"].font = Font(italic=True, size=10)

    E_reseau_douala, _ = totaux_compteurs()
    gazole = sum(BONS_GAZOLE)
    P, H, E_groupe = resoudre_groupe()
    charge = charge_groupe(P)
    em = emissions_groupe()
    pue_data = pue()

    r = 4
    lignes = [
        ("Gazole livré 2025 (P06)", f"{gazole} L", "Somme des bons"),
        ("Cuve pleine 1/1 et 31/12 (P13)", "oui", "Donc consommation = livraisons"),
        ("Puissance bâtiment (résolution système)", f"{P:.1f} kW", "Voir méthode ci-dessous"),
        ("Heures de fonctionnement du groupe", f"{H:.0f} h", f"≈ {H/12:.0f} h/mois"),
        ("Énergie produite par le groupe", f"{E_groupe:,.0f} kWh", "P × H"),
        ("Part du groupe dans l'électricité Douala", f"{E_groupe / (E_reseau_douala + E_groupe) * 100:.1f} %", "vs compteur P05"),
        ("Charge moyenne du groupe", f"{charge:.1f} %", "vs 200 kW nominal"),
        ("⚠ Alerte charge < 30 % (P06 p.2)", "OUI" if charge < 30 else "NON",
         "Constructeur : usure accélérée"),
    ]
    for label, val, comment in lignes:
        ws.cell(row=r, column=1, value=label).border = st["border"]
        ws.cell(row=r, column=2, value=val).border = st["border"]
        ws.cell(row=r, column=3, value=comment).border = st["border"]
        if "⚠" in label:
            ws.cell(row=r, column=2).fill = st["warn_fill"]
        r += 1

    r += 1
    ws.cell(row=r, column=1, value="Émissions du groupe (tCO2e)").font = st["section_font"]
    ws.cell(row=r, column=1).fill = st["section_fill"]
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=3)
    r += 1
    for c, h in enumerate(["Scénario", "Facteur (kgCO2e/L)", "Émissions (tCO2e)"], start=1):
        cell = ws.cell(row=r, column=c, value=h)
        cell.font = st["header_font"]; cell.fill = st["header_fill"]
        cell.alignment = st["center"]; cell.border = st["border"]
    r += 1
    for label, facteur, val in [
        ("Bas", FACTEUR_GAZOLE_BAS, em["bas"]),
        ("Central", FACTEUR_GAZOLE, em["central"]),
        ("Haut", FACTEUR_GAZOLE_HAUT, em["haut"]),
    ]:
        ws.cell(row=r, column=1, value=label).border = st["border"]
        ws.cell(row=r, column=2, value=facteur).border = st["border"]
        ws.cell(row=r, column=3, value=round(val, 2)).border = st["border"]
        r += 1

    r += 1
    ws.cell(row=r, column=1, value="Méthode de résolution (P, H)").font = st["section_font"]
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=3)
    r += 1
    methodes = [
        ("Équation réseau", f"P × (8760 − H) = {E_reseau_douala:,} kWh"),
        ("Équation gazole", "≈ (4,5 + 0,236 × P) × H = 21 680 L"),
        ("Résolution", f"P = {P:.1f} kW ; H = {H:.0f} h"),
        ("Énergie groupe", f"E = P × H = {E_groupe:,.0f} kWh"),
        ("PUE Douala (réseau seul)", f"{pue_data['pue_reseau']:.2f}"),
        ("PUE Douala (réseau + groupe)", f"{pue_data['pue_total']:.2f}"),
    ]
    for label, val in methodes:
        ws.cell(row=r, column=1, value=label).border = st["border"]
        ws.cell(row=r, column=2, value=val).border = st["border"]
        r += 1

    for i, w in enumerate([42, 25, 55], start=1):
        ws.column_dimensions[chr(64 + i)].width = w
    return ws


def onglet_serveurs(wb):
    st = _styles()
    ws = _ajoute_ou_remplace(wb, "Serveurs_sous_utilises")
    ws["A1"] = "Volet 1 — Serveurs sous-utilisés (Douala + Yaoundé)"
    ws["A1"].font = Font(bold=True, size=13, color="1F4E79")
    ws["A2"] = "Source : P04 onglet Serveurs ; CPU moyen sur 30 jours ; seuil ≤ 10 %"
    ws["A2"].font = Font(italic=True, size=10)

    r = 4
    for c, h in enumerate(["Site", "ID", "Rôle", "Année", "CPU %", "Watts",
                            "Énergie (kWh/an)", "Statut"], start=1):
        cell = ws.cell(row=r, column=c, value=h)
        cell.font = st["header_font"]; cell.fill = st["header_fill"]
        cell.alignment = st["center"]; cell.border = st["border"]
    r += 1

    sous = serveurs_sous_utilises(seuil_cpu=10)
    total_w = 0
    total_dla = 0
    total_yde = 0
    for s in sous:
        site, sid, role, annee, cpu, w = s
        e = w * HEURES_AN / 1000
        total_w += w
        if site == "Douala":
            total_dla += 1
        else:
            total_yde += 1
        ws.cell(row=r, column=1, value=site).border = st["border"]
        ws.cell(row=r, column=2, value=sid).border = st["border"]
        ws.cell(row=r, column=3, value=role).border = st["border"]
        ws.cell(row=r, column=4, value=annee).border = st["border"]
        ws.cell(row=r, column=5, value=cpu).border = st["border"]
        ws.cell(row=r, column=6, value=w).border = st["border"]
        ws.cell(row=r, column=7, value=round(e, 1)).border = st["border"]
        statut = "à décommissionner" if annee == 2016 else "à étudier"
        ws.cell(row=r, column=8, value=statut).border = st["border"]
        if annee == 2016:
            ws.cell(row=r, column=8).fill = st["warn_fill"]
        r += 1

    r += 1
    ws.cell(row=r, column=1, value=f"TOTAL {len(sous)} serveurs ≤ 10 % CPU "
            f"({total_dla} Douala + {total_yde} Yaoundé)").font = st["section_font"]
    ws.cell(row=r, column=6, value=f"{total_w} W").font = st["section_font"]
    ws.cell(row=r, column=7, value=round(total_w * HEURES_AN / 1000, 1)).font = st["section_font"]
    r += 2

    ws.cell(row=r, column=1, value="Focus : 4 serveurs de 2016 (ancienne plateforme)").font = st["section_font"]
    ws.cell(row=r, column=1).fill = st["section_fill"]
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=8)
    r += 1
    anciens = anciens_2016()
    total_anc = sum(s[4] for s in anciens)
    for s in anciens:
        ws.cell(row=r, column=1, value="Douala").border = st["border"]
        ws.cell(row=r, column=2, value=s[0]).border = st["border"]
        ws.cell(row=r, column=3, value=s[1]).border = st["border"]
        ws.cell(row=r, column=4, value=s[2]).border = st["border"]
        ws.cell(row=r, column=5, value=s[3]).border = st["border"]
        ws.cell(row=r, column=6, value=s[4]).border = st["border"]
        r += 1
    ws.cell(row=r, column=1, value=f"TOTAL 2016 : {total_anc} W").font = st["section_font"]
    ws.cell(row=r, column=7, value=f"{total_anc * HEURES_AN / 1000:.0f} kWh/an IT").font = st["section_font"]

    for i, w in enumerate([10, 14, 26, 8, 8, 10, 16, 18], start=1):
        ws.column_dimensions[chr(64 + i)].width = w
    return ws


def onglet_yaounde(wb):
    st = _styles()
    ws = _ajoute_ou_remplace(wb, "Yaounde")
    ws["A1"] = "Volet 1 — Site de secours de Yaoundé"
    ws["A1"].font = Font(bold=True, size=13, color="1F4E79")
    ws["A2"] = "Sources : P04, P05, P09, P13"
    ws["A2"].font = Font(italic=True, size=10)

    _, E_reseau_yde = totaux_compteurs()
    E_it_yde = energie_it_annuelle(puissance_it_yaounde()[2])
    pue_yde = pue_yaounde()

    r = 4
    lignes = [
        ("Serveurs Yaoundé", "10", "P04"),
        ("Puissance IT Yaoundé", f"{puissance_it_yaounde()[2]} W", "P04"),
        ("Énergie IT annuelle", f"{E_it_yde:.0f} kWh", "24/7"),
        ("Électricité réseau 2025", f"{E_reseau_yde:,} kWh", "P05"),
        ("PUE Yaoundé", f"{pue_yde:.2f}", "≈ 2,2"),
        ("Émissions réseau Yaoundé (central)", f"{E_reseau_yde * INTENSITE_CAMEROUN / 1000:.1f} tCO2e", "226 g/kWh"),
        ("Activation en production", "jamais", "P09"),
        ("Dernier exercice de bascule", "2022", "P09"),
        ("Délai de reprise accepté par le régulateur", "4 h", "P13"),
        ("Rôle réel", "copie à chaud (10 serveurs à 4-9 % CPU)", "P04 + P09"),
    ]
    for label, val, source in lignes:
        ws.cell(row=r, column=1, value=label).border = st["border"]
        ws.cell(row=r, column=2, value=val).border = st["border"]
        ws.cell(row=r, column=3, value=source).border = st["border"]
        r += 1

    r += 1
    ws.cell(row=r, column=1, value="Recommandation : passer en veille tiède").font = st["section_font"]
    ws.cell(row=r, column=1).fill = st["section_fill"]
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=3)
    r += 1
    reco = [
        "Éteindre les applications, garder la base répliquée (veille tiède)",
        "Exercice de bascule annuel obligatoire (P09 : dernier en 2022)",
        "Gain estimé : ≈ 6,6 tCO2e/an (cf. référence commune, plan d'action P8)",
        "Ne PAS fermer le site : le régulateur exige un plan de continuité (P13)",
    ]
    for txt in reco:
        ws.cell(row=r, column=1, value="• " + txt).border = st["border"]
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=3)
        r += 1

    for i, w in enumerate([42, 30, 25], start=1):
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
    onglet_electricite(wb)
    onglet_groupe(wb)
    onglet_serveurs(wb)
    onglet_yaounde(wb)
    wb.save(output)

    # Affichage console
    print(f"[OK] Volet 1 ajouté à {output.resolve()}")
    print(f"      Onglets : {', '.join(wb.sheetnames)}")
    print()
    print("=== Résultats clés ===")
    serveurs_dla, stockage_dla, total_dla = puissance_it_douala()
    serveurs_yde, stockage_yde, total_yde = puissance_it_yaounde()
    print(f"Puissance IT Douala     : {total_dla:,} W ({total_dla/1000:.1f} kW)")
    print(f"Puissance IT Yaoundé    : {total_yde:,} W ({total_yde/1000:.1f} kW)")
    p = pue()
    print(f"PUE Douala (réseau)     : {p['pue_reseau']:.2f}")
    print(f"PUE Douala (avec groupe): {p['pue_total']:.2f}")
    print(f"PUE Yaoundé             : {pue_yaounde():.2f}")
    em = emissions_groupe()
    print(f"Gazole 2025             : {sum(BONS_GAZOLE)} L")
    print(f"Heures groupe           : {p['H']:.0f} h ({p['H']/12:.0f} h/mois)")
    print(f"Charge groupe           : {charge_groupe(p['P']):.1f} %")
    print(f"Émissions groupe        : {em['central']:.1f} tCO2e (central)")
    sous = serveurs_sous_utilises()
    print(f"Serveurs ≤10% CPU       : {len(sous)} sur 41 "
          f"(19 Douala+Yaoundé attendus)")
    anc = anciens_2016()
    print(f"Serveurs 2016 allumés   : {len(anc)} ({sum(s[4] for s in anc)} W)")


if __name__ == "__main__":
    main()