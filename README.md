## Overview
This repository provides a simple terminal-based script using Googledrives's API. It is designed for fast setup and experimentation with Googledrive API for file storage.

## Features
- Test script for Googledrive connection and file summary of specific folder
- Easy setup with a shell script
- Uses environment variables for API keys
- Google Cloud Storage demo script

## Files
- `googledrive_demo.py`: Main script for Google Drive interactions
- `requirements.txt`: Python dependencies
- `setup.sh`: Setup script for virtual environment and dependencies

## TODO for googledrive_demo.py
### Implementation Tasks
- [ ] Create a new Service Account credential - Download Service Account file 

### Development Tasks
- [ ] Write unit tests
- [ ] Add API documentation
- [ ] Implement async operations
- [ ] Create usage examples
- [ ] Add retry mechanism for API calls

## Setup
1. **Clone this repository**
2. **Run the setup script:**
   ```bash
   bash setup.sh
   ```
3. **Set up your environment variables:**
   - Edit the `.env` file created by the setup script with:
     ```
     GOOGLE_DRIVE_APPLICATION_CREDENTIALS_PATH=creds/ServiceKey_GoogleDrive.json
     GOOGLE_DRIVE_FOLDER_ID=your-google-drive-folder-id
     ```
4. **Activate the virtual environment:**
   ```bash
   source venv/bin/activate
   ```

## Usage
Run the chatbot:
```bash
python3 googledrive_demo.py
```

## Dependencies
- python-dotenv
- google-api-python-client
- google-auth

*Note: Additional transitive dependencies will be automatically installed by pip.*

## License
MIT (or specify your license)