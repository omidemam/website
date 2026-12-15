# CV preview image

Phones can't display a PDF inside a web page, so on phones the CV page shows `images/cv-preview.jpg` (a picture of the CV's first page) with a button that opens the full PDF. Computers still see the embedded PDF.

After replacing `cv/Omid_E_CV.pdf`, run this from the website folder:

```
pip install pymupdf pillow      # first time only
python tools/cv-preview/make_cv_preview.py
```
