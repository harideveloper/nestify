# import streamlit as st
# from datetime import datetime
# from utils import send_sms, send_email
# import pandas as pd
# import folium
# from streamlit_folium import folium_static
# import config

# MAX_ADDITIONAL_GUESTS = 3

# # Function to collect guest info
# def collect_guest_info(is_primary, index=0):
#     col1, col2 = st.columns(2)
    
#     # Generate unique keys based on guest type and index
#     first_name_key = f"first_name_{'primary' if is_primary else index}"
#     last_name_key = f"last_name_{'primary' if is_primary else index}"
#     phone_key = f"phone_{'primary' if is_primary else index}"
#     email_key = f"email_{'primary' if is_primary else index}"
    
#     first_name = col1.text_input(f"First Name - {'Primary Guest' if is_primary else f'Guest {index + 2}'}", 
#                                   placeholder="Enter first name", key=first_name_key)
#     last_name = col2.text_input(f"Last Name - {'Primary Guest' if is_primary else f'Guest {index + 2}'}", 
#                                  placeholder="Enter last name", key=last_name_key)

#     # Optional contact details for additional guests
#     phone = col1.text_input(f"Phone Number - {'Primary Guest' if is_primary else f'Guest {index + 2}'}", 
#                             placeholder="Enter phone number (optional)", key=phone_key)
#     email = col2.text_input(f"Email Id - {'Primary Guest' if is_primary else f'Guest {index + 2}'}", 
#                             placeholder="Enter email (optional)", key=email_key)

#     return {
#         "first_name": first_name,
#         "last_name": last_name,
#         "phone": phone,
#         "email": email,
#     }


# # Check-in complete section
# def complete_check_in():
#     st.header("🎉 Check-In Completed!")
#     st.success(f"Thank you for checking in, **{st.session_state.name}**! Here’s some important information for your stay.")

#     ## Additional Details (Hotel Information and Facilities)
#     with st.expander("🏨 Using Your Room & Facilities", expanded=False):
#         st.markdown("""
#             - **Wi-Fi Access**: Connect to the network named `HighWayInn_WiFi`. Use the password provided in your welcome kit.
#             - **Television**: Use the remote control to turn on the TV. Channels can be changed using the number buttons.
#             - **Temperature Control**: The thermostat is located next to the door. Adjust to your preferred temperature.
#             - **Room Service**: Dial **0** from your room phone to order room service. A menu is available in the drawer.
#         """)

#     with st.expander("🏊 Hotel Facilities", expanded=False):
#         st.markdown("""
#             - **Swimming Pool**: Open from 8 AM to 10 PM. Swimwear is required. Towels are provided at the poolside.
#             - **Gym**: Open from 6 AM to 10 PM. A keycard is needed to access the gym. Please wipe down equipment after use.
#             - **Restaurant**: Breakfast is served from 7 AM to 10 AM. Room service is available for lunch and dinner.
#             - **Parking**: Free parking is available. Please register your vehicle at the front desk.
#         """)

#     with st.expander("🗺️ Explore the Local Area", expanded=False):
#         df = pd.DataFrame(config.TOURIST_SPOTS)
#         center_lat = df['Latitude'].mean()
#         center_lon = df['Longitude'].mean()

#         m = folium.Map(location=[center_lat, center_lon], zoom_start=12)      
#         for index, row in df.iterrows():
#             folium.Marker([row['Latitude'], row['Longitude']],
#                         popup=row['Name'],
#                         icon=folium.Icon(color='red', icon='fa-mountain'),
#                         ).add_to(m)
#         folium_static(m, width=325, height=350)

#     with st.expander("❓ Need Help?", expanded=False):
#         st.markdown("""
#             If you have any questions or need assistance, please contact the front desk by dialing **0** from your room phone.
#         """)

# def get_guest_info(room_number):
#     st.info(f"Room **{room_number}** is ready for check-in.")
#     with st.form("check_in_form"):
#         st.subheader("Primary Guest Information")
#         st.session_state.name = st.text_input("Room No *", value=room_number, disabled=True)

#         # Primary guest's details
#         primary_guest_info = collect_guest_info(is_primary=True)

#         # Multi-select for additional guests
#         additional_guest_options = [f"Guest {i + 2}" for i in range(MAX_ADDITIONAL_GUESTS)]
#         if 'selected_guests' not in st.session_state:
#             st.session_state.selected_guests = []

#         selected_guests = st.multiselect("Select Additional Guests", additional_guest_options, 
#                                            default=st.session_state.selected_guests)
        
#         # Store the current selection in session state
#         st.session_state.selected_guests = selected_guests

#         # Handle additional guest input fields dynamically based on selection
#         additional_guests = []
#         for guest in selected_guests:
#             index = int(guest.split(" ")[1]) - 2  # Extract index for input fields
#             additional_guest_info = collect_guest_info(is_primary=False, index=index)
#             additional_guests.append(additional_guest_info)

#         # Additional Requests Section      
#         with st.expander("🌟 Additional Services (Optional)", expanded=False):
#             col1, col2, col3 = st.columns(3)
#             food_request = col1.checkbox("Food & Beverages")
#             water_request = col2.checkbox("Additional Water Bottle")
#             laundry_request = col3.checkbox("Laundry")
#             bike_request = col1.checkbox("Bike/Car Rental")
#             tour_request = col2.checkbox("Tourist Recommendations")
#             special_requests = st.text_area("Any Additional Requests", placeholder="Special requests or notes...")

#         # Check-In Button
#         submitted = st.form_submit_button("Complete Check-In")
#         if submitted:
#             if not primary_guest_info['first_name'] or not primary_guest_info['last_name'] or not primary_guest_info['phone'] or not primary_guest_info['email'] or primary_guest_info['id_proof'] is None or primary_guest_info['picture'] is None:
#                 st.warning("❗ Please fill in all mandatory fields", icon="⚠️")
#             else:
#                 complete_check_in_info(primary_guest_info, additional_guests, room_number, food_request, water_request, laundry_request, bike_request, tour_request, special_requests)


# def complete_check_in_info(primary_guest_info, additional_guests, room_number, food_request, water_request, laundry_request, bike_request, tour_request, special_requests):
#     check_in_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
#     st.success(f"Check-in successful for **{primary_guest_info['first_name']} {primary_guest_info['last_name']}** in Room **{room_number}** at **{check_in_time}**!")

#     guest_names = [f"{primary_guest_info['first_name']} {primary_guest_info['last_name']}"]
#     for guest in additional_guests:
#         if guest['first_name'] and guest['last_name']:
#             guest_names.append(f"{guest['first_name']} {guest['last_name']}")
    
#     guests_string = ", ".join(guest_names)

#     # Build the complete message
#     complete_message = (
#         f"Check-In Details:\n"
#         f"Room Number: {room_number}\n"
#         f"Check-In Time: {check_in_time}\n\n"
#         f"Primary Guest:\n"
#         f"Name: {primary_guest_info['first_name']} {primary_guest_info['last_name']}\n"
#         f"Phone: {primary_guest_info['phone']}\n"
#         f"Email: {primary_guest_info['email']}\n"
#         f"Address Proof: {'Uploaded' if primary_guest_info['id_proof'] else 'Not Provided'}\n"
#         f"Picture/Selfie: {'Uploaded' if primary_guest_info['picture'] else 'Not Provided'}\n\n"
#         f"Additional Guests:\n"
#     )

#     for guest in additional_guests:
#         if guest['first_name'] and guest['last_name']:
#             complete_message += (
#                 f" - Name: {guest['first_name']} {guest['last_name']}\n"
#                 f"   Phone: {guest['phone'] or 'Not Provided'}\n"
#                 f"   Email: {guest['email'] or 'Not Provided'}\n"
#                 f"   Address Proof: {'Uploaded' if guest['id_proof'] else 'Not Provided'}\n"
#                 f"   Picture/Selfie: {'Uploaded' if guest['picture'] else 'Not Provided'}\n"
#             )
    
#     complete_message += "\nAdditional Services Requested:\n"
#     if food_request:
#         complete_message += "- Food & Beverages\n"
#     if water_request:
#         complete_message += "- Additional Water Bottle\n"
#     if laundry_request:
#         complete_message += "- Laundry\n"
#     if bike_request:
#         complete_message += "- Bike/Car Rental\n"
#     if tour_request:
#         complete_message += "- Tourist Recommendations\n"
#     if special_requests.strip():
#         complete_message += f"- Additional Notes: {special_requests}\n"

#     # Notify Admin via SMS and Email
#     send_sms("admin_phone_number", complete_message)
#     send_email("admin_email_id", complete_message)
    
#     st.session_state.checked_in = True
#     st.session_state.name = primary_guest_info['first_name']
#     st.rerun()

# # process check-in section
# def process_checkin(room_number):
#     if 'checked_in' not in st.session_state:
#         st.session_state.checked_in = False
#     if 'name' not in st.session_state:
#         st.session_state.name = ""

#     if room_number is None:
#         st.warning("❗ Room not found. Please scan a valid QR code.")
#         return
    
#     if not st.session_state.checked_in:
#         get_guest_info(room_number)
#     else:
#         complete_check_in()

import streamlit as st
from datetime import datetime
import pandas as pd
import folium
from streamlit_folium import folium_static
import config
from ocr import validate_docs

MAX_ADDITIONAL_GUESTS = 3

def show_additional_services(guest_names, check_in_time, room_number):
    st.success(f"Check-in completed for **{', '.join(guest_names)}** in Room **{room_number}** at **{check_in_time}**!")
    st.header("🌟 Additional Services")

    # Define your additional services options
    additional_services = []
    with st.expander("🌟 Additional Services (Optional)", expanded=True):
        if st.checkbox("Food | Beverages"):
            additional_services.append("Food | Beverages")
        if st.checkbox("Additional Water Bottle"):
            additional_services.append("Additional Water Bottle")
        if st.checkbox("Bike | Car Rental | Airport Drop"):
            additional_services.append("Bike | Car Rental | Airport Drop")
        if st.checkbox("Local Tourist Recommendations"):
            additional_services.append("Local Tourist Recommendations")
        if st.checkbox("Laundry Services"):
            additional_services.append("Laundry Services")

    # Your stay essentials and other information sections here...
    st.header("✨ Your Stay Essentials")
    
    with st.expander("🏨 Using Your Room & Facilities", expanded=False):
        st.markdown("""
            - **Wi-Fi Access**: Connect to the network named `HighWayInn_WiFi`. Use the password provided in your welcome kit.
            - **Television**: Use the remote control to turn on the TV. Channels can be changed using the number buttons.
            - **Temperature Control**: The thermostat is located next to the door. Adjust to your preferred temperature.
            - **Room Service**: Dial **0** from your room phone to order room service. A menu is available in the drawer.
        """)

    with st.expander("🏊 Hotel Facilities", expanded=False):
        st.markdown("""
            - **Swimming Pool**: Open from 8 AM to 10 PM. Swimwear is required. Towels are provided at the poolside.
            - **Gym**: Open from 6 AM to 10 PM. A keycard is needed to access the gym. Please wipe down equipment after use.
            - **Restaurant**: Breakfast is served from 7 AM to 10 AM. Room service is available for lunch and dinner.
            - **Parking**: Free parking is available. Please register your vehicle at the front desk.
        """)

    with st.expander("🗺️ Explore the Local Area", expanded=False):
        df = pd.DataFrame(config.TOURIST_SPOTS)
        center_lat = df['Latitude'].mean()
        center_lon = df['Longitude'].mean()

        m = folium.Map(location=[center_lat, center_lon], zoom_start=12)      
        for index, row in df.iterrows():
            folium.Marker([row['Latitude'], row['Longitude']],
                        popup=row['Name'],
                        icon=folium.Icon(color='red', icon='fa-mountain'),
                        ).add_to(m)
        folium_static(m, width=325, height=350)

    with st.expander("❓ Need Help?", expanded=False):
        st.markdown("""
            If you have any questions or need assistance, please contact the front desk by dialing **0** from your room phone.
        """)
        special_requests = st.text_area("Any Additional Requests", placeholder="Special requests or notes...")

    # Submit Button for Additional Services
    if st.button("Complete Check-In"):
        st.success("🛎️ **Thank you !!! 🌴 Sit back, unwind, and let us elevate your stay experience.**")

def collect_guest_info(is_primary, index=0):
    # Generate unique keys based on guest type and index
    first_name_key = f"first_name_{'primary' if is_primary else index}"
    last_name_key = f"last_name_{'primary' if is_primary else index}"
    phone_key = f"phone_{'primary' if is_primary else index}"
    email_key = f"email_{'primary' if is_primary else index}"
    aadhar_key = f"aadhar_{'primary' if is_primary else index}"
    proof_key = f"proof_{'primary' if is_primary else index}"
    docs_key = f"docs_{'primary' if is_primary else index}"

    first_name = st.text_input(f"**First Name** {'' if is_primary else f'( Guest {index + 1} )'} *", 
                                  placeholder="Enter first name", key=first_name_key)
    last_name = st.text_input(f"**Last Name** {'' if is_primary else f'( Guest {index + 1} )'} *", 
                                 placeholder="Enter last name", key=last_name_key)

    # Optional contact details for additional guests
    phone = st.text_input(f"**Phone Number** {'' if is_primary else f'( Guest {index + 1} )'} *", 
                            placeholder="Enter phone number (optional)", key=phone_key)
    email = st.text_input(f"**Email Id**  {'' if is_primary else f'( Guest {index + 1} )'} *", 
                            placeholder="Enter email (optional)", key=email_key)
    
    # aadhar_number = st.text_input(f"**Aadhar Number** {'' if is_primary else f'( Guest {index + 1} )'} *", 
    #                                  placeholder="Enter Aadhar number", key=aadhar_key)

    id_proof = st.multiselect(
        f"**Proof of ID**  {'' if is_primary else f'( Guest {index + 1} )'} *",
        options=["Passport", "Driver's License", "Voter ID", "Aadhar Card"],
        key=proof_key
    )

    # File uploader for documents
    id_docs = st.file_uploader(
        f"**Upload Proof Documents both front & back pages** {'' if is_primary else f'( Guest {index + 1} )'} *", 
        type=["jpg", "jpeg", "png", "pdf", "HEIC"], 
        key=docs_key,
        accept_multiple_files=True
    )

    # Store documents in session state
    if id_docs:
        st.session_state[f'id_docs_{index}'] = id_docs  # Store in session state

        # Validate each document individually
        if st.button("Validate Documents", key=f'validate_{index}_{is_primary}'):  # Unique key for validation button
            validation_results = []
            for doc in id_docs:
                is_valid = validate_docs([doc], first_name, last_name)  # Validate each document separately
                validation_results.append((doc.name, is_valid))

            # Check results and provide feedback
            failed_docs = [doc_name for doc_name, is_valid in validation_results if not is_valid]
            if not failed_docs:
                st.success("✅ All documents validated successfully.")
            else:
                st.error("🚫 Validation failed for the following document(s): " + ', '.join(failed_docs))
    else:
        # Clear the session state if no documents are uploaded
        if f'id_docs_{index}' in st.session_state:
            del st.session_state[f'id_docs_{index}']

    return {
        "first_name": first_name,
        "last_name": last_name,
        "phone": phone,
        "email": email,
        # "aadhar_number": aadhar_number,
        "id_proof": id_proof,
        "id_docs": id_docs
    }


def complete_check_in(primary_guest_info, additional_guests, room_number):
    check_in_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    guest_names = [f"{primary_guest_info['first_name']} {primary_guest_info['last_name']}"]
    
    for guest in additional_guests:
        if guest['first_name'] and guest['last_name']:
            guest_names.append(f"{guest['first_name']} {guest['last_name']}")
    
    return guest_names, check_in_time

def process_checkin(room_number):
    # Initialize session state variables
    if 'page' not in st.session_state:
        st.session_state.page = "guest_info"  # Set the default page
    if 'primary_guest_info' not in st.session_state:
        st.session_state.primary_guest_info = {}
    if 'additional_guests' not in st.session_state:
        st.session_state.additional_guests = []
    if 'guest_names' not in st.session_state:
        st.session_state.guest_names = []
    if 'check_in_time' not in st.session_state:
        st.session_state.check_in_time = ""

    # Switch between guest info and confirmation pages
    if st.session_state.page == "guest_info":
        st.subheader("Guest Information")
        
        primary_guest_info = collect_guest_info(is_primary=True)
        st.session_state.primary_guest_info = primary_guest_info

        # Slider for the number of additional guests
        st.subheader("Additional Guests")
        num_additional_guests = st.slider("Select Number of Additional Guests", 0, MAX_ADDITIONAL_GUESTS, 0)

        # Update additional guests based on slider
        st.session_state.additional_guests = []
        for i in range(num_additional_guests):
            with st.expander(f"**Add Guest {i + 1} Details**", expanded=False):
                additional_guest_info = collect_guest_info(is_primary=False, index=i)
                st.session_state.additional_guests.append(additional_guest_info)

        # Check-In Button
        if st.button("Check-In"):
            if not primary_guest_info['first_name'] or not primary_guest_info['last_name']:
                st.warning("❗ Please fill in all mandatory fields for the primary guest.")
            else:
                guest_names, check_in_time = complete_check_in(
                    st.session_state.primary_guest_info, 
                    st.session_state.additional_guests, 
                    room_number
                )
                st.session_state.guest_names = guest_names  # Store guest names
                st.session_state.check_in_time = check_in_time  # Store check-in time
                
                # Change the page to confirmation
                st.session_state.page = "confirmation"
                st.rerun()
    
    elif st.session_state.page == "confirmation":
        confirmation_page(room_number)

def confirmation_page(room_number):
    # Show confirmation and additional services
    show_additional_services(st.session_state.guest_names, st.session_state.check_in_time, room_number)





# The function call to start the check-in process should be done in your Streamlit app main logic, for example:
# process_checkin(some_room_number)




