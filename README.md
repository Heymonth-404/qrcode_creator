**# QR Studio**

**A simple, customizable QR code generator built with Flask and JavaScript.**

<p align="center">
  <a href="https://qrcodehk.vercel.app/">
    <img src="https://img.shields.io/badge/Live%20Demo-Visit%20QR%20Studio-7C3AED?style=for-the-badge&logo=vercel&logoColor=white" alt="Visit the live demo">
  </a>
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white" alt="Flask">
  <img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black" alt="JavaScript">
</p>

QR Studio lets users create QR codes from text or URLs, customize colours, select error-correction levels, preview the result, and download it as a PNG.

## Table of Contents

- [Features](#features)
- [Live Demo](#live-demo)
- [Technology Stack](#technology-stack)
- [Getting Started](#getting-started)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Screenshots](#screenshots)
- [Future Improvements](#future-improvements)
- [Developer](#developer)
- [License](#license)

## Features

- Generate QR codes from text or website URLs
- Customize foreground and background colours
- Adjust QR code dimensions
- Select error-correction level: L, M, Q, or H
- Preview QR codes in real time
- Download generated codes as PNG files
- Use the responsive interface on desktop or mobile

## Live Demo

Visit the deployed application:

**[https://qrcodehk.vercel.app/](https://qrcodehk.vercel.app/)**

## Technology Stack

### Frontend

- HTML5
- CSS3
- JavaScript

### Backend

- Python
- Flask
- qrcode
- Pillow

### Deployment and Tools

- GitHub
- Vercel

## Getting Started

### Prerequisites

- Python 3.9 or later
- `pip`

### Installation

1. Clone the repository:

```bash
git clone https://github.com/Heymonth-404/qrcode_creator.git
cd qrcode_creator
```

2. Create and activate a virtual environment:

```bash
python -m venv venv
```

On macOS or Linux:

```bash
source venv/bin/bin/activate
```

On Windows:

```bash
venv\Scripts\activate
```

3. Install the dependencies:

```bash
pip install -r requirements.txt
```

4. Start the application:

```bash
python api/index.py
```

5. Open `http://localhost:5000` in your browser.

> Update the start command and port if `api/index.py` or the Flask configuration uses different settings.

## Usage

1. Enter text or a website URL.
2. Choose the foreground and background colours.
3. Adjust the QR code size.
4. Select an error-correction level.
5. Click **Generate QR Code**.
6. Preview the result and download it as a PNG image.

## Project Structure

```text
qrcode_creator/
├── api/
│   └── index.py
├── public/
│   ├── index.html
│   ├── style.css
│   └── script.js
├── screenshots/
│   ├── Screenshot_20261129_193234_Chrome.jpg
│   ├── qr-studio-generated.png
│   └── qr-studio-custom-colors.png
├── requirements.txt
└── README.md
```

## Screenshots

### Homepage

![QR Studio homepage](screenshots/Screenshot_20261129_195636_Chrome.jpg)

### Generated QR Code

![Generated QR code](screenshots/qr-studio-generated.png)

### Custom Colour QR Code

![Custom colour QR code](screenshots/qr-studio-custom-colors.png)

## Future Improvements

- [ ] Integrate logos into QR codes
- [ ] Add predefined colour themes
- [ ] Add QR code generation history
- [ ] Support Wi-Fi QR codes
- [ ] Support contact QR codes
- [ ] Add more customization options

## Developer

Developed by **HK**.

First-year CSBS student interested in Python, C programming, problem-solving, and web development.

## License

Add a license to this repository, such as the MIT License, if you want other people to use, modify, and distribute the project.

---

<p align="center">
  Made with Python and creativity
</p>
