import streamlit as st

# Votre fonction de calcul (copiée depuis le dernier exemple)
def calculer_rentabilite_olives_vs_huile(Q, R, P_huile, C_base, F_transfo):
    # ... [Corps de la fonction omis pour la concision] ...
    # (Assurez-vous de copier le corps complet de la fonction ici)
    prix_kg_olives = C_base * R
    revenu_net_olives = Q * prix_kg_olives

    quantite_huile_kg = Q * R
    revenu_brut_huile = quantite_huile_kg * P_huile
    frais_transfo_totaux = Q * F_transfo
    revenu_net_huile = revenu_brut_huile - frais_transfo_totaux

    return revenu_net_olives, revenu_net_huile

# --- Interface Streamlit ---

st.set_page_config(page_title="Rentabilité Olives 🇹🇳", layout="centered")
st.title("Outil de Rentabilité Olives vs Huile")
st.markdown("---")

# Inputs pour l'utilisateur
col1, col2 = st.columns(2)
Q = col1.number_input("1. Quantité d'olives (kg)", value=1000.0, min_value=1.0)
R = col2.number_input("2. Rendement (R) (ex: 0.18)", value=0.18, min_value=0.01, max_value=1.0)

st.subheader("Paramètres de Prix et Coûts")
P_huile = st.number_input("3. Prix du kg d'huile (DT)", value=13.0, min_value=1.0)
C_base = st.number_input("4. Coût de Base (DT)", value=11.0, min_value=1.0)
F_transfo = st.number_input("5. Frais Transfo/kg Olives (DT)", value=0.23, min_value=0.0)

st.markdown("---")

# Calcul et affichage
if st.button("CALCULER LA RENTABILITÉ", type="primary"):
    revenu_olives, revenu_huile = calculer_rentabilite_olives_vs_huile(
        Q, R, P_huile, C_base, F_transfo
    )

    col_res1, col_res2, col_dec = st.columns(3)

    col_res1.metric("Revenu Olives 🫒", f"{revenu_olives:,.2f} DT")
    col_res2.metric("Revenu Huile 🧪", f"{revenu_huile:,.2f} DT")

    if revenu_huile > revenu_olives:
        col_dec.success("✅ Vendre l'Huile (Plus rentable)")
        st.info(f"Différence de gain : **{(revenu_huile - revenu_olives):.2f} DT**")
    elif revenu_olives > revenu_huile:
        col_dec.error("❌ Vendre les Olives (Plus rentable)")
        st.info(f"Différence de gain : **{(revenu_olives - revenu_huile):.2f} DT**")
    else:
        col_dec.warning("⏸ Équilibre (Même rentabilité)")