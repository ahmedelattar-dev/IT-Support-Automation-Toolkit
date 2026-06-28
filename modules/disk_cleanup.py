import os
import tempfile

def analyze_disk():
    print("\n===== DISK CLEANUP ANALYZER =====\n")

    large_files = []
    temp_size = 0

    temp_folder = tempfile.gettempdir()

    for root, dirs, files in os.walk(temp_folder):

        for file in files:

            try:

                filepath = os.path.join(
                    root,
                    file
                )

                size = os.path.getsize(
                    filepath
                )

                temp_size += size

            except:

                pass

    for root, dirs, files in os.walk(
        "C:\\"
    ):

        for file in files:

            try:

                filepath = os.path.join(
                    root,
                    file
                )

                size = os.path.getsize(
                    filepath
                )

                if size > (500 * 1024 * 1024):

                    large_files.append(
                        (
                            file,
                            round(
                                size /
                                (1024**3),
                                2
                            )
                        )
                    )

            except:

                pass
    print(
        "===== LARGE FILES =====\n"
    )

    for file,size in large_files[:5]:

        print(
            f"{file}: {size} GB"
        )


    print(
        "\n===== TEMP FILES =====\n"
    )

    temp_gb = round(
        temp_size/(1024**3),
        2
    )

    print(
        f"Recoverable temp space: {temp_gb} GB"
    )


    print(
        "\n===== SUGGESTIONS =====\n"
    )

    print(
        "1. Remove unused applications"
    )

    print(
        "2. Empty recycle bin"
    )

    print(
        "3. Clear temporary files"
    )

if __name__=="__main__":

    analyze_disk()