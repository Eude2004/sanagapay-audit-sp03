"""
Volet 3 — Sécurité et durée de vie du matériel.

Calcule et produit :
  - onglet 'Materiel'        : téléphones, renouvellement, fin de vie, serveurs
  - onglet 'Application_v5'  : Android 12, obsolescence, alourdissement

Sortie : met à jour output/calculs.xlsx (ajout des onglets).

Usage :
    python -m src.volet3_materiel
"""

from pathlib import Path
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side


# ============================================================
# 0. CONSTANTES (extraites des pièces P04, P09, P10, P13)
# ============================================================

# --- P04 : Terminaux des agents (lot, date, quantité, modèle, statut) ---
LOTS_TELEPHONES = [
    ("LOT-2020", "2020-10", 11_779, "Smartphone 6,5\" 4 Go", "retiré"),
    ("LOT-2023", "2023-10", 13_242, "Smartphone 6,6\" 4 Go", "retiré"),
    ("LOT-2026", "2026-10", 14_000, "Smartphone 6,7\" 6 Go", "en service"),
    ("TPE",      "2023-06",  1_900, "Terminal de paiement Android", "en service"),
]

# --- P09 / P13 : faits ---
FAITS = {
    "cycle_renouvellement_mois": 36,
    "duree_vie_serveur_ans": 5,
    "prix_ferrailleur_fcfa": 1_500,
    "taux_fonctionnels_pct": 80,           # P13 : 80 % marchaient encore
    "pannes_frequentes": "batterie et écran",
    "app_version_4_8_mo": 158,              # P09 + P10
    "app_version_3_0_mo": 60,               # P10
    "app_mises_a_jour_2025": 23,            # P10
    "android_minimum_v5": 12,               # P09
    "part_users_android_11_pct": 22,        # P10 + P13
    "part_ops_app_pct": 23,                 # P10
    "total_clients": 2_400_000,             # P02
    "serveurs_retires_non_effaces": 40,     # P13
}

# --- Fabrication (Boavizta / impactco2.fr) ---
FABRICATION_SMARTPHONE_KG = 79.3     # central (impactco2.fr)
FABRICATION_SMARTPHONE_BAS = 40
FABRICATION_SMARTPHONE_HAUT = 90

FABRICATION_SERVEUR_KG = 900

# --- Facteur carbone (Cameroun) ---
INTENSITE_CAMEROUN = 226 / 1000

# --- Hypothèses ---
HYPOTHESES = {
    "part_users_app_pct": 23,           # hypothèse groupe : part des ops = part des clients
    "taux_renouvellement_10_30_pct": (10, 30),  # fourchette obsolescence induite
    "economie_allongement_60_mois_pct": 40,     # 60/36 → 40 % de fabrication en moins
}


# ============================================================
# 1. CALCULS
# ============================================================

def fabrication_parc(nb_telephones):
    """Fabrication d'un parc complet (tCO2e), 3 scénarios."""
    return {
        "bas":    nb_telephones * FABRICATION_SMARTPHONE_BAS / 1000,
        "central": nb_telephones * FABRICATION_SMARTPHONE_KG / 1000,
        "haut":   nb_telephones * FABRICATION_SMARTPHONE_HAUT / 1000,
    }


def fabrication_amortie_2025():
    """
    Part 2025 de la fabrication du parc.
    LOT-2023 acheté en oct. 2023, amorti sur 36 mois → part 2025 = 12/36.
    """
    lot_2023 = 13_242
    part_annuelle = 12 / 36
    return fabrication_parc(lot_2023 * part_annuelle)


def telephones_retires_fonctionnels():
    """Téléphones retirés qui fonctionnaient encore (80 %)."""
    retires = 11_779 + 13_242  # LOT-2020 + LOT-2023
    fonctionnels = retires * FAITS["taux_fonctionnels_pct"] / 100
    return {
        "retires": retires,
        "fonctionnels": fonctionnels,
        "non_fonctionnels": retires - fonctionnels,
    }


def fin_de_vie():
    """Analyse de la fin de vie (téléphones et serveurs)."""
    # Téléphones vendus au ferrailleur
    retires = 11_779 + 13_242
    valeur_fcfa = retires * FAITS["prix_ferrailleur_fcfa"]
    valeur_eur = valeur_fcfa / 655.957
    # Serveurs
    serveurs = FAITS["serveurs_retires_non_effaces"]
    fabrication_serveurs_kg = serveurs * FABRICATION_SERVEUR_KG
    return {
        "telephones_retires": retires,
        "valeur_fcfa": valeur_fcfa,
        "valeur_eur": valeur_eur,
        "serveurs_non_effaces": serveurs,
        "fabrication_serveurs_t": fabrication_serveurs_kg / 1000,
    }


def economie_allongement_60_mois():
    """
    Gain si on allonge la durée de vie de 36 à 60 mois.
    Fabrication annuelle = parc / durée × facteur.
    """
    parc = 14_000
    # À 36 mois : 14 000 / 3 = 4 667 téléphones/an
    # À 60 mois : 14 000 / 5 = 2 800 téléphones/an
    fab_36 = parc / 3 * FABRICATION_SMARTPHONE_KG / 1000
    fab_60 = parc / 5 * FABRICATION_SMARTPHONE_KG / 1000
    return {
        "fab_36_mois_t": fab_36,
        "fab_60_mois_t": fab_60,
        "economie_t": fab_36 - fab_60,
        "economie_pct": (fab_36 - fab_60) / fab_36 * 100,
    }


def clients_app():
    """Nombre de clients utilisateurs de l'app (hypothèse)."""
    total = FAITS["total_clients"]
    part_app = HYPOTHESES["part_users_app_pct"]
    return {
        "total_clients": total,
        "part_app_pct": part_app,
        "clients_app": total * part_app / 100,
    }


def clients_sous_android_11():
    """Clients sous Android ≤ 11 (22 % de l'app)."""
    ca = clients_app()
    sous = ca["clients_app"] * FAITS["part_users_android_11_pct"] / 100
    return {
        "clients_app": ca["clients_app"],
        "part_android_11_pct": FAITS["part_users_android_11_pct"],
        "clients_sous_11": sous,
    }


def obsolescence_induite():
    """
    Obsolescence induite : si 10 à 30 % des clients sous Android ≤ 11
    changent de téléphone à cause de la v5.
    """
    cs = clients_sous_android_11()
    bas_pct, haut_pct = HYPOTHESES["taux_renouvellement_10_30_pct"]
    bas = cs["clients_sous_11"] * bas_pct / 100
    haut = cs["clients_sous_11"] * haut_pct / 100
    return {
        "clients_sous_11": cs["clients_sous_11"],
        "bas_pct": bas_pct,
        "haut_pct": haut_pct,
        "bas_telephones": bas,
        "haut_telephones": haut,
        "bas_t": fabrication_parc(bas)["central"],
        "haut_t": fabrication_parc(haut)["central"],
    }


def analyse_application():
    """Alourdissement de l'application."""
    v3 = FAITS["app_version_3_0_mo"]
    v4 = FAITS["app_version_4_8_mo"]
    return {
        "v3_mo": v3,
        "v4_mo": v4,
        "ratio": v4 / v3,
        "delta_mo": v4 - v3,
        "mises_a_jour": FAITS["app_mises_a_jour_2025"],
        "mo_par_an_si_toutes": v4 * FAITS["app_mises_a_jour_2025"],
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


def onglet_materiel(wb):
    st = _styles()
    ws = _ajoute_ou_remplace(wb, "Materiel")
    ws["A1"] = "Volet 3 — Sécurité et durée de vie du matériel"
    ws["A1"].font = Font(bold=True, size=13, color="1F4E79")
    ws["A2"] = "Sources : P04, P09, P13"
    ws["A2"].font = Font(italic=True, size=10)

    fab = fabrication_amortie_2025()
    fonc = telephones_retires_fonctionnels()
    fdv = fin_de_vie()
    eco = economie_allongement_60_mois()

    r = 4
    ws.cell(row=r, column=1, value="1. Renouvellement des téléphones").font = st["section_font"]
    ws.cell(row=r, column=1).fill = st["section_fill"]
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=4)
    r += 1
    for c, h in enumerate(["Lot", "Date", "Quantité", "Statut"], start=1):
        cell = ws.cell(row=r, column=c, value=h)
        cell.font = st["header_font"]; cell.fill = st["header_fill"]
        cell.alignment = st["center"]; cell.border = st["border"]
    r += 1
    for lot, date, qte, modele, statut in LOTS_TELEPHONES:
        ws.cell(row=r, column=1, value=lot).border = st["border"]
        ws.cell(row=r, column=2, value=date).border = st["border"]
        ws.cell(row=r, column=3, value=qte).border = st["border"]
        ws.cell(row=r, column=4, value=statut).border = st["border"]
        r += 1

    r += 1
    ws.cell(row=r, column=1, value="2. Fabrication (tCO2e)").font = st["section_font"]
    ws.cell(row=r, column=1).fill = st["section_fill"]
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=4)
    r += 1
    lignes = [
        ("Parc complet (14 000 téléphones) bas", f"{fabrication_parc(14_000)['bas']:.0f} t", "40 kg/unité"),
        ("Parc complet central", f"{fabrication_parc(14_000)['central']:.0f} t", "79,3 kg/unité"),
        ("Parc complet haut", f"{fabrication_parc(14_000)['haut']:.0f} t", "90 kg/unité"),
        ("LOT-2023 amorti 2025 (1/3)", f"{fab['central']:.0f} t", "13 242 × 12/36"),
        ("LOT-2023 (fourchette)", f"{fab['bas']:.0f} à {fab['haut']:.0f} t", "40 à 90 kg"),
    ]
    for label, val, source in lignes:
        ws.cell(row=r, column=1, value=label).border = st["border"]
        ws.cell(row=r, column=2, value=val).border = st["border"]
        ws.cell(row=r, column=3, value=source).border = st["border"]
        r += 1

    r += 1
    ws.cell(row=r, column=1, value="3. Vie utile gaspillée (P13)").font = st["section_font"]
    ws.cell(row=r, column=1).fill = st["section_fill"]
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=4)
    r += 1
    lignes2 = [
        ("Téléphones retirés (LOT-2020 + LOT-2023)", f"{fonc['retires']:,}", "P04"),
        ("Fonctionnaient encore (80 %)", f"{fonc['fonctionnels']:,.0f}", "P13"),
        ("Ne fonctionnaient plus", f"{fonc['non_fonctionnels']:,.0f}", ""),
        ("Pannes fréquentes", FAITS["pannes_frequentes"], "P13"),
    ]
    for label, val, source in lignes2:
        ws.cell(row=r, column=1, value=label).border = st["border"]
        ws.cell(row=r, column=2, value=val).border = st["border"]
        ws.cell(row=r, column=3, value=source).border = st["border"]
        r += 1

    r += 1
    ws.cell(row=r, column=1, value="4. Fin de vie (P09, P13)").font = st["section_font"]
    ws.cell(row=r, column=1).fill = st["section_fill"]
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=4)
    r += 1
    lignes3 = [
        ("Téléphones vendus au ferrailleur", f"{fdv['telephones_retires']:,}", "P09"),
        ("Prix unitaire", f"{FAITS['prix_ferrailleur_fcfa']} FCFA", "P09"),
        ("Valeur totale", f"{fdv['valeur_fcfa']:,.0f} FCFA (≈ {fdv['valeur_eur']:,.0f} €)", "P09"),
        ("Réinitialisation avant vente", "NON", "P09 (application désinstallée seulement)"),
        ("Serveurs retirés non effacés", f"{fdv['serveurs_non_effaces']}", "P13"),
        ("Fabrication de ces serveurs", f"{fdv['fabrication_serveurs_t']:.1f} t", "Boavizta 900 kg/serveur"),
    ]
    for label, val, source in lignes3:
        ws.cell(row=r, column=1, value=label).border = st["border"]
        ws.cell(row=r, column=2, value=val).border = st["border"]
        ws.cell(row=r, column=3, value=source).border = st["border"]
        if "NON" in str(val) or "non effacés" in label:
            ws.cell(row=r, column=2).fill = st["warn_fill"]
        r += 1

    r += 1
    ws.cell(row=r, column=1, value="5. Allongement de la durée de vie (36 → 60 mois)").font = st["section_font"]
    ws.cell(row=r, column=1).fill = st["section_fill"]
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=4)
    r += 1
    lignes4 = [
        ("Fabrication annuelle à 36 mois", f"{eco['fab_36_mois_t']:.0f} t/an", "14 000 / 3"),
        ("Fabrication annuelle à 60 mois", f"{eco['fab_60_mois_t']:.0f} t/an", "14 000 / 5"),
        ("Économie annuelle", f"{eco['economie_t']:.0f} t/an ({eco['economie_pct']:.0f} %)", "réf. commune : 148 t"),
    ]
    for label, val, source in lignes4:
        ws.cell(row=r, column=1, value=label).border = st["border"]
        ws.cell(row=r, column=2, value=val).border = st["border"]
        ws.cell(row=r, column=3, value=source).border = st["border"]
        r += 1

    for i, w in enumerate([42, 22, 25, 22], start=1):
        ws.column_dimensions[chr(64 + i)].width = w
    return ws


def onglet_application(wb):
    st = _styles()
    ws = _ajoute_ou_remplace(wb, "Application_v5")
    ws["A1"] = "Volet 3 — Application mobile v5 (Android 12)"
    ws["A1"].font = Font(bold=True, size=13, color="1F4E79")
    ws["A2"] = "Sources : P09, P10, P13"
    ws["A2"].font = Font(italic=True, size=10)

    ca = clients_app()
    cs = clients_sous_android_11()
    oi = obsolescence_induite()
    app = analyse_application()

    r = 4
    ws.cell(row=r, column=1, value="1. Application (P09, P10)").font = st["section_font"]
    ws.cell(row=r, column=1).fill = st["section_fill"]
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=3)
    r += 1
    lignes = [
        ("Version 3.0 (2022)", f"{app['v3_mo']} Mo", "P10"),
        ("Version 4.8 (2025)", f"{app['v4_mo']} Mo", "P10"),
        ("Alourdissement", f"× {app['ratio']:.1f}", "158 / 60"),
        ("Gain de poids", f"+{app['delta_mo']} Mo", ""),
        ("Mises à jour en 2025", f"{app['mises_a_jour']}", "P10"),
        ("Mo téléchargés / an si toutes installées", f"{app['mo_par_an_si_toutes']:,} Mo", "≈ 3,6 Go"),
        ("Kits de suivi publicitaire", "3", "P13"),
        ("Vidéos d'accueil", "présentes", "P13"),
    ]
    for label, val, source in lignes:
        ws.cell(row=r, column=1, value=label).border = st["border"]
        ws.cell(row=r, column=2, value=val).border = st["border"]
        ws.cell(row=r, column=3, value=source).border = st["border"]
        r += 1

    r += 1
    ws.cell(row=r, column=1, value="2. Impact sur les clients (P10, P13)").font = st["section_font"]
    ws.cell(row=r, column=1).fill = st["section_fill"]
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=3)
    r += 1
    lignes2 = [
        ("Clients actifs totaux", f"{ca['total_clients']:,}", "P02"),
        ("Part utilisateurs de l'app", f"{ca['part_app_pct']} % (hypothèse)", "P10"),
        ("Clients utilisateurs de l'app", f"{ca['clients_app']:,.0f}", "hypothèse : part des ops"),
        ("Part sous Android ≤ 11", f"{cs['part_android_11_pct']} %", "P10 + P13"),
        ("Clients sous Android ≤ 11", f"{cs['clients_sous_11']:,.0f}", "P13"),
        ("Android 12 exigé pour v5", "OUI", "P09"),
        ("Date prévue v5", "mars 2027", "P09"),
        ("Bascule possible sur USSD", "OUI (70 % du trafic)", "P02"),
    ]
    for label, val, source in lignes2:
        ws.cell(row=r, column=1, value=label).border = st["border"]
        ws.cell(row=r, column=2, value=val).border = st["border"]
        ws.cell(row=r, column=3, value=source).border = st["border"]
        if "Android ≤ 11" in label:
            ws.cell(row=r, column=2).fill = st["warn_fill"]
        r += 1

    r += 1
    ws.cell(row=r, column=1, value="3. Obsolescence induite (10 à 30 % changent)").font = st["section_font"]
    ws.cell(row=r, column=1).fill = st["section_fill"]
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=3)
    r += 1
    lignes3 = [
        ("Scénario bas (10 %)", f"{oi['bas_telephones']:,.0f} téléphones → {oi['bas_t']:.0f} t", "hors périmètre"),
        ("Scénario haut (30 %)", f"{oi['haut_telephones']:,.0f} téléphones → {oi['haut_t']:.0f} t", "hors périmètre"),
        ("Comparaison bilan 2025", "573 t", "plus que tout le bilan"),
    ]
    for label, val, source in lignes3:
        ws.cell(row=r, column=1, value=label).border = st["border"]
        ws.cell(row=r, column=2, value=val).border = st["border"]
        ws.cell(row=r, column=3, value=source).border = st["border"]
        r += 1

    r += 1
    ws.cell(row=r, column=1, value="4. Recommandations").font = st["section_font"]
    ws.cell(row=r, column=1).fill = st["section_fill"]
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=3)
    r += 1
    recos = [
        "Étudier une version 'lite' compatible Android 8-11 (rétroportage).",
        "Mesurer le poids des 3 kits publicitaires, animations et vidéos (P13).",
        "Reporter v5 si le pourcentage d'utilisateurs concernés reste élevé.",
        "Accompagner la migration : reconditionnement, reprise, information.",
        "Supprimer les traceurs publicitaires (gain de poids et de vie privée).",
    ]
    for txt in recos:
        ws.cell(row=r, column=1, value="• " + txt).border = st["border"]
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=3)
        r += 1

    for i, w in enumerate([42, 30, 30], start=1):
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
    onglet_materiel(wb)
    onglet_application(wb)
    wb.save(output)

    print(f"[OK] Volet 3 ajouté à {output.resolve()}")
    print(f"      Onglets : {', '.join(wb.sheetnames)}")
    print()
    print("=== Résultats clés ===")
    fab = fabrication_parc(14_000)
    fab2025 = fabrication_amortie_2025()
    fonc = telephones_retires_fonctionnels()
    fdv = fin_de_vie()
    eco = economie_allongement_60_mois()
    ca = clients_app()
    cs = clients_sous_android_11()
    oi = obsolescence_induite()
    app = analyse_application()
    print(f"Fabrication parc (14 000)    : {fab['central']:.0f} t (bas {fab['bas']:.0f}, haut {fab['haut']:.0f})")
    print(f"Part 2025 (LOT-2023)         : {fab2025['central']:.0f} t")
    print(f"Téléphones retirés           : {fonc['retires']:,} ({fonc['fonctionnels']:,.0f} fonctionnaient)")
    print(f"Fin de vie                   : {fdv['telephones_retires']:,} téléphones, {fdv['serveurs_non_effaces']} serveurs non effacés")
    print(f"Économie 36 → 60 mois        : {eco['economie_t']:.0f} t/an ({eco['economie_pct']:.0f} %)")
    print(f"Clients app                  : {ca['clients_app']:,.0f} (hypothèse)")
    print(f"Clients sous Android ≤ 11    : {cs['clients_sous_11']:,.0f}")
    print(f"Obsolescence induite         : {oi['bas_t']:.0f} à {oi['haut_t']:.0f} t")
    print(f"Application                  : {app['v3_mo']} Mo → {app['v4_mo']} Mo (× {app['ratio']:.1f})")


if __name__ == "__main__":
    main()