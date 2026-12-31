from pathlib import Path
import pandas as pd

input_folder = Path("Input_Folder")
output_folder = Path("Output_Folder")

output_folder.mkdir(exist_ok=True)

excel_files = list(input_folder.glob("*.xlsx"))

if not excel_files:

    print("Excel files does not exist.")
else:

    data = pd.read_excel(excel_files[0])

    subjects = ["Python","SQL","Mathematics"]

    data["Total"] = data[subjects].sum(axis=1)
    data["Average"] = data[subjects].mean(axis=1)
    data["Results"] = data["Average"].apply(

        lambda r : "Pass" if r >= 50 else "Fail"
    )

with pd.ExcelWriter(output_folder/"Student_Result_Report.xlsx") as writer:

    data.to_excel(

        writer,
        sheet_name="Student Result",
        index=False
    )

    data.describe().to_excel(

        writer,
        sheet_name="Subject Statistics",
        index=True
    )


print("Folders Created Successfully..")





