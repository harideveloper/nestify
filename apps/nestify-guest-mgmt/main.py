# main.py
import streamlit as st
from datetime import datetime
from checkin import process_checkin
from checkout import process_checkout
from data import rooms, bookings 
from admin import admin_section


def usersection(room_number):
    if not room_number:
        st.warning("❗ Room number is missing. Please scan a valid QR code.")
        return

    if room_number in rooms:
        room_data = rooms[room_number]
        active_booking = None
        for booking_id, booking in bookings.items():
            if booking["room_number"] == room_number and booking["status"] == "active":
                active_booking = booking
                break
        
        if room_data["status"] == "active" and active_booking:
            process_checkout(active_booking)
        
        else:
            process_checkin(room_number)
    else:
        st.warning("❗ Room not found. Please scan a valid QR code.")


def main():
    # page headers
    st.set_page_config(page_title="Home", layout="wide")
    st.title("Welcome to HighWay Inn!")

    # Routes
    if "admin" in st.query_params:
        print("Admin Info:", st.query_params["admin"])  
        admin_section()
    # elif "bid" in st.query_params:
    #     print("Bid Info:", st.query_params["bid"])
    #     usersection(room_number)
    elif "room" in st.query_params:
        room_number = st.query_params["room"]
        print("Room Info:", room_number)
        usersection(room_number)
    else:
        print("No Admin or Room Info Found")
        st.warning("❗ Invalid Route: Please verify login details")

if __name__ == "__main__":
    main()
