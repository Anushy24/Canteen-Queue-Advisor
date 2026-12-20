
import streamlit as st
import matplotlib.pyplot as plt

from fuzzy_system import (
    calculate_waiting_time,
    get_recommendation,
    queue_length,
    service_speed,
    waiting_time,
    queue_simulation
)

# ----------------------------------
# PAGE CONFIGURATION
# ----------------------------------

st.set_page_config(
    page_title="Smart Canteen Queue Advisor",
    page_icon="🍽️",
    layout="wide"
)

# ----------------------------------
# APPLICATION TITLE
# ----------------------------------

st.title("🍽️ Smart Canteen Queue Advisor")

st.write(
    "Estimate canteen waiting time using "
    "Mamdani Fuzzy Logic."
)

st.divider()

# ----------------------------------
# USER INPUTS
# ----------------------------------

st.subheader("Enter Current Canteen Conditions")

col1, col2 = st.columns(2)

with col1:
    queue = st.slider(
        "Number of Students in Queue",
        min_value=0,
        max_value=50,
        value=25
    )

with col2:
    speed = st.slider(
        "Canteen Service Speed",
        min_value=0,
        max_value=10,
        value=5
    )

st.caption(
    "Service speed: 0 = Very Slow, 10 = Very Fast"
)

# ----------------------------------
# FUZZY CALCULATION
# ----------------------------------

if st.button("Calculate Waiting Time", type="primary"):

    # Calculate waiting time using fuzzy logic
    result = calculate_waiting_time(queue, speed)

    # Get recommendation
    category, advice = get_recommendation(result)

    st.divider()

    st.subheader("Your Canteen Analysis")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Queue Length",
            f"{queue} students"
        )

    with col2:
        st.metric(
            "Service Speed",
            f"{speed}/10"
        )

    with col3:
        st.metric(
            "Estimated Waiting Time",
            f"{result:.2f} minutes"
        )

    # ----------------------------------
    # DISPLAY RECOMMENDATION
    # ----------------------------------

    st.subheader("Waiting Time Category")

    if category == "Short Wait":
        st.success(category)

    elif category == "Moderate Wait":
        st.info(category)

    elif category == "Long Wait":
        st.warning(category)

    else:
        st.error(category)

    st.write("**Recommendation:**", advice)

    # ----------------------------------
    # MEMBERSHIP FUNCTION GRAPHS
    # ----------------------------------

    st.divider()

    st.subheader("Fuzzy Membership Functions")

    # GRAPH 1: QUEUE LENGTH

    st.write("1. Queue Length")

    fig1, ax1 = plt.subplots()

    for label in queue_length.terms:
        ax1.plot(
            queue_length.universe,
            queue_length[label].mf,
            label=label
        )

    ax1.set_xlabel("Number of Students")
    ax1.set_ylabel("Membership Degree")
    ax1.set_title("Queue Length Membership Functions")
    ax1.legend()
    ax1.grid(True)

    st.pyplot(fig1)
    plt.close(fig1)

    # GRAPH 2: SERVICE SPEED

    st.write("2. Service Speed")

    fig2, ax2 = plt.subplots()

    for label in service_speed.terms:
        ax2.plot(
            service_speed.universe,
            service_speed[label].mf,
            label=label
        )

    ax2.set_xlabel("Service Speed")
    ax2.set_ylabel("Membership Degree")
    ax2.set_title("Service Speed Membership Functions")
    ax2.legend()
    ax2.grid(True)

    st.pyplot(fig2)
    plt.close(fig2)

    # GRAPH 3: WAITING TIME

    st.write("3. Waiting Time")

    fig3, ax3 = plt.subplots()

    for label in waiting_time.terms:
        ax3.plot(
            waiting_time.universe,
            waiting_time[label].mf,
            label=label
        )

    ax3.set_xlabel("Waiting Time (Minutes)")
    ax3.set_ylabel("Membership Degree")
    ax3.set_title("Waiting Time Membership Functions")
    ax3.legend()
    ax3.grid(True)

    st.pyplot(fig3)
    plt.close(fig3)

    # ----------------------------------
    # FUZZY OUTPUT AND DEFUZZIFICATION
    # ----------------------------------

    st.divider()

    st.subheader("Fuzzy Output and Defuzzification")

    st.write(
        "This graph shows the fuzzy output after "
        "rule evaluation and aggregation. The final "
        "waiting time is calculated using centroid "
        "defuzzification."
    )

    # Generate fuzzy output visualization
    waiting_time.view(sim=queue_simulation)

    fig4 = plt.gcf()

    st.pyplot(fig4)

    plt.close(fig4)

    # ----------------------------------
    # SUCCESS MESSAGE
    # ----------------------------------

    st.divider()

    st.success(
        "Fuzzy Logic calculation completed successfully!"
    )

# ----------------------------------
# INITIAL MESSAGE
# ----------------------------------

else:

    st.info(
        "Adjust the sliders and click "
        "'Calculate Waiting Time' to get your result."
    )

    st.write(
        "Our Mamdani Fuzzy Inference System will "
        "analyse the queue conditions and estimate "
        "the waiting time."
    )
