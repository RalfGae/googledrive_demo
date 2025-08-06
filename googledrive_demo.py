import os
from dotenv import load_dotenv
from google.oauth2 import service_account
from googleapiclient.discovery import build

load_dotenv()

# Path to your service account JSON file and required scopes
SERVICE_ACCOUNT_FILE = os.getenv("GOOGLE_DRIVE_APPLICATION_CREDENTIALS_PATH", 'service_account_dummy.json')
SCOPES = ['https://www.googleapis.com/auth/drive']

# Folder ID can be provided as an environment variable or directly in the code
folder_id_input = os.getenv("GOOGLE_DRIVE_FOLDER_ID")  # or: folder_id = 'your_folder_id'

# Load credentials from service account file
credentials = service_account.Credentials.from_service_account_file(
    SERVICE_ACCOUNT_FILE, scopes=SCOPES)

# Build the Google Drive API service object
drive_service = build('drive', 'v3', credentials=credentials)

# Example: List 10 files in the specified (shared) Drive folder
def list_files_in_folder(folder_id):
    results = drive_service.files().list(
        q=f"'{folder_id}' in parents",
        pageSize=10,
        fields="nextPageToken, files(id, name)"
    ).execute()
    items = results.get('files', [])
    if not items:
        print('No files found.')
    else:
        print('Files:')
        for item in items:
            print(f"{item['name']} ({item['id']})")

# Process folder IDs
def process_folder_ids(folder_id_input):
    if not folder_id_input:
        print("No GOOGLE_DRIVE_FOLDER_ID found in environment variables.")
        return
    
    print(f"Raw folder ID input: '{folder_id_input}'")
    
    # Check if it's a comma-separated list
    if ',' in folder_id_input:
        folder_ids = [fid.strip() for fid in folder_id_input.split(',')]
        print(f"Processing {len(folder_ids)} folder IDs: {folder_ids}")
        for folder_id in folder_ids:
            try:
                list_files_in_folder(folder_id)
            except Exception as e:
                print(f"Error processing folder ID '{folder_id}': {e}")
    else:
        # Single folder ID
        try:
            list_files_in_folder(folder_id_input.strip())
        except Exception as e:
            print(f"Error processing folder ID '{folder_id_input}': {e}")

# Run the function if folder_id is set
if __name__ == "__main__":
    process_folder_ids(folder_id_input)
    input("Press Enter to exit...")