# 🩺 Blood Pressure Category Checker

A simple Streamlit web app that classifies a blood pressure reading
(Systole/Diastole) into categories such as **Normal**, **Elevated**,
**High 1**, **High 2**, **High 3**, or **Low**.

## Features
- Clean, interactive UI built with Streamlit
- Instant classification on button click
- Input validation (rejects readings outside 40–200)
- Color-coded results (success / warning / error)

## Demo
Once deployed, your app will be available at a URL like:
`https://your-app-name.streamlit.app`

## Project Structure
```
.
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
└── README.md            # This file
```

## Run Locally

1. Clone this repository:
   ```bash
   git clone https://github.com/<your-username>/<your-repo-name>.git
   cd <your-repo-name>
   ```

2. Create a virtual environment (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate      # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the app:
   ```bash
   streamlit run app.py
   ```

5. Open the URL shown in your terminal (usually `http://localhost:8501`).

## Deploy to Streamlit Community Cloud (Free)

1. **Push your code to GitHub**
   - Create a new repository on GitHub.
   - Push `app.py`, `requirements.txt`, and `README.md` to it:
     ```bash
     git init
     git add .
     git commit -m "Initial commit"
     git branch -M main
     git remote add origin https://github.com/<your-username>/<your-repo-name>.git
     git push -u origin main
     ```

2. **Sign up / log in to Streamlit Community Cloud**
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Sign in with your GitHub account.

3. **Deploy the app**
   - Click **"New app"**.
   - Select your repository, branch (`main`), and main file path (`app.py`).
   - Click **"Deploy"**.
   - Streamlit Cloud will automatically install dependencies from
     `requirements.txt` and launch your app.

4. **Done!**
   - Your app will be live at a public URL like
     `https://your-app-name.streamlit.app`.
   - Any future `git push` to the connected branch will automatically
     redeploy the app.

## Deploy Elsewhere (Alternative Options)
- **Render / Railway**: Add a `Procfile` with
  `web: streamlit run app.py --server.port $PORT --server.address 0.0.0.0`
- **Docker**: Build an image using `python:3.11-slim` as base, copy the
  project files, install `requirements.txt`, and run the same command
  as above.
- **Hugging Face Spaces**: Create a new Space, select "Streamlit" as
  the SDK, and push these same files.

## Disclaimer
This tool is for general informational purposes only and does not
constitute medical advice. Always consult a qualified healthcare
professional regarding your blood pressure or any health concerns.

## License
MIT License — feel free to use and modify.
