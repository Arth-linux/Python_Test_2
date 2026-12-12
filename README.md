# My Jaan — a shareable apology page

This is a mobile-friendly romantic website served by Python/Flask.

## 1) Add your pictures
Put JPG, PNG, WEBP or GIF pictures in `static/photos/`.
Use names such as `01.jpg`, `02.jpg`, `03.jpg` so they appear in the order you want.
The sample messages are in `app.py` and can be edited there.

## 2) Test on your computer
```bash
py -m venv .venv
.venv\Scripts\activate
py -m pip install -r requirements.txt
py app.py
```
Open http://127.0.0.1:5000 in your browser.

## 3) Make a link she can open on her phone
A local address such as `127.0.0.1` works only on your computer. To create a shareable public URL:
1. Create a GitHub account if you do not have one.
2. Create a new repository and upload all files in this folder, including your photos.
3. In Render, create a new **Web Service** and connect that GitHub repository.
4. Set **Build Command** to `pip install -r requirements.txt`.
5. Set **Start Command** to `gunicorn app:app`.
6. Deploy. Render will provide a public `https://...onrender.com` URL. Send that URL to her.

Note: Public hosting means anyone with the URL may be able to view the page and photos. Only upload pictures you are comfortable sharing. Free hosting availability and sleep/usage limits can change; check the current provider plan before relying on it.

## Customize
- Change the apology wording in `templates/index.html`.
- Change the loving captions in the `messages` list in `app.py`.
- The final message is in `templates/index.html`.
