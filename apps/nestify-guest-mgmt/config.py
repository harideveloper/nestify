import os

# Google Cloud configuration
HOST = os.getenv('HOST', 'http://192.168.0.6:8501?')
# HOST = os.getenv('HOST', 'https://nestify-service-627128532186.europe-west2.run.app/?')
APP_PORT = int(os.getenv('APP_PORT', 8002))




TOURIST_SPOTS = {
    "Name": ["Matrimandir", "Auroville Beach", "Auroville Visitors Centre", "Sri Aurobindo Ashram", "Promenade Beach", "Rock Beach", "French Quarter"],
    "Latitude": [11.9326, 11.9396, 11.9326, 11.9312, 11.9333, 11.9333, 11.9333],
    "Longitude": [79.8419, 79.8584, 79.8419, 79.8287, 79.8294, 79.8294, 79.8294]
}

# TOURIST_SPOTS = {
#     "Name": [
#         "Auroville", 
#         "Sri Aurobindo Ashram", 
#         "Promenade Beach", 
#         "French Quarter", 
#         "Paradise Beach",
#         "Auroville Beach",
#         "Arulmigu Manika Vinayakar Alayam",
#         "Serenity Beach"
#     ],
#     "Latitude": [
#         12.0058,  # Auroville
#         11.6233,  # Sri Aurobindo Ashram
#         11.9330,  # Promenade Beach
#         11.9334,  # French Quarter
#         11.9278,  # Paradise Beach
#         11.9772,  # Auroville Beach
#         11.9295,  # Arulmigu Manika Vinayakar Alayam
#         11.9380   # Serenity Beach
#     ],
#     "Longitude": [
#         79.8884,  # Auroville
#         79.8129,  # Sri Aurobindo Ashram
#         79.8349,  # Promenade Beach
#         79.8324,  # French Quarter
#         79.8298,  # Paradise Beach
#         79.8845,  # Auroville Beach
#         79.8353,  # Arulmigu Manika Vinayakar Alayam
#         79.8705   # Serenity Beach
#     ]
# }