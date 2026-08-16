import streamlit as st
import random

# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="CircuitDoctor",
    page_icon="🔌",
    layout="centered"
)

# ==================================================
# TITLE
# ==================================================

st.title("🔌 CircuitDoctor")
st.write(
    "An interactive electronics troubleshooting "
    "and learning tool for ECE students."
)

st.divider()

# ==================================================
# MYSTERY FAULT CHALLENGE
# ==================================================

st.header("🕵️ Mystery Fault Challenge")

st.write(
    "A circuit has a hidden fault. "
    "Study the symptoms and identify the fault."
)

if "mystery_fault" not in st.session_state:
    st.session_state.mystery_fault = None

if "challenge_started" not in st.session_state:
    st.session_state.challenge_started = False

if st.button("🎲 Generate Mystery Fault"):

    faults = [
        "Open Circuit",
        "Short Circuit",
        "No Power",
        "Reversed LED",
        "Wrong Resistor"
    ]

    st.session_state.mystery_fault = random.choice(faults)
    st.session_state.challenge_started = True


if st.session_state.challenge_started:

    fault = st.session_state.mystery_fault

    st.subheader("🔍 Circuit Symptoms")

    symptoms = {
        "Open Circuit":
            "The LED does not turn ON and no current flows.",

        "Short Circuit":
            "The circuit draws unusually high current.",

        "No Power":
            "The entire circuit appears inactive.",

        "Reversed LED":
            "The LED does not illuminate even though the supply is present.",

        "Wrong Resistor":
            "The LED is unusually dim or the current is too high."
    }

    st.info(symptoms[fault])

    guess = st.selectbox(
        "What do you think the fault is?",
        [
            "Open Circuit",
            "Short Circuit",
            "No Power",
            "Reversed LED",
            "Wrong Resistor"
        ],
        key="fault_guess"
    )

    if st.button("🔎 Check My Diagnosis"):

        if guess == fault:

            st.success(
                "🎉 Correct! You identified the fault."
            )

            st.write(f"**Fault:** {fault}")

        else:

            st.error(
                "❌ Not quite. Try again!"
            )

            st.write(
                "Think about the symptoms carefully."
            )

st.divider()

# ==================================================
# CIRCUIT BUILDER
# ==================================================

st.header("🧩 Circuit Builder")

circuit_type = st.selectbox(
    "Choose a circuit:",
    [
        "LED Circuit",
        "Resistor Circuit",
        "Diode Circuit",
        "RC Circuit"
    ],
    key="circuit_type"
)

if circuit_type == "LED Circuit":

    st.code("""
🔋 5V
  │
[Resistor]
  │
 💡 LED
  │
 GND
""")

elif circuit_type == "Resistor Circuit":

    st.code("""
🔋 5V
  │
[Resistor]
  │
 GND
""")

elif circuit_type == "Diode Circuit":

    st.code("""
🔋 5V
  │
──|>|──
 Diode
  │
 GND
""")

elif circuit_type == "RC Circuit":

    st.code("""
🔋 5V
  │
[Resistor]
  │
  ├──────┐
  │      │
[Cap.]   │
  │      │
  └──────┘
  │
 GND
""")

# ==================================================
# CIRCUIT ANALYSIS
# ==================================================

st.divider()

st.header("📊 Circuit Analysis")

voltage = st.number_input(
    "Supply Voltage (V)",
    min_value=0.0,
    value=5.0,
    step=0.1
)

resistance = st.number_input(
    "Resistance (Ω)",
    min_value=1.0,
    value=220.0,
    step=10.0
)

if circuit_type == "RC Circuit":

    capacitance = st.number_input(
        "Capacitance (µF)",
        min_value=0.1,
        value=100.0,
        step=10.0
    )

else:

    capacitance = 0.0


if st.button("🔍 Analyze Circuit"):

    if circuit_type == "LED Circuit":

        current = voltage / resistance

        st.metric(
            "Estimated Current",
            f"{current * 1000:.2f} mA"
        )

        if current > 0.020:

            st.error(
                "🔴 Current may be too high for a typical LED."
            )

        elif current < 0.005:

            st.warning(
                "🟡 Current may be too low."
            )

        else:

            st.success(
                "🟢 Current is in a typical LED range."
            )

    elif circuit_type == "Resistor Circuit":

        current = voltage / resistance

        st.metric(
            "Circuit Current",
            f"{current * 1000:.2f} mA"
        )

        st.success(
            "🟢 Ohm's law analysis completed."
        )

    elif circuit_type == "Diode Circuit":

        st.info(
            "💡 Check diode polarity and forward-bias condition."
        )

    elif circuit_type == "RC Circuit":

        capacitance_farads = capacitance / 1_000_000

        time_constant = (
            resistance * capacitance_farads
        )

        st.metric(
            "Time Constant (τ)",
            f"{time_constant:.3f} s"
        )

        st.write(
            f"Approximate charging time: "
            f"**{time_constant * 5:.3f} s**"
        )

st.divider()

# ==================================================
# LED RESISTOR CALCULATOR
# ==================================================

st.header("💡 LED Resistor Calculator")

led_supply = st.number_input(
    "LED Supply Voltage (V)",
    min_value=0.0,
    value=5.0,
    step=0.1
)

led_forward = st.number_input(
    "LED Forward Voltage (V)",
    min_value=0.0,
    value=2.0,
    step=0.1
)

led_current = st.number_input(
    "Desired LED Current (mA)",
    min_value=0.1,
    value=10.0,
    step=0.5
)

if st.button("🧮 Calculate Resistor"):

    current_amp = led_current / 1000

    if led_supply > led_forward:

        resistor = (
            led_supply - led_forward
        ) / current_amp

        st.success(
            f"Recommended resistor: **{resistor:.0f} Ω**"
        )

        st.write(
            "Formula: "
            "R = (Supply Voltage − LED Voltage) / Current"
        )

    else:

        st.error(
            "Supply voltage must be higher than "
            "LED forward voltage."
        )

# ==================================================
# FOOTER
# ==================================================

st.divider()

st.caption(
    "CircuitDoctor v0.7 | "
    "Educational electronics tool | "
    "Built with Python & Streamlit"
)