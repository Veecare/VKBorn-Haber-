import streamlit as st
import pandas as pd

# Define the Born-Haber cycle data for multiple compounds
# The data includes the overall reaction, enthalpy of formation, and a list of steps.
# Each step has a name, symbol, chemical equation, value, and explanation.
BORN_HABER_DATA = {
    "NaCl": {
        "title": "Born-Haber Cycle for Sodium Chloride (NaCl)",
        "overall_reaction": "$$Na(s) + \\frac{1}{2}Cl_2(g) \\rightarrow NaCl(s)$$",
        "enthalpy_formation": -411,
        "steps": [
            {
                "name": "Enthalpy of Atomization (Sublimation)",
                "symbol": "$$\\Delta H_{\\text{sub}}$$",
                "equation": "$$Na(s) \\rightarrow Na(g)$$",
                "value": 107,
                "explanation": "The energy required to convert one mole of solid sodium into gaseous sodium atoms."
            },
            {
                "name": "First Ionization Energy",
                "symbol": "$$\\Delta H_{\\text{ion}}$$",
                "equation": "$$Na(g) \\rightarrow Na^+(g) + e^-$$",
                "value": 496,
                "explanation": "The energy required to remove one electron from a gaseous sodium atom."
            },
            {
                "name": "Enthalpy of Atomization (Bond Dissociation)",
                "symbol": "$$\\Delta H_{\\text{dis}}$$",
                "equation": "$$\\frac{1}{2}Cl_2(g) \\rightarrow Cl(g)$$",
                "value": 121.5,
                "explanation": "The energy required to break the covalent bonds in chlorine gas to form one mole of gaseous chlorine atoms."
            },
            {
                "name": "First Electron Affinity",
                "symbol": "$$\\Delta H_{\\text{EA}}$$",
                "equation": "$$Cl(g) + e^- \\rightarrow Cl^-(g)$$",
                "value": -349,
                "explanation": "The energy change when one mole of gaseous chlorine atoms gains one electron."
            },
            {
                "name": "Lattice Enthalpy",
                "symbol": "$$\\Delta H_{\\text{lat}}$$",
                "equation": "$$Na^+(g) + Cl^-(g) \\rightarrow NaCl(s)$$",
                "value": -787,
                "explanation": "The energy change when one mole of an ionic compound is formed from its gaseous ions."
            },
        ]
    },
    "MgO": {
        "title": "Born-Haber Cycle for Magnesium Oxide (MgO)",
        "overall_reaction": "$$Mg(s) + \\frac{1}{2}O_2(g) \\rightarrow MgO(s)$$",
        "enthalpy_formation": -602,
        "steps": [
            {
                "name": "Enthalpy of Atomization (Sublimation)",
                "symbol": "$$\\Delta H_{\\text{sub}}$$",
                "equation": "$$Mg(s) \\rightarrow Mg(g)$$",
                "value": 148,
                "explanation": "The energy required to convert one mole of solid magnesium into gaseous magnesium atoms."
            },
            {
                "name": "First Ionization Energy",
                "symbol": "$$\\Delta H_{\\text{ion1}}$$",
                "equation": "$$Mg(g) \\rightarrow Mg^+(g) + e^-$$",
                "value": 738,
                "explanation": "The energy required to remove the first electron from a gaseous magnesium atom."
            },
            {
                "name": "Second Ionization Energy",
                "symbol": "$$\\Delta H_{\\text{ion2}}$$",
                "equation": "$$Mg^+(g) \\rightarrow Mg^{2+}(g) + e^-$$",
                "value": 1451,
                "explanation": "The energy required to remove the second electron from a gaseous magnesium ion."
            },
            {
                "name": "Enthalpy of Atomization (Bond Dissociation)",
                "symbol": "$$\\Delta H_{\\text{dis}}$$",
                "equation": "$$\\frac{1}{2}O_2(g) \\rightarrow O(g)$$",
                "value": 249,
                "explanation": "The energy required to break the covalent bonds in oxygen gas to form one mole of gaseous oxygen atoms."
            },
            {
                "name": "First Electron Affinity",
                "symbol": "$$\\Delta H_{\\text{EA1}}$$",
                "equation": "$$O(g) + e^- \\rightarrow O^-(g)$$",
                "value": -141,
                "explanation": "The energy change when one mole of gaseous oxygen atoms gains one electron."
            },
            {
                "name": "Second Electron Affinity",
                "symbol": "$$\\Delta H_{\\text{EA2}}$$",
                "equation": "$$O^-(g) + e^- \\rightarrow O^{2-}(g)$$",
                "value": 744,
                "explanation": "The energy change when one mole of a gaseous oxide ion gains a second electron. This process is endothermic due to electron-electron repulsion."
            },
            {
                "name": "Lattice Enthalpy",
                "symbol": "$$\\Delta H_{\\text{lat}}$$",
                "equation": "$$Mg^{2+}(g) + O^{2-}(g) \\rightarrow MgO(s)$$",
                "value": -3791,
                "explanation": "The energy change when one mole of an ionic compound is formed from its gaseous ions."
            },
        ]
    },
    "CaCl2": {
        "title": "Born-Haber Cycle for Calcium Chloride (CaCl₂)",
        "overall_reaction": "$$Ca(s) + Cl_2(g) \\rightarrow CaCl_2(s)$$",
        "enthalpy_formation": -796,
        "steps": [
            {
                "name": "Enthalpy of Atomization (Sublimation)",
                "symbol": "$$\\Delta H_{\\text{sub}}$$",
                "equation": "$$Ca(s) \\rightarrow Ca(g)$$",
                "value": 178,
                "explanation": "The energy required to convert one mole of solid calcium into gaseous calcium atoms."
            },
            {
                "name": "First Ionization Energy",
                "symbol": "$$\\Delta H_{\\text{ion1}}$$",
                "equation": "$$Ca(g) \\rightarrow Ca^+(g) + e^-$$",
                "value": 590,
                "explanation": "The energy required to remove the first electron from a gaseous calcium atom."
            },
            {
                "name": "Second Ionization Energy",
                "symbol": "$$\\Delta H_{\\text{ion2}}$$",
                "equation": "$$Ca^+(g) \\rightarrow Ca^{2+}(g) + e^-$$",
                "value": 1145,
                "explanation": "The energy required to remove the second electron from a gaseous calcium ion."
            },
            {
                "name": "Enthalpy of Atomization (Bond Dissociation)",
                "symbol": "$$\\Delta H_{\\text{dis}}$$",
                "equation": "$$Cl_2(g) \\rightarrow 2Cl(g)$$",
                "value": 243,
                "explanation": "The energy required to break the covalent bond in chlorine gas to form two moles of gaseous chlorine atoms."
            },
            {
                "name": "First Electron Affinity (x2)",
                "symbol": "$$\\Delta H_{\\text{EA}}$$",
                "equation": "$$2Cl(g) + 2e^- \\rightarrow 2Cl^-(g)$$",
                "value": -698,
                "explanation": "The energy change when two moles of gaseous chlorine atoms gain one electron each."
            },
            {
                "name": "Lattice Enthalpy",
                "symbol": "$$\\Delta H_{\\text{lat}}$$",
                "equation": "$$Ca^{2+}(g) + 2Cl^-(g) \\rightarrow CaCl_2(s)$$",
                "value": -2254,
                "explanation": "The energy change when one mole of an ionic compound is formed from its gaseous ions."
            },
        ]
    },
    "Na2O": {
        "title": "Born-Haber Cycle for Sodium Oxide (Na₂O)",
        "overall_reaction": "$$2Na(s) + \\frac{1}{2}O_2(g) \\rightarrow Na_2O(s)$$",
        "enthalpy_formation": -414,
        "steps": [
            {
                "name": "Enthalpy of Atomization (Sublimation) (x2)",
                "symbol": "$$\\Delta H_{\\text{sub}}$$",
                "equation": "$$2Na(s) \\rightarrow 2Na(g)$$",
                "value": 214,
                "explanation": "The energy required to convert two moles of solid sodium into gaseous sodium atoms."
            },
            {
                "name": "First Ionization Energy (x2)",
                "symbol": "$$\\Delta H_{\\text{ion}}$$",
                "equation": "$$2Na(g) \\rightarrow 2Na^+(g) + 2e^-$$",
                "value": 992,
                "explanation": "The energy required to remove one electron from each of the two moles of gaseous sodium atoms."
            },
            {
                "name": "Enthalpy of Atomization (Bond Dissociation)",
                "symbol": "$$\\Delta H_{\\text{dis}}$$",
                "equation": "$$\\frac{1}{2}O_2(g) \\rightarrow O(g)$$",
                "value": 249,
                "explanation": "The energy required to break the covalent bonds in oxygen gas to form one mole of gaseous oxygen atoms."
            },
            {
                "name": "First Electron Affinity",
                "symbol": "$$\\Delta H_{\\text{EA1}}$$",
                "equation": "$$O(g) + e^- \\rightarrow O^-(g)$$",
                "value": -141,
                "explanation": "The energy change when one mole of gaseous oxygen atoms gains one electron."
            },
            {
                "name": "Second Electron Affinity",
                "symbol": "$$\\Delta H_{\\text{EA2}}$$",
                "equation": "$$O^-(g) + e^- \\rightarrow O^{2-}(g)$$",
                "value": 744,
                "explanation": "The energy change when one mole of a gaseous oxide ion gains a second electron. This process is endothermic due to electron-electron repulsion."
            },
            {
                "name": "Lattice Enthalpy",
                "symbol": "$$\\Delta H_{\\text{lat}}$$",
                "equation": "$$2Na^+(g) + O^{2-}(g) \\rightarrow Na_2O(s)$$",
                "value": -2472,
                "explanation": "The energy change when one mole of an ionic compound is formed from its gaseous ions."
            },
        ]
    },
    "CaBr2": {
        "title": "Born-Haber Cycle for Calcium Bromide (CaBr₂)",
        "overall_reaction": "$$Ca(s) + Br_2(l) \\rightarrow CaBr_2(s)$$",
        "enthalpy_formation": -675,
        "steps": [
            {
                "name": "Enthalpy of Atomization (Sublimation)",
                "symbol": "$$\\Delta H_{\\text{sub}}$$",
                "equation": "$$Ca(s) \\rightarrow Ca(g)$$",
                "value": 178,
                "explanation": "The energy required to convert one mole of solid calcium into gaseous calcium atoms."
            },
            {
                "name": "First Ionization Energy",
                "symbol": "$$\\Delta H_{\\text{ion1}}$$",
                "equation": "$$Ca(g) \\rightarrow Ca^+(g) + e^-$$",
                "value": 590,
                "explanation": "The energy required to remove the first electron from a gaseous calcium atom."
            },
            {
                "name": "Second Ionization Energy",
                "symbol": "$$\\Delta H_{\\text{ion2}}$$",
                "equation": "$$Ca^+(g) \\rightarrow Ca^{2+}(g) + e^-$$",
                "value": 1145,
                "explanation": "The energy required to remove the second electron from a gaseous calcium ion."
            },
            {
                "name": "Enthalpy of Atomization (Bond Dissociation)",
                "symbol": "$$\\Delta H_{\\text{dis}}$$",
                "equation": "$$Br_2(l) \\rightarrow 2Br(g)$$",
                "value": 193,
                "explanation": "The energy required to break the covalent bond in liquid bromine to form two moles of gaseous bromine atoms."
            },
            {
                "name": "First Electron Affinity (x2)",
                "symbol": "$$\\Delta H_{\\text{EA}}$$",
                "equation": "$$2Br(g) + 2e^- \\rightarrow 2Br^-(g)$$",
                "value": -650,
                "explanation": "The energy change when two moles of gaseous bromine atoms gain one electron each."
            },
            {
                "name": "Lattice Enthalpy",
                "symbol": "$$\\Delta H_{\\text{lat}}$$",
                "equation": "$$Ca^{2+}(g) + 2Br^-(g) \\rightarrow CaBr_2(s)$$",
                "value": -2131,
                "explanation": "The energy change when one mole of an ionic compound is formed from its gaseous ions."
            },
        ]
    },
    "CaO": {
        "title": "Born-Haber Cycle for Calcium Oxide (CaO)",
        "overall_reaction": "$$Ca(s) + \\frac{1}{2}O_2(g) \\rightarrow CaO(s)$$",
        "enthalpy_formation": -635,
        "steps": [
            {
                "name": "Enthalpy of Atomization (Sublimation)",
                "symbol": "$$\\Delta H_{\\text{sub}}$$",
                "equation": "$$Ca(s) \\rightarrow Ca(g)$$",
                "value": 178,
                "explanation": "The energy required to convert one mole of solid calcium into gaseous calcium atoms."
            },
            {
                "name": "First Ionization Energy",
                "symbol": "$$\\Delta H_{\\text{ion1}}$$",
                "equation": "$$Ca(g) \\rightarrow Ca^+(g) + e^-$$",
                "value": 590,
                "explanation": "The energy required to remove the first electron from a gaseous calcium atom."
            },
            {
                "name": "Second Ionization Energy",
                "symbol": "$$\\Delta H_{\\text{ion2}}$$",
                "equation": "$$Ca^+(g) \\rightarrow Ca^{2+}(g) + e^-$$",
                "value": 1145,
                "explanation": "The energy required to remove the second electron from a gaseous calcium ion."
            },
            {
                "name": "Enthalpy of Atomization (Bond Dissociation)",
                "symbol": "$$\\Delta H_{\\text{dis}}$$",
                "equation": "$$\\frac{1}{2}O_2(g) \\rightarrow O(g)$$",
                "value": 249,
                "explanation": "The energy required to break the covalent bonds in oxygen gas to form one mole of gaseous oxygen atoms."
            },
            {
                "name": "First Electron Affinity",
                "symbol": "$$\\Delta H_{\\text{EA1}}$$",
                "equation": "$$O(g) + e^- \\rightarrow O^-(g)$$",
                "value": -141,
                "explanation": "The energy change when one mole of gaseous oxygen atoms gains one electron."
            },
            {
                "name": "Second Electron Affinity",
                "symbol": "$$\\Delta H_{\\text{EA2}}$$",
                "equation": "$$O^-(g) + e^- \\rightarrow O^{2-}(g)$$",
                "value": 744,
                "explanation": "The energy change when one mole of a gaseous oxide ion gains a second electron. This process is endothermic due to electron-electron repulsion."
            },
            {
                "name": "Lattice Enthalpy",
                "symbol": "$$\\Delta H_{\\text{lat}}$$",
                "equation": "$$Ca^{2+}(g) + O^{2-}(g) \\rightarrow CaO(s)$$",
                "value": -3340,
                "explanation": "The energy change when one mole of an ionic compound is formed from its gaseous ions."
            },
        ]
    },
    "AlCl3": {
        "title": "Born-Haber Cycle for Aluminum Chloride (AlCl₃)",
        "overall_reaction": "$$Al(s) + \\frac{3}{2}Cl_2(g) \\rightarrow AlCl_3(s)$$",
        "enthalpy_formation": -704,
        "steps": [
            {
                "name": "Enthalpy of Atomization (Sublimation)",
                "symbol": "$$\\Delta H_{\\text{sub}}$$",
                "equation": "$$Al(s) \\rightarrow Al(g)$$",
                "value": 330,
                "explanation": "The energy required to convert one mole of solid aluminum into gaseous aluminum atoms."
            },
            {
                "name": "First Ionization Energy",
                "symbol": "$$\\Delta H_{\\text{ion1}}$$",
                "equation": "$$Al(g) \\rightarrow Al^+(g) + e^-$$",
                "value": 577,
                "explanation": "The energy required to remove the first electron from a gaseous aluminum atom."
            },
            {
                "name": "Second Ionization Energy",
                "symbol": "$$\\Delta H_{\\text{ion2}}$$",
                "equation": "$$Al^+(g) \\rightarrow Al^{2+}(g) + e^-$$",
                "value": 1817,
                "explanation": "The energy required to remove the second electron from a gaseous aluminum ion."
            },
            {
                "name": "Third Ionization Energy",
                "symbol": "$$\\Delta H_{\\text{ion3}}$$",
                "equation": "$$Al^{2+}(g) \\rightarrow Al^{3+}(g) + e^-$$",
                "value": 2745,
                "explanation": "The energy required to remove the third electron from a gaseous aluminum ion."
            },
            {
                "name": "Enthalpy of Atomization (Bond Dissociation)",
                "symbol": "$$\\Delta H_{\\text{dis}}$$",
                "equation": "$$\\frac{3}{2}Cl_2(g) \\rightarrow 3Cl(g)$$",
                "value": 364.5,
                "explanation": "The energy required to break the covalent bonds in chlorine gas to form three moles of gaseous chlorine atoms."
            },
            {
                "name": "First Electron Affinity (x3)",
                "symbol": "$$\\Delta H_{\\text{EA}}$$",
                "equation": "$$3Cl(g) + 3e^- \\rightarrow 3Cl^-(g)$$",
                "value": -1047,
                "explanation": "The energy change when three moles of gaseous chlorine atoms gain one electron each."
            },
            {
                "name": "Lattice Enthalpy",
                "symbol": "$$\\Delta H_{\\text{lat}}$$",
                "equation": "$$Al^{3+}(g) + 3Cl^-(g) \\rightarrow AlCl_3(s)$$",
                "value": -5490.5,
                "explanation": "The energy change when one mole of an ionic compound is formed from its gaseous ions."
            },
        ]
    }
}

# Initialize session state for the app
if 'current_compound' not in st.session_state:
    st.session_state.current_compound = "NaCl"
if 'step_index' not in st.session_state:
    st.session_state.step_index = 0
if 'show_all' not in st.session_state:
    st.session_state.show_all = False

def next_step():
    """Increments the step index."""
    if st.session_state.step_index < len(BORN_HABER_DATA[st.session_state.current_compound]["steps"]) - 1:
        st.session_state.step_index += 1

def previous_step():
    """Decrements the step index."""
    if st.session_state.step_index > 0:
        st.session_state.step_index -= 1

def show_all_steps():
    """Sets the show_all flag to True."""
    st.session_state.show_all = True

def hide_all_steps():
    """Sets the show_all flag to False and resets the step index."""
    st.session_state.show_all = False
    st.session_state.step_index = 0

def select_compound():
    """Handles the change of compound, resetting the view."""
    hide_all_steps()

# --- Streamlit UI Layout ---

st.set_page_config(
    page_title="Born-Haber Cycle",
    page_icon="🧪",
    layout="wide",
)

st.title("🧪 The Born-Haber Cycle Interactive Guide")
st.write("""
Welcome to the interactive guide for understanding the Born-Haber Cycle! 
Use the controls in the sidebar to navigate through the steps of converting elements to an ionic compound.
""")

# Sidebar for controls
st.sidebar.header("Controls")
compound_options = list(BORN_HABER_DATA.keys())
selected_compound = st.sidebar.selectbox("Select a Compound:", compound_options, index=compound_options.index(st.session_state.current_compound), on_change=select_compound, key="compound_select")
st.session_state.current_compound = selected_compound

current_data = BORN_HABER_DATA[st.session_state.current_compound]
num_steps = len(current_data["steps"])

# Navigation buttons
col1, col2 = st.sidebar.columns(2)
with col1:
    st.button("Previous", on_click=previous_step, disabled=st.session_state.step_index == 0 or st.session_state.show_all)
with col2:
    st.button("Next", on_click=next_step, disabled=st.session_state.step_index == num_steps - 1 or st.session_state.show_all)
    
if st.session_state.show_all:
    st.sidebar.button("Hide All", on_click=hide_all_steps)
else:
    st.sidebar.button("Show All", on_click=show_all_steps)

# Main content area
st.header(current_data["title"])

# Overall reaction and formation enthalpy
st.subheader("Overall Reaction")
st.latex(current_data["overall_reaction"])
st.markdown(f"**Standard Enthalpy of Formation, $\\Delta H_{{f}}$**: `{current_data['enthalpy_formation']} kJ/mol`")

st.markdown("---")

# Progress bar
if not st.session_state.show_all:
    progress_percent = (st.session_state.step_index + 1) / num_steps
    st.sidebar.markdown(f"**Step Progress: {st.session_state.step_index + 1}/{num_steps}**")
    st.sidebar.progress(progress_percent)

# Display steps
if st.session_state.show_all:
    steps_to_show = range(num_steps)
else:
    steps_to_show = [st.session_state.step_index]
    
total_sum = 0
for i in range(num_steps):
    step = current_data["steps"][i]
    total_sum += step["value"]
    
    # Check if the step should be displayed and apply color coding
    if i in steps_to_show or st.session_state.show_all:
        container = st.container()
        if i == st.session_state.step_index and not st.session_state.show_all:
            container.markdown("<h4 style='color: #4CAF50;'>Current Step: " + step["name"] + "</h4>", unsafe_allow_html=True)
        else:
            container.markdown(f"#### {step['name']}")
            
        with container:
            col1, col2 = st.columns([1, 2])
            with col1:
                st.markdown(f"**Symbol:** {step['symbol']}")
            with col2:
                st.markdown(f"**Value:** `{step['value']} kJ/mol`")
            
            st.markdown(f"**Equation:**")
            st.latex(step["equation"])
            
            with st.expander("Click for explanation"):
                st.write(step["explanation"])
            
            if i != num_steps - 1:
                st.markdown("---")

# Hess's Law Verification
st.markdown("### Hess's Law Verification")
st.write("""
According to Hess's Law, the sum of the enthalpy changes for the individual steps
of the Born-Haber cycle should equal the standard enthalpy of formation.
""")

steps_table = pd.DataFrame(current_data["steps"])
steps_table = steps_table.drop("explanation", axis=1)
steps_table.rename(columns={"name": "Process", "symbol": "Symbol", "equation": "Equation", "value": "Value (kJ/mol)"}, inplace=True)
st.dataframe(steps_table)

total_sum_calc = sum([step["value"] for step in current_data["steps"]])
st.markdown(f"**Sum of all steps:** `{total_sum_calc} kJ/mol`")
st.markdown(f"**Standard Enthalpy of Formation, $\\Delta H_{{f}}$:** `{current_data['enthalpy_formation']} kJ/mol`")

if total_sum_calc == current_data['enthalpy_formation']:
    st.success("✅ The values match! This verifies Hess's Law for this compound.")
else:
    st.warning("⚠️ The values are close but do not match exactly. This is common due to experimental variations and rounding of data.")

st.markdown("---")
st.markdown("This tool is intended for educational purposes to help visualize and understand the thermodynamic processes involved in the Born-Haber cycle.")