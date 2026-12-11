"""
Génère l'onglet 'Hypotheses' du tableur calculs.xlsx.
Tous les facteurs, fourchettes et sources du dossier SP-03.

Référence : data/reference/00_Reference_commune_SP-03.md (section 6.2)
            Cours Green IT diapo 18 (intensités carbone)

Usage :
    python -m src.hypotheses
"""

from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side


# ============================================================
# 1. FACTEURS D'ÉMISSION (avec fourchettes basse / centrale / haute)
# ============================================================
# Chaque facteur est un dict :
#   label       : nom lisible
#   unite       : unité
#   bas         : valeur basse
#   central     : valeur centrale retenue
#   haut        : valeur haute
#   source      : source (pièce ou lien externe + date de consultation)
#   statut      : "OK" (vérifié) ou "A_SOURCER" (à vérifier par l'équipe)

FACTEURS = [
    # --- Électricité réseaux ---
    {
        "categorie": "Électricité - réseaux",
        "label": "Intensité carbone réseau Cameroun",
        "unite": "gCO2e/kWh",
        "bas": 200, "central": 226, "haut": 250,
        "source": "Cours Green IT diapo 18 (CodeCarbon 2024, 72% hydro)",
        "statut": "OK",
    },
    {
        "categorie": "Électricité - réseaux",
        "label": "Intensité carbone réseau Allemagne (Francfort)",
        "unite": "gCO2e/kWh",
        "bas": 300, "central": 350, "haut": 420,
        "source": "Ember 2025 [À SOURCER : rouvrir et vérifier]",
        "statut": "A_SOURCER",
    },
    # --- Groupe électrogène ---
    {
        "categorie": "Groupe électrogène",
        "label": "Facteur gazole non routier",
        "unite": "kgCO2e/L",
        "bas": 2.7, "central": 3.16, "haut": 3.3,
        "source": "ADEME Base Carbone 14015 (±10%) [À SOURCER]",
        "statut": "A_SOURCER",
    },
    {
        "categorie": "Groupe électrogène",
        "label": "Contrôle croisé intensité groupe 250 kVA",
        "unite": "gCO2e/kWh",
        "bas": 1100, "central": 1300, "haut": 1900,
        "source": "Cours Green IT diapo 18 (CCNUCC, groupe 15-35 kW — limite : 250 kVA hors plage)",
        "statut": "OK",
    },
    # --- Cloud ---
    {
        "categorie": "Cloud",
        "label": "Intensité carbone cloud Allemagne (contrôle)",
        "unite": "gCO2e/kWh",
        "bas": 300, "central": 350, "haut": 420,
        "source": "cf. réseau Allemagne ; P08 ne publie pas l'intensité",
        "statut": "A_SOURCER",
    },
    {
        "categorie": "Cloud",
        "label": "PUE fournisseur cloud NimbusCloud",
        "unite": "sans unité",
        "bas": 1.15, "central": 1.2, "haut": 1.3,
        "source": "P08, page 1",
        "statut": "OK",
    },
    {
        "categorie": "Cloud",
        "label": "Puissance GPU accélérateur 80 Go",
        "unite": "kW",
        "bas": 0.35, "central": 0.40, "haut": 0.45,
        "source": "P08, page 1 (400 W nominal)",
        "statut": "OK",
    },
    # --- Fabrication terminaux ---
    {
        "categorie": "Fabrication",
        "label": "Fabrication smartphone agent",
        "unite": "kgCO2e/unité",
        "bas": 40, "central": 79.3, "haut": 90,
        "source": "impactco2.fr [À SOURCER : date de consultation]",
        "statut": "A_SOURCER",
    },
    {
        "categorie": "Fabrication",
        "label": "Fabrication terminal de paiement (TPE)",
        "unite": "kgCO2e/unité",
        "bas": 40, "central": 79.3, "haut": 90,
        "source": "Hypothèse groupe : assimilé smartphone (référence commune, Hypothèses)",
        "statut": "OK",
    },
    {
        "categorie": "Fabrication",
        "label": "Fabrication serveur",
        "unite": "kgCO2e/unité",
        "bas": 460, "central": 900, "haut": 2087,
        "source": "Boavizta API v1 server [À SOURCER : date] ; cours diapo 46 (479 kg pour tour Dell T360)",
        "statut": "A_SOURCER",
    },
    {
        "categorie": "Fabrication",
        "label": "Fabrication baie de stockage (assimilée 2 serveurs)",
        "unite": "kgCO2e/unité",
        "bas": 920, "central": 1800, "haut": 4174,
        "source": "Hypothèse groupe : baie = 2 serveurs",
        "statut": "OK",
    },
    # --- Recharge ---
    {
        "categorie": "Recharge",
        "label": "Recharge annuelle par terminal (smartphone ou TPE)",
        "unite": "kWh/an",
        "bas": 5, "central": 7, "haut": 10,
        "source": "Hypothèse groupe (référence commune, Hypothèses)",
        "statut": "OK",
    },
    # --- Stockage cloud ---
    {
        "categorie": "Cloud",
        "label": "Facteur stockage cloud",
        "unite": "Wh/To/h",
        "bas": 0.50, "central": 0.65, "haut": 0.80,
        "source": "cloudcarbonfootprint.org/docs/methodology [À SOURCER : date]",
        "statut": "A_SOURCER",
    },
]


# ============================================================
# 2. HYPOTHÈSES STRUCTURELLES (durée de vie, périmètre, etc.)
# ============================================================

HYPOTHESES = [
    {
        "label": "Durée de vie serveur (amortissement fabrication)",
        "valeur": 5,
        "unite": "ans",
        "justification": "P09 : amortis sur 5 ans ; hypothèse groupe",
        "source": "P09, page 1",
    },
    {
        "label": "Durée de vie smartphone agent",
        "valeur": 3,
        "unite": "ans (36 mois)",
        "justification": "Cycle de renouvellement réel constaté (P04, P09)",
        "source": "P04 onglet Terminaux + P09",
    },
    {
        "label": "Durée de vie TPE",
        "valeur": 5,
        "unite": "ans",
        "justification": "Hypothèse groupe (pas d'info dans P09 pour les TPE)",
        "source": "Hypothèse",
    },
    {
        "label": "Nombre de copies des archives cloud",
        "valeur": 3,
        "unite": "copies",
        "justification": "Hypothèse groupe (réplication standard 3 copies)",
        "source": "Hypothèse",
    },
    {
        "label": "Facteur serveur hôte GPU (CPU + RAM + stockage)",
        "valeur": 1.5,
        "unite": "×",
        "justification": "Hypothèse groupe (serveur hôte = 1,5 × GPU)",
        "source": "Hypothèse",
    },
    {
        "label": "Nombre de serveurs équivalents pour une baie de stockage",
        "valeur": 2,
        "unite": "serveurs",
        "justification": "Hypothèse groupe",
        "source": "Hypothèse",
    },
    {
        "label": "Nombre de serveurs équivalents pour le réseau Douala",
        "valeur": 3,
        "unite": "serveurs",
        "justification": "Hypothèse groupe",
        "source": "Hypothèse",
    },
    {
        "label": "Nombre de serveurs équivalents pour le réseau Yaoundé",
        "valeur": 2,
        "unite": "serveurs",
        "justification": "Hypothèse groupe",
        "source": "Hypothèse",
    },
    {
        "label": "Heures de fonctionnement annuelles (hypothèse 24/7)",
        "valeur": 8760,
        "unite": "h/an",
        "justification": "365 jours × 24 h ; les mesures PDU P04 sont appliquées à l'année 2025",
        "source": "Hypothèse + P13",
    },
    {
        "label": "Opérations financières 2025",
        "valeur": 230_337_518,
        "unite": "opérations",
        "justification": "Somme P10 (transferts + retraits + dépôts + paiements)",
        "source": "P10 onglet Opérations 2025",
    },
    {
        "label": "Requêtes notées par le modèle de fraude 2025",
        "valeur": 387_935_491,
        "unite": "requêtes",
        "justification": "Somme P10, y compris consultations de solde",
        "source": "P10 onglet Opérations 2025",
    },
    {
        "label": "Consultations de solde (non financières) 2025",
        "valeur": 157_597_973,
        "unite": "requêtes",
        "justification": "Colonne « Consultations de solde » de P10",
        "source": "P10 onglet Opérations 2025",
    },
    {
        "label": "Part des consultations de solde dans les requêtes notées",
        "valeur": round(157_597_973 / 387_935_491 * 100, 2),
        "unite": "%",
        "justification": "157 597 973 / 387 935 491",
        "source": "Calcul P10",
    },
    {
        "label": "Exécutions d'entraînement facturées 2025",
        "valeur": 370,
        "unite": "exécutions",
        "justification": "Somme colonne « Exécutions » de P08",
        "source": "P08, page 1",
    },
    {
        "label": "Heures-GPU facturées 2025",
        "valeur": 10_360,
        "unite": "h-GPU",
        "justification": "Somme colonne « Heures-GPU » de P08",
        "source": "P08, page 1",
    },
    {
        "label": "Gazole livré 2025",
        "valeur": 21_680,
        "unite": "L",
        "justification": "Somme des bons de livraison P06 (cuve pleine 1/1 et 31/12 selon P13)",
        "source": "P06, page 1 + P13",
    },
    {
        "label": "Électricité réseau Douala 2025",
        "valeur": 306_781,
        "unite": "kWh",
        "justification": "Somme colonne « Douala kWh réseau » de P05",
        "source": "P05, page 1",
    },
    {
        "label": "Électricité réseau Yaoundé 2025",
        "valeur": 80_341,
        "unite": "kWh",
        "justification": "Somme colonne « Yaoundé kWh réseau » de P05",
        "source": "P05, page 1",
    },
]


# ============================================================
# 3. GÉNÉRATION DU FICHIER EXCEL
# ============================================================

def generer_hypotheses(output_path: Path = Path("output/calculs.xlsx")) -> Path:
    """Génère (ou met à jour) l'onglet Hypotheses du tableur."""
    output_path.parent.mkdir(parents=True, exist_ok=True)

    # Si le fichier existe, on le charge, sinon on le crée
    if output_path.exists():
        from openpyxl import load_workbook
        wb = load_workbook(output_path)
        if "Hypotheses" in wb.sheetnames:
            del wb["Hypotheses"]
    else:
        wb = Workbook()
        # Supprime la feuille par défaut
        if "Sheet" in wb.sheetnames:
            del wb["Sheet"]

    ws = wb.create_sheet("Hypotheses", 0)

    # --- Styles ---
    header_font = Font(bold=True, color="FFFFFF")
    header_fill = PatternFill("solid", fgColor="1F4E79")
    section_font = Font(bold=True, size=12, color="1F4E79")
    section_fill = PatternFill("solid", fgColor="DDEBF7")
    warn_fill = PatternFill("solid", fgColor="FFE699")
    thin = Side(style="thin", color="BFBFBF")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)

    # --- Titre ---
    ws["A1"] = "Audit Green IT SanagaPay — dossier SP-03"
    ws["A1"].font = Font(bold=True, size=14, color="1F4E79")
    ws["A2"] = "Onglet Hypotheses — tous les facteurs et hypothèses du bilan 2025"
    ws["A2"].font = Font(italic=True, size=11)
    ws["A3"] = "Sources externes à vérifier : marquées A_SOURCER (fond jaune)"
    ws["A3"].font = Font(italic=True, size=10, color="C00000")

    # --- Tableau 1 : Facteurs d'émission ---
    row = 5
    ws.cell(row=row, column=1, value="1. FACTEURS D'ÉMISSION (avec fourchettes)").font = section_font
    ws.cell(row=row, column=1).fill = section_fill
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=8)
    row += 1

    headers = ["Catégorie", "Facteur", "Unité", "Bas", "Central", "Haut",
               "Source", "Statut"]
    for col, h in enumerate(headers, start=1):
        c = ws.cell(row=row, column=col, value=h)
        c.font = header_font
        c.fill = header_fill
        c.alignment = Alignment(horizontal="center", vertical="center")
        c.border = border
    row += 1

    for f in FACTEURS:
        ws.cell(row=row, column=1, value=f["categorie"]).border = border
        ws.cell(row=row, column=2, value=f["label"]).border = border
        ws.cell(row=row, column=3, value=f["unite"]).border = border
        ws.cell(row=row, column=4, value=f["bas"]).border = border
        ws.cell(row=row, column=5, value=f["central"]).border = border
        ws.cell(row=row, column=6, value=f["haut"]).border = border
        ws.cell(row=row, column=7, value=f["source"]).border = border
        ws.cell(row=row, column=8, value=f["statut"]).border = border
        if f["statut"] == "A_SOURCER":
            ws.cell(row=row, column=8).fill = warn_fill
        row += 1

    # --- Tableau 2 : Hypothèses structurelles ---
    row += 2
    ws.cell(row=row, column=1, value="2. HYPOTHÈSES STRUCTURELLES").font = section_font
    ws.cell(row=row, column=1).fill = section_fill
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=8)
    row += 1

    headers2 = ["Hypothèse", "Valeur", "Unité", "Justification", "Source"]
    for col, h in enumerate(headers2, start=1):
        c = ws.cell(row=row, column=col, value=h)
        c.font = header_font
        c.fill = header_fill
        c.alignment = Alignment(horizontal="center", vertical="center")
        c.border = border
    row += 1

    for h in HYPOTHESES:
        ws.cell(row=row, column=1, value=h["label"]).border = border
        ws.cell(row=row, column=2, value=h["valeur"]).border = border
        ws.cell(row=row, column=3, value=h["unite"]).border = border
        ws.cell(row=row, column=4, value=h["justification"]).border = border
        ws.cell(row=row, column=5, value=h["source"]).border = border
        row += 1

    # --- Largeurs de colonnes ---
    widths = [22, 45, 15, 12, 12, 12, 55, 14]
    for i, w in enumerate(widths, start=1):
        ws.column_dimensions[chr(64 + i)].width = w

    wb.save(output_path)
    return output_path


def main():
    out = generer_hypotheses()
    print(f"[OK] Tableur généré : {out.resolve()}")
    print(f"      Onglets : {', '.join(__import__('openpyxl').load_workbook(out).sheetnames)}")
    print(f"      Facteurs d'émission : {len(FACTEURS)}")
    print(f"      Hypothèses structurelles : {len(HYPOTHESES)}")


if __name__ == "__main__":
    main()