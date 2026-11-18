import pymupdf, os
out = r'C:\Users\Nomba User\Documents\Resume Builder\build\preview'
os.makedirs(out, exist_ok=True)
base = r'C:\Users\Nomba User\Documents\Resume Builder'
files = ['Babatunde_Yahaya_CV_European.pdf', 'Babatunde_Yahaya_Resume_Universal.pdf',
         'Babatunde_Yahaya_Resume_North_American.pdf']
for f in files:
    d = pymupdf.open(os.path.join(base, f))
    tag = f.replace('Babatunde_Yahaya_', '').replace('.pdf', '')
    for i, p in enumerate(d):
        pix = p.get_pixmap(dpi=130)
        pix.save(os.path.join(out, tag + '_p' + str(i + 1) + '.png'))
        print(tag, 'page', i + 1, pix.width, 'x', pix.height)
