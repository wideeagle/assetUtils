import hou
import os
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from googleapiclient.http import MediaFileUpload
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow


# Files
CREDENTIALS = r"PATH_TO_TOKEN"
TOKEN_FILE = "token.json"

# Scopes : complete drive
SCOPES = ['https://www.googleapis.com/auth/drive']


def get_credentials():
    """Loads or generate OAuth2 credentials"""
    creds = None
    if os.path.exists(TOKEN_FILE):
        creds = Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(CREDENTIALS, SCOPES)
            creds = flow.run_local_server(port=0)
        # Saves for next time
        with open(TOKEN_FILE, "w") as token:
            token.write(creds.to_json())
    return creds


def upload_file(service, file_path, file_name, folder_id=None):
    """Upload a file on Google Drive"""
    file_metadata = {"name": file_name}
    if folder_id:
        file_metadata["parents"] = [folder_id]

    media = MediaFileUpload(file_path, resumable=True)

    try:
        file = (
            service.files()
            .create(body=file_metadata, media_body=media, fields="id, webViewLink")
            .execute()
        )
        print(f"✅ Uploaded: {file_name} → {file.get('webViewLink')}")
        return file
    except HttpError as error:
        print(f"An error occurred: {error}")
        return None


def main():
    creds = get_credentials()
    service = build("drive", "v3", credentials=creds)

    # gets file from houdini
    file_path = hou.pwd().parm("file_parm").eval()
    file_name = os.path.basename(file_path)

    FOLDER_ID = "1DUZOfOlv7HM0bZ1TExX-slU5MU_hgJ1Q"

    upload_file(service, file_path, file_name, FOLDER_ID)


if __name__ == "__main__":
    main()
