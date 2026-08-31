import os
import shutil
import zipfile


def extract_zip(file, upload_folder, extract_folder):
    zip_path = os.path.join(upload_folder, file.filename)
    file.save(zip_path)

    project_name = os.path.splitext(file.filename)[0]
    extract_path = os.path.join(extract_folder, project_name)

    if os.path.exists(extract_path):
        shutil.rmtree(extract_path)

    with zipfile.ZipFile(zip_path, "r") as zip_ref:
        zip_ref.extractall(extract_path)

    return project_name, extract_path