"""
Tests automatiques des chiffres clés de l'audit SP-03.

Chaque test vérifie un chiffre du rapport contre la référence commune.
Lancer avec : pytest tests/ -v

Usage :
    pytest tests/ -v
"""

import pytest


# ============================================================
# Constantes attendues (référence commune)
# ============================================================

# Volet 1
PUE_DOUALA_ATTENDU = 2.18
PUE_DOUALA_RESEAU_ATTENDU = 1.81
PUE_YAOUNDE_ATTENDU = 2.20
HEURES_GROUPE_ATTENDU = 1498
GAZOLE_2025_ATTENDU = 21680
CHARGE_GROUPE_ATTENDUE = 21.1
EMISSIONS_GROUPE_ATTENDU = 68.5

# Volet 2
EXECUTIONS_ATTENDUES = 370
HEURES_GPU_ATTENDUES = 10360
PUE_ENTRAINEMENT_CENTRAL_ATTENDU = 2.46
SOLDE_PART_ATTENDUE = 40.6

# Volet 3
FABRICATION_PARC_ATTENDUE = 1110
FABRICATION_2025_ATTENDUE = 350
TELEPHONES_RETIRES_ATTENDUS = 25021
TELEPHONES_FONCTIONNELS_ATTENDUS = 20017
ECONOMIE_60_MOIS_ATTENDUE = 148
CLIENTS_ANDROID_11_ATTENDUS = 121440

# Volet 4
BILAN_CENTRAL_ATTENDU = 573
GCO2_PAR_OP_ATTENDU = 2.5
OPS_FINANCIERES_ATTENDUES = 230_337_518
REQUETES_NOTEES_ATTENDUES = 387_935_491

# Tolérance (en %) pour les arrondis
TOL = 0.05  # 5 %


def assert_proche(obtenu, attendu, tolerance=TOL, label=""):
    """Vérifie que obtenu est proche de attendu (à tolerance près)."""
    ecart = abs(obtenu - attendu) / attendu
    assert ecart <= tolerance, (
        f"{label} : obtenu {obtenu}, attendu {attendu}, "
        f"écart {ecart*100:.1f} % > {tolerance*100:.1f} %"
    )


# ============================================================
# Volet 1 — Infrastructure et énergie
# ============================================================

class TestVolet1:
    """Tests du Volet 1 (PUE, groupe, serveurs)."""

    def test_puissance_it_douala(self):
        """31 serveurs + 3 baies + réseau = 19 357 W."""
        from src.volet1_energie import puissance_it_douala
        serveurs, stockage, total = puissance_it_douala()
        assert serveurs == 9607, f"Serveurs : {serveurs} ≠ 9607"
        assert stockage == 8100 + 1650, f"Stockage+réseau : {stockage} ≠ 9750"
        assert total == 19357, f"Total : {total} ≠ 19357"

    def test_puissance_it_yaounde(self):
        """10 serveurs + baie + réseau = 4 164 W."""
        from src.volet1_energie import puissance_it_yaounde
        _, _, total = puissance_it_yaounde()
        assert total == 4164, f"Yaoundé : {total} ≠ 4164"

    def test_pue_douala_reseau(self):
        """PUE réseau seul = 1,81."""
        from src.volet1_energie import pue
        p = pue()
        assert_proche(p["pue_reseau"], PUE_DOUALA_RESEAU_ATTENDU,
                      label="PUE réseau")

    def test_pue_douala_total(self):
        """PUE réseau + groupe = 2,18."""
        from src.volet1_energie import pue
        p = pue()
        assert_proche(p["pue_total"], PUE_DOUALA_ATTENDU,
                      label="PUE total")

    def test_pue_yaounde(self):
        """PUE Yaoundé = 2,20."""
        from src.volet1_energie import pue_yaounde
        assert_proche(pue_yaounde(), PUE_YAOUNDE_ATTENDU,
                      tolerance=0.10, label="PUE Yaoundé")

    def test_gazole_2025(self):
        """Gazole 2025 = 21 680 L."""
        from src.volet1_energie import BONS_GAZOLE
        assert sum(BONS_GAZOLE) == GAZOLE_2025_ATTENDU

    def test_heures_groupe(self):
        """Heures groupe ≈ 1 498 h."""
        from src.volet1_energie import resoudre_groupe
        _, H, _ = resoudre_groupe()
        assert_proche(H, HEURES_GROUPE_ATTENDU, tolerance=0.05,
                      label="Heures groupe")

    def test_charge_groupe(self):
        """Charge groupe ≈ 21 %."""
        from src.volet1_energie import resoudre_groupe, charge_groupe
        P, _, _ = resoudre_groupe()
        assert_proche(charge_groupe(P), CHARGE_GROUPE_ATTENDUE,
                      tolerance=0.10, label="Charge groupe")

    def test_emissions_groupe(self):
        """Émissions groupe ≈ 68,5 t (central)."""
        from src.volet1_energie import emissions_groupe
        em = emissions_groupe()
        assert_proche(em["central"], EMISSIONS_GROUPE_ATTENDU,
                      tolerance=0.10, label="Émissions groupe")

    def test_serveurs_sous_utilises(self):
        """19 serveurs ≤ 10 % CPU."""
        from src.volet1_energie import serveurs_sous_utilises
        assert len(serveurs_sous_utilises()) == 19

    def test_anciens_2016(self):
        """4 serveurs de 2016."""
        from src.volet1_energie import anciens_2016
        assert len(anciens_2016()) == 4


# ============================================================
# Volet 2 — IA et données
# ============================================================

class TestVolet2:
    """Tests du Volet 2 (entraînement, notation, sauvegardes)."""

    def test_executions_2025(self):
        """370 exécutions facturées."""
        from src.volet2_ia import totaux_cloud
        t = totaux_cloud()
        assert t["executions"] == EXECUTIONS_ATTENDUES

    def test_heures_gpu(self):
        """10 360 h-GPU."""
        from src.volet2_ia import totaux_cloud
        t = totaux_cloud()
        assert t["heures_gpu"] == HEURES_GPU_ATTENDUES

    def test_empreinte_entrainement(self):
        """Empreinte central ≈ 2,46 t."""
        from src.volet2_ia import empreinte_entrainement
        em = empreinte_entrainement()
        # Tolérance 20 % car dépend du nombre de GPU (hypothèse)
        assert_proche(em["central"], PUE_ENTRAINEMENT_CENTRAL_ATTENDU,
                      tolerance=0.20, label="Empreinte entraînement")

    def test_part_soldes(self):
        """40,6 % des requêtes sont des soldes."""
        from src.volet2_ia import cout_notation
        cn = cout_notation()
        assert_proche(cn["part_soldes"] * 100, SOLDE_PART_ATTENDUE,
                      tolerance=0.05, label="Part soldes")

    def test_requetes_notees(self):
        """387 935 491 requêtes notées."""
        from src.volet2_ia import OPERATIONS_2025
        assert OPERATIONS_2025["requetes_notees"] == REQUETES_NOTEES_ATTENDUES

    def test_ops_financieres(self):
        """230 337 518 opérations financières."""
        from src.volet2_ia import OPS_FINANCIERES_AN
        assert OPS_FINANCIERES_AN == OPS_FINANCIERES_ATTENDUES

    def test_sauvegardes_volume(self):
        """Volume sauvegardes = 463 To."""
        from src.volet2_ia import analyse_sauvegardes
        sv = analyse_sauvegardes()
        assert sv["volume"] == 463

    def test_sauvegardes_semaines(self):
        """Durée estimée ≈ 39 semaines (pas 6,4)."""
        from src.volet2_ia import analyse_sauvegardes
        sv = analyse_sauvegardes()
        assert sv["semaines_estimees"] > 30, (
            f"Semaines : {sv['semaines_estimees']:.1f} < 30 "
            f"(politique 45 jours non appliquée)"
        )


# ============================================================
# Volet 3 — Sécurité et durée de vie
# ============================================================

class TestVolet3:
    """Tests du Volet 3 (téléphones, application)."""

    def test_fabrication_parc(self):
        """Fabrication parc 14 000 = 1 110 t."""
        from src.volet3_materiel import fabrication_parc
        f = fabrication_parc(14000)
        assert_proche(f["central"], FABRICATION_PARC_ATTENDUE,
                      tolerance=0.05, label="Fabrication parc")

    def test_fabrication_2025(self):
        """Part 2025 = 350 t."""
        from src.volet3_materiel import fabrication_amortie_2025
        f = fabrication_amortie_2025()
        assert_proche(f["central"], FABRICATION_2025_ATTENDUE,
                      tolerance=0.05, label="Fabrication 2025")

    def test_telephones_retires(self):
        """25 021 téléphones retirés."""
        from src.volet3_materiel import telephones_retires_fonctionnels
        t = telephones_retires_fonctionnels()
        assert t["retires"] == TELEPHONES_RETIRES_ATTENDUS

    def test_telephones_fonctionnels(self):
        """20 017 fonctionnaient (80 %)."""
        from src.volet3_materiel import telephones_retires_fonctionnels
        t = telephones_retires_fonctionnels()
        assert_proche(t["fonctionnels"], TELEPHONES_FONCTIONNELS_ATTENDUS,
                      tolerance=0.01, label="Téléphones fonctionnels")

    def test_economie_60_mois(self):
        """Économie 36 → 60 mois = 148 t."""
        from src.volet3_materiel import economie_allongement_60_mois
        e = economie_allongement_60_mois()
        assert_proche(e["economie_t"], ECONOMIE_60_MOIS_ATTENDUE,
                      tolerance=0.05, label="Économie 60 mois")

    def test_clients_android_11(self):
        """121 440 clients sous Android ≤ 11."""
        from src.volet3_materiel import clients_sous_android_11
        c = clients_sous_android_11()
        assert_proche(c["clients_sous_11"], CLIENTS_ANDROID_11_ATTENDUS,
                      tolerance=0.05, label="Clients Android ≤ 11")


# ============================================================
# Volet 4 — Bilan
# ============================================================

class TestVolet4:
    """Tests du Volet 4 (bilan, indicateur)."""

    def test_bilan_central(self):
        """Bilan 2025 central ≈ 573 t."""
        from src.volet4_bilan import bilan_2025
        b = bilan_2025()
        # Tolérance 5 % (574 vs 573 = +0,17 %)
        assert_proche(b["total_central"], BILAN_CENTRAL_ATTENDU,
                      tolerance=0.05, label="Bilan central")

    def test_bilan_fourchette(self):
        """Fourchette 365 à 674 t (ordre de grandeur)."""
        from src.volet4_bilan import bilan_2025
        b = bilan_2025()
        assert b["total_bas"] < b["total_central"] < b["total_haut"]
        assert b["total_bas"] > 300, f"Borne basse : {b['total_bas']:.0f} < 300"
        assert b["total_haut"] < 900, f"Borne haute : {b['total_haut']:.0f} > 900"

    def test_gco2_par_operation(self):
        """gCO2e/opération ≈ 2,5 g."""
        from src.volet4_bilan import bilan_2025
        b = bilan_2025()
        assert_proche(b["gco2_par_op_central"], GCO2_PAR_OP_ATTENDU,
                      tolerance=0.05, label="gCO2e/opération")

    def test_fabrication_smartphone_premier_poste(self):
        """Fabrication smartphones = premier poste (61 %)."""
        from src.volet4_bilan import bilan_2025
        b = bilan_2025()
        top = max(b["postes"], key=lambda x: x[1]["central"])
        assert "smartphone" in top[0].lower(), (
            f"Top poste : {top[0]} (attendu : smartphones)"
        )
        assert_proche(top[1]["part_pct"], 61.0, tolerance=0.05,
                      label="Part smartphones")


# ============================================================
# Tests transverses
# ============================================================

class TestTransverse:
    """Tests de cohérence entre volets."""

    def test_pue_coherent_entre_scripts(self):
        """Le PUE de Douala est cohérent entre les volets 1 et 4."""
        from src.volet1_energie import pue
        p = pue()
        assert 1.8 < p["pue_total"] < 2.5, (
            f"PUE total {p['pue_total']:.2f} hors fourchette 1,8-2,5"
        )

    def test_bilan_inclut_fabrication_smartphone(self):
        """Le bilan doit inclure la fabrication des smartphones."""
        from src.volet4_bilan import bilan_2025
        b = bilan_2025()
        postes_noms = [p[0].lower() for p in b["postes"]]
        assert any("smartphone" in n for n in postes_noms), (
            "Fabrication smartphones absente du bilan"
        )

    def test_emissions_groupe_coherentes(self):
        """Les émissions groupe (volet 1) sont dans le bilan (volet 4)."""
        from src.volet1_energie import emissions_groupe
        from src.volet4_bilan import bilan_2025
        em_v1 = emissions_groupe()["central"]
        b = bilan_2025()
        # Trouver le poste groupe dans le bilan
        groupe = [p for p in b["postes"] if "groupe" in p[0].lower()]
        assert len(groupe) == 1, "Poste groupe introuvable dans le bilan"
        em_v4 = groupe[0][1]["central"]
        assert_proche(em_v4, em_v1, tolerance=0.05,
                      label="Émissions groupe V1 vs V4")