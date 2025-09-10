from datetime import datetime

# Mock database to simulate room status


rooms = {
    "1": {
        "room_number": 1,
        "type" : "room",
        "room_name": "blue", 
        "status": "active",
        "maintenance" : "Need Maintenance",
    },
    "2": {
        "room_number": 2,
        "type" : "room",
        "room_name": "red", 
        "status": "inactive",
        "maintenance" : "Need Maintenance",
    },
    "3": {
        "room_number": 3,
        "type" : "villa",
        "room_name": "purple", 
        "status": "active",
        "maintenance" : "Need Maintenance",
    },
    "4": {
        "room_number": 4,
        "type" : "room",
        "room_name": "green", 
        "status": "active",
        "maintenance" : "Need Maintenance",
    },
    "5": {
        "room_number": 5,
        "type" : "room",
        "room_name": "yellow", 
        "status": "active",
        "maintenance" : "Need Maintenance",
    },

    "6": {
        "room_number": 6,
        "type" : "villa",
        "room_name": "black", 
        "status": "active",
        "maintenance" : "Need Maintenance",
    },
    "7": {
        "room_number": 7,
        "type" : "room",
        "room_name": "orange", 
        "status": "active",
        "maintenance" : "Need Maintenance",
    },
    "8": {
        "room_number": 8,
        "type" : "room",
        "room_name": "pink", 
        "status": "active",
        "maintenance" : "Need Maintenance",
    },
    "9": {
        "room_number": 9,
        "type" : "room",
        "room_name": "white", 
        "status": "active",
        "maintenance" : "Need Maintenance",
    },
    "10": {
        "room_number": 10,
        "type" : "villa",
        "room_name": "brown", 
        "status": "inactive",
        "maintenance" : "Need Maintenance",
    },
}


bookings = {
    "booking_1": {
        "name": "Archana",
        "status": "active", 
        "room_number": "1",
        "room_name": "blue",
        "check_in": datetime(2024, 10, 25, 12, 0),
        "check_out": datetime(2024, 10, 29, 10, 0),
        "additonal_service" : "Car",
        "notes" : "Need Towels"
    },
    "booking_2": {
        "name": "Hari",
        "room_name": "red",
        "status": "inactive",
        "room_number": "2",
    },
    "booking_3": {
        "name": "Chandru",
        "status": "active",
        "room_number": "3",
        "room_name": "purple",
        "check_in": datetime(2024, 10, 21, 14, 0),
        "check_out": datetime(2024, 10, 27, 11, 0),
        "additonal_service" : "Water",
        "notes" : "Need Local Help",     
    },
    "booking_4": {
        "name": "Kavita",
        "status": "inactive",
        "room_number": "4",
        "room_name": "green",
    },
    "booking_5": {
        "name": "Kowsi",
        "status": "inactive",
        "room_number": "5",
        "room_name": "yellow",
    },
}
