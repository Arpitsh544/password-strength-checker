# 🔐 Password Strength Checker

A command-line tool that evaluates password strength based on length,
character variety, and common weak patterns — and gives a clear rating
with actionable suggestions.

## Features

- 📏 Checks password length
- 🔡 Checks for uppercase and lowercase letters
- 🔢 Checks for numbers
- ✨ Checks for special characters
- 🚫 Flags common passwords, repeated characters, and simple sequences
  (e.g. `1234`, `abcd`, `password`)
- ⭐ Gives a strength rating: **Very Weak → Weak → Moderate → Strong → Very Strong**
- 🙈 Input is hidden while typing (via `getpass`) and never stored or transmitted

## Getting Started

### Prerequisites

- Python 3.7+

### Installation

```bash
git clone https://github.com/<your-username>/password-strength-checker.git
cd password-strength-checker
```

No external dependencies — it only uses the Python standard library.

### Usage

```bash
python password_checker.py
```

Example output:

```
========== Password Strength Checker ==========
Your password is not stored or transmitted anywhere.

Enter a password to check (input hidden):

Password: **********
Strength: [██████████████░░░░░░] Strong (5/6)

Suggestions to improve:
  - Add at least one special character (e.g. ! @ # $ %).
```

### Using it as a module

```python
from password_checker import check_password_strength

result = check_password_strength("MyP@ssw0rd123")
print(result["rating"])    # e.g. "Strong"
print(result["feedback"])  # list of suggestions, empty if none
```

## Running Tests

```bash
python -m unittest test_password_checker.py -v
```

## 🌐 Web App (Streamlit)

This project also includes a browser-based UI built with
[Streamlit](https://streamlit.io) — a live website version with a visual
strength meter, on top of the same scoring logic in `password_checker.py`.

### Run it locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

This opens the app in your browser at `http://localhost:8501`. It includes:

- A masked password input field
- A colour-coded strength bar and rating
- Real-time, itemised improvement suggestions
- Everything runs client-side in the session — nothing is stored, logged, or sent anywhere

### Deploy it for free (get a shareable link)

1. Push this repo to GitHub (see steps below).
2. Go to [share.streamlit.io](https://share.streamlit.io) and sign in with GitHub.
3. Click **"New app"**, select this repo, set the main file to `app.py`.
4. Click **Deploy** — you'll get a public URL like
   `https://your-app-name.streamlit.app` you can share with anyone.

## How Scoring Works

Points are awarded for length, and for including uppercase, lowercase,
digits, and special characters. Points are deducted if the password matches
a known weak password, has 4+ repeated characters in a row, or contains a
simple sequence like `1234` or `abcd`.

## Project Structure

```
password-strength-checker/
├── password_checker.py       # Core logic (CLI + shared functions)
├── app.py                    # Streamlit web app
├── test_password_checker.py  # Unit tests
├── requirements.txt          # Dependencies for the web app
├── LICENSE
└── README.md
```

## Possible Improvements

- Estimate crack time (e.g. using entropy calculations)
- Check passwords against a larger breached-password list
- Add a simple web UI (Flask) or GUI (Tkinter)
- Support password generation for strong passwords

## License

This project is licensed under the MIT License — see [LICENSE](LICENSE) for details.

## Author

**Arpit Sharma**
