import os
import zipfile


def create_zip(folder_path):

    zip_path = folder_path + "_fixed.zip"


    with zipfile.ZipFile(
        zip_path,
        "w",
        zipfile.ZIP_DEFLATED
    ) as zipf:


        for root, dirs, files in os.walk(folder_path):

            for file in files:

                file_path = os.path.join(
                    root,
                    file
                )

                zipf.write(
                    file_path,
                    os.path.relpath(
                        file_path,
                        folder_path
                    )
                )


    return zip_path