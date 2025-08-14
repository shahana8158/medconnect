# MedConnect

A Django application that allows users to **sign up** and **log in** as either **Patient** or **Doctor**.  
Upon login, users are redirected to their respective dashboards showing their profile information.

---

## Features
- Two types of users:
  - Patient
  - Doctor
- Signup form with:
  - First Name
  - Last Name
  - Profile Picture
  - Username
  - Email ID
  - Phone
  - Password & Confirm Password
  - Address (Line1, City, State, Pincode)
- Password confirmation check
- Separate dashboards for Patient and Doctor
- Profile picture upload & display
- Admin panel with user management
- CSRF protection for forms

---

## Tech Stack
- **Python 3.10+** (Django 5 Framework)
- **SQLite3** (default development database)
- **HTML5**, **CSS3**, **JavaScript**
- **Bootstrap 5** (responsive UI styling)
- **Widget Tweaks** (Django form customization)
- **Pillow** (image handling for profile pictures)
- **Git & GitHub** (version control)

---

## Installation & Setup

### 1️⃣ Clone the repository
```bash
git clone https://github.com/shahana8158/medconnect.git
cd medconnect

