import dropbox

DROPBOX_ACCESS_TOKEN = 'your_dropbox_access_token'

dbx = dropbox.Dropbox(DROPBOX_ACCESS_TOKEN)

def upload_file(file_path, dropbox_path):
    with open(file_path, 'rb') as f:
        dbx.files_upload(f.read(), dropbox_path, mode=dropbox.files.WriteMode.overwrite)
