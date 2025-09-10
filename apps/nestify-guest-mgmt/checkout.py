import streamlit as st
from datetime import datetime
from utils import send_sms, send_email
import config
import pandas as pd
import folium
from streamlit_folium import folium_static


def share_moments():
    # Moments Section
    with st.expander(" ❤️ Share Your Moments", expanded=False):
        # st.markdown("<strong>Share Your Moments:</strong>", unsafe_allow_html=True)
        st.markdown(
            """
            <iframe 
                src="https://www.instagram.com/YOUR_ACCOUNT/embed" 
                width="100%" 
                height="400" 
                frameborder="0"   
                allowtransparency="true">
            </iframe>
            """, unsafe_allow_html=True
            )
    # Explore Area Section
    with st.expander("🗺️ Explore the Area", expanded=False):
        df = pd.DataFrame(config.TOURIST_SPOTS)
        center_lat = df['Latitude'].mean()
        center_lon = df['Longitude'].mean()

        m = folium.Map(location=[center_lat, center_lon], zoom_start=14)      
        for index, row in df.iterrows():
            folium.Marker([row['Latitude'], row['Longitude']], popup=row['Name']).add_to(m)
        folium_static(m, width=325, height=350)

# Display Stay Summary Section
def display_summary(booking_data):
    check_in_time = booking_data["check_in"]
    stay_duration = booking_data["check_out"] - booking_data["check_in"]
    check_out_time = booking_data["check_out"]

    with st.container():
        st.markdown(
            """
            <div style='display: flex; align-items: center;'>
                <span style='margin-left: 10px; font-size: 20px; color: #5cb85c;'>🛏️</span>
                <span style='margin-left: 15px; font-size: 16px;'><strong>Room:</strong></span>
                <span style='margin-left: 69px; font-size: 14px; color: #333; font-weight: bold;'><small>{}</small></span>
            </div>
            """.format(booking_data['room_name'].capitalize()),
            unsafe_allow_html=True
        )
        st.markdown(
            """
            <div style='display: flex; align-items: center;'>
                <span style='margin-left: 10px; font-size: 20px; color: #5cb85c;'>✅</span>
                <span style='margin-left: 15px; font-size: 16px;'><strong>Check-In</strong></span>
                <span style='margin-left: 55px; font-size: 14px; color: #333; font-weight: bold;'><small>{}</small></span>
            </div>
            """.format(check_in_time.strftime('%Y-%m-%d %H:%M')),
            unsafe_allow_html=True
        )
        st.markdown(
            """
            <div style='display: flex; align-items: center;'>
                <span style='margin-left: 10px; font-size: 20px; color: #f0ad4e;'>🕒</span>
                <span style='margin-left: 15px; font-size: 16px;'><strong>Stay Duration</strong></span>
                <span style='margin-left: 20px; font-size: 14px; color: #333; font-weight: bold;'><small>{} days, {} hours</small></span>
            </div>
            """.format(stay_duration.days, stay_duration.seconds // 3600),
            unsafe_allow_html=True
        )
        st.markdown(
            """
            <div style='display: flex; align-items: center;'>
                <span style='margin-left: 10px; font-size: 20px; color: #d9534f;'>🔑</span>
                <span style='margin-left: 15px; font-size: 16px;'><strong>Check-out</strong></span>
                <span style='margin-left: 45px; font-size: 14px; color: #333; font-weight: bold;'><small>{}</small></span>
            </div>
            """.format(check_out_time.strftime('%Y-%m-%d %H:%M')),
            unsafe_allow_html=True
        )
        st.markdown("<br><br>", unsafe_allow_html=True)

# Display Promotions Sections
def display_promotions():
    with st.expander("🌟 Promotions & Loyalty Programs", expanded=False):
        st.markdown("""
            - **Stay 3 Nights, Get 1 Free**: Book for 3 consecutive nights and enjoy the 4th night on us!
            - **Refer a Friend**: Refer a friend and receive a 10% discount on your next stay.
        """)

#  Feedback Section
def gather_feedback():
    with st.expander("📝 We Value Your Feedback", expanded=False):
        st.markdown("Your experience matters to us! Please let us know how we did during your stay.")
        feedback = st.text_area("Please provide your feedback about your stay:", placeholder="Your feedback...")
    if feedback.strip():
            send_email("admin_email_id", f"Feedback from {st.session_state.name}: {feedback}")
            st.success("Thank you for your feedback!")
    return feedback


def process_checkout(booking_data):
    username = booking_data['name']

    if 'checked_out' not in st.session_state:
        st.session_state.checked_out = False
    if 'checked_in' not in st.session_state:
        st.session_state.checked_in = False
    if 'name' not in st.session_state:
        st.session_state.name = username 
    if 'checkout_initiated' not in st.session_state:
        st.session_state.checkout_initiated = False

    if not st.session_state.checkout_initiated and not st.session_state.checked_out:
        st.success(f"Welcome back, **{username}**! You are currently checked in.")

    if st.session_state.checked_out:
        st.success(f"Thank you for checking out, **{username}**! We hope to see you again!")
        return

    # Checkout Section
    with st.form("checkout_form"):
        st.subheader("Stay Timeline")
        st.markdown("Thank you for staying with us! Here is your stay timeline with us")
        display_summary(booking_data)
        share_moments()
        display_promotions()
        feedback = gather_feedback()
        submitted_checkout = st.form_submit_button("Complete Checkout")
        if submitted_checkout:
            st.session_state.checkout_initiated = True
            # if feedback.strip():
            #     send_email("admin_email_id", f"Feedback from {st.session_state.name}: {feedback}")
            #     st.success("Thank you for your feedback!")
            send_sms("admin_phone_number", f"{st.session_state.name} has checked out.")
            send_email("admin_email_id", f"{st.session_state.name} has checked out.")

            st.session_state.checked_in = False
            st.session_state.checked_out = True
            st.session_state.name = ""
            st.success(f"Thank you for checking out, **{username}**! We hope to see you again!")
            st.rerun()
