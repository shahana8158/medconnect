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
- **Python** (Django Framework)
- **SQLite3** (default database)
- **Bootstrap 5** (for styling)
- **Widget Tweaks** (for form customization)

---

## Installation & Setup

### 1️⃣ Clone the repository
```bash
git clone https://github.com/shahana8158/medconnect.git
cd medconnect

