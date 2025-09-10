import os
import re
import logging
from PIL import Image, UnidentifiedImageError
import pytesseract
from pdf2image import convert_from_path,convert_from_bytes
from datetime import datetime
import pyheif
from concurrent.futures import ThreadPoolExecutor, as_completed
from io import BytesIO
import re



# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# def check_name_in_text(text, first_name, last_name):
#     # Check for both first and last name in the extracted text
#     full_name = f"{first_name} {last_name}"
#     found = full_name in text
#     logging.debug(f"Checking name '{full_name}' in text: {found}")
#     return found



def check_name_in_text(text, first_name, last_name):
    """
    Check for both first and last name in the extracted text using regex for flexibility.
    Normalizes whitespace and trims spaces to account for variations in spacing and casing.
    """
    # Normalize whitespace in the text
    normalized_text = ' '.join(text.split()).strip()

    # Log the normalized text for debugging
    logging.debug(f"Extracted text: '{normalized_text}'")

    # Create a regex pattern to match the full name with flexible whitespace
    pattern = re.compile(r'\b' + re.escape(first_name) + r'\s+' + re.escape(last_name) + r'\b', re.IGNORECASE)

    # Search for the full name in the normalized text
    found = bool(pattern.search(normalized_text))

    logging.debug(f"Checking names: '{first_name} {last_name}' found: {found}")
    return found




def check_name_in_text(text, first_name, last_name):
    # Here you could use a more sophisticated method to check for name presence
    return first_name.lower() in text.lower() and last_name.lower() in text.lower()

def extract_expiration_date(text):
    # Define regex patterns for different date formats
    date_patterns = [
        r'(\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b)',  # MM/DD/YYYY or DD/MM/YYYY
        r'(\b\d{4}[/-]\d{1,2}[/-]\d{1,2}\b)'    # YYYY-MM-DD
    ]

    for pattern in date_patterns:
        # Search for dates using the regex pattern
        matches = re.findall(pattern, text)
        if matches:
            for match in matches:
                try:
                    # Try to parse the match into a date
                    if '/' in match:
                        # Handling MM/DD/YYYY or DD/MM/YYYY formats
                        if len(match.split('/')[0]) == 2:  # MM/DD/YYYY
                            expiration_date = datetime.strptime(match, '%m/%d/%Y')
                        else:  # DD/MM/YYYY
                            expiration_date = datetime.strptime(match, '%d/%m/%Y')
                    else:
                        # Handling YYYY-MM-DD format
                        expiration_date = datetime.strptime(match, '%Y-%m-%d')

                    logging.debug(f"Found expiration date: {expiration_date}")
                    return expiration_date
                except ValueError:
                    logging.warning(f"Date parsing failed for match: {match}")
                    continue

    logging.debug("No valid expiration date found.")
    return None  # If no valid date is found

def extract_address(text):
    # Define regex patterns for address extraction (this is a basic example)
    # You may want to customize this regex to better match the expected format of the addresses in your documents
    address_pattern = r'(\d{1,5}\s\w+(\s\w+)*,\s\w{2,}\s\d{5})'  # e.g., 123 Main St, City State 12345
    
    addresses = re.findall(address_pattern, text)
    
    # Return the first match found (or all matches, depending on your needs)
    return addresses[0][0] if addresses else None


def validate_docs(uploaded_files, first_name, last_name):
    """
    Validates a list of uploaded files to check if the specified first and last name
    appear in any document. Supports PDF, JPEG, PNG, and HEIC file formats.
    """
    if not uploaded_files:
        logging.warning("No documents uploaded for validation.")
        return False

    # Using a set to store failed documents to avoid duplicates
    failed_docs = set()

    # Process each uploaded file
    for uploaded_file in uploaded_files:
        logging.info(f"Processing file: {uploaded_file.name}, Type: {uploaded_file.type}")

        # Validate PDF and image files
        is_valid = False
        if uploaded_file.type == "application/pdf":
            # Perform PDF processing and OCR, validate the document
            is_valid = validate_pdf(uploaded_file, first_name, last_name)
        elif uploaded_file.type in ["image/jpeg", "image/png", "image/heic"]:
            is_valid = validate_image(uploaded_file, first_name, last_name)

        # Add to failed_docs if validation fails
        if not is_valid:
            failed_docs.add(uploaded_file.name)

    # If there are failed documents, display a single error message
    if failed_docs:
        logging.error(f"🚫 Validation failed for the following documents: {', '.join(failed_docs)}. Please re-upload them.")
        return False

    logging.info("All documents validated successfully.")
    return True

def validate_pdf(uploaded_file, first_name, last_name):
    """
    Validates a PDF document by checking if the specified first and last name
    appear in any of its pages after OCR processing.
    """
    pdf_path = f"/tmp/{uploaded_file.name}"
    with open(pdf_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    logging.debug(f"Saved PDF to temporary path: {pdf_path}")

    # Convert PDF pages to images
    try:
        images = convert_from_path(pdf_path)
        logging.debug(f"Converted PDF to {len(images)} images.")
    except Exception as e:
        logging.error(f"Failed to convert PDF to images: {e}")
        os.remove(pdf_path)
        return False

    # OCR on each page to check for the presence of the name
    for index, image in enumerate(images):
        text = pytesseract.image_to_string(image)
        if check_name_in_text(text, first_name, last_name):
            logging.info(f"Name '{first_name} {last_name}' found in PDF on page {index + 1}.")
            os.remove(pdf_path)
            return True

    logging.warning(f"Name '{first_name} {last_name}' not found in any pages of the PDF.")
    os.remove(pdf_path)
    return False

def validate_image(uploaded_file, first_name, last_name):
    try:
        if uploaded_file.type == "image/heic":
            heif_file = pyheif.read(uploaded_file.read())
            image = Image.frombytes(
                heif_file.mode, 
                heif_file.size, 
                heif_file.data, 
                "raw", 
                heif_file.mode, 
                heif_file.stride,
            ).convert("RGB")
            logging.debug(f"Converted HEIC to RGB image for {uploaded_file.name}")
        elif uploaded_file.type in ["image/jpeg", "image/jpg"]:
            # Open the JPEG image
            image = Image.open(uploaded_file).convert("RGB")
            
            # Convert the image to a PDF in memory
            pdf_bytes = BytesIO()
            image.save(pdf_bytes, format="PDF")
            pdf_bytes.seek(0)  # Reset stream to start
            logging.debug(f"Converted JPEG/JPG to PDF for {uploaded_file.name}")

            # Treat the converted PDF as we would with an actual PDF
            images = convert_from_bytes(pdf_bytes.read())
        else:
            # Open image and convert to RGB; resize for better OCR performance
            image = Image.open(uploaded_file).convert("RGB")
            image = image.resize((1024, 768))  # Resize if needed
            
        # Perform OCR
        text = pytesseract.image_to_string(image)
        logging.debug(f"OCR text extracted from image {uploaded_file.name}: {text}")

        if check_name_in_text(text, first_name, last_name):
            logging.info(f"Name '{first_name} {last_name}' found in image file: {uploaded_file.name}.")
            return True
        else:
            logging.warning(f"Name '{first_name} {last_name}' not found in image file: {uploaded_file.name}.")
    except UnidentifiedImageError as e:
        logging.error(f"Failed to process image {uploaded_file.name}: Unsupported image format/type - {e}")
    except Exception as e:
        logging.error(f"Failed to process image {uploaded_file.name}: {e}")
    return False