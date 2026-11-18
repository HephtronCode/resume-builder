import os
src = r"C:\Users\Nomba User\Documents\Resume Builder\Babatunde_Yahaya_CV_European.pdf"
try:
    os.remove(src)
    print("released: original deleted, rebuild will work")
except PermissionError:
    print("LOCKED: close the PDF viewer showing Babatunde_Yahaya_CV_European.pdf")
