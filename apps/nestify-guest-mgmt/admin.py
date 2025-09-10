import streamlit as st
import qrcode
from datetime import datetime
from data import bookings, rooms 
import config

def admin_section():

    enable_admin = True

    # Room Management Title
    st.title("🏨 Room Management")
    st.markdown("---")

    # Room Summary Section
    st.subheader("📋 Summary Overview")
    
    # Calculate summary metrics
    total_rooms = len(rooms)
    active_rooms = sum(1 for r in rooms.values() if r['status'] == 'active')
    inactive_rooms = sum(1 for r in rooms.values() if r['status'] == 'inactive')

    st.markdown("""
        <style>
        /* Responsive card container for summary metrics */
        .card-container {
            display: flex;
            flex-wrap: wrap;
            gap: 15px;
            justify-content: space-around;
            max-width: 100%;
            margin-top: 20px;
        }
        /* Card style with gradient backgrounds and shadows */
        .card {
            background: linear-gradient(135deg, #ffffff, #ffffff);
            color: white;
            border-radius: 10px;
            padding: 10px;
            width: 80px;
            text-align: center;
            box-shadow: 0px 10px 20px rgba(0, 0, 0, 0.15);
            transition: transform 0.2s ease-in-out;
        }
        /* Hover effect for cards */
        .card:hover {
            transform: scale(1.05);
        }
        /* Metric title and value styles */
        .metric-title {
            font-size: 1.1em;
            font-weight: 600;
            color: #333; /* Dark gray */
        }
        .metric-value {
            font-size: 1.5em;
            font-weight: bold;
            margin-top: 5px;
            color: #000; /* Black */
        }
        /* Mobile adjustment for card size */
        @media (max-width: 600px) {
            .card { width: 100px; }
        }
        </style>
    """, unsafe_allow_html=True)

    # Display metrics in styled cards using HTML
    st.markdown(f"""
        <div class="card-container">
            <div class="card">
                <div class="metric-title">Total Rooms</div>
                <div class="metric-value">{total_rooms}</div>
            </div>
            <div class="card">
                <div class="metric-title">Active Rooms</div>
                <div class="metric-value">{active_rooms}</div>
            </div>
            <div class="card">
                <div class="metric-title">Inactive Rooms</div>
                <div class="metric-value">{inactive_rooms}</div>
            </div>
        </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    # Rooms Status Section
    st.subheader("📋 Room Status Overview")
    room_status_columns = st.columns(3)
    for idx, (room_number, room_info) in enumerate(bookings.items()):
        with room_status_columns[idx % 3]:
            if room_info['status'] == "active":
                st.markdown(
                    f"<div style='padding: 15px; border-radius: 5px; background-color: #d4edda; margin: 10px 0; border: 1px solid #c3e6cb;'>"
                    f"<strong>Room {room_info['room_number']}</strong>: Checked in by <strong>{room_info['name']}</strong><br>"
                    f"<strong>Checkout:</strong> {room_info['check_out'].strftime('%Y-%m-%d %H:%M')}<br>"
                    f"<strong>Additional Service:</strong> {room_info.get('additonal_service', 'None')}<br>"
                    f"<strong>Notes:</strong> {room_info.get('notes', 'None')}"
                    f"</div>", unsafe_allow_html=True
                )

    st.markdown("---")


    st.subheader("📱 Generate QR Codes")
    room_numbers = list(rooms.keys())
    # roomst = list(rooms.keys())
    # print("Room Details:", roomst)
    # for room_name in roomst:
    #     room_name = rooms[room_name]
    #     print("Room Name:", room_name)

    for room_number, room_name in list(rooms.key()):
        room_name = rooms.get["room_name"]
        print("Room Name:", room_name)

    

    room_number = st.selectbox("Select Room Number:", room_numbers)    
    if st.button("Generate QR Code"):
        if room_number in rooms:
            qr_data = f"{config.HOST}room={room_number}"
            qr = qrcode.make(qr_data)
            qr_code_path = f"qr/{room_number}_qr.png"
            qr.save(qr_code_path)
            st.image(qr_code_path, caption=f"QR Code for Room {room_number}", use_column_width=True)
            st.success("✅ QR Code generated successfully!")
        else:
            st.warning("❗ Please enter a valid room number.")
    st.markdown("---")

    if enable_admin:
        st.subheader("📱 Generate Admin QR Codes")
        if st.button("Generate Admin QR Code"):
            qr_data = f"{config.HOST}admin=true"  # Change this to your actual URL
            qr = qrcode.make(qr_data)
            qr_code_path = f"qr/admin_qr.png"
            qr.save(qr_code_path)
            st.image(qr_code_path, caption=f"QR Code for Room admin", use_column_width=True)
            st.success("✅ Admin QR Code generated successfully!")
        st.markdown("---")
