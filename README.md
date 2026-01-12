# Appliance-Efficiency-Tracker

[cite_start]A full-stack energy estimation and comparative analysis tool developed during my Summer Internship 2025 at **Assam Power Distribution Corporation Limited (APDCL)**

## 📋 Project Overview
[cite_start]The **Appliance-Efficiency-Tracker** is designed to demystify electricity consumption for residential consumers[cite: 115, 118]. [cite_start]It provides an intuitive interface for users to calculate estimated monthly costs and compare the long-term financial benefits of high-efficiency appliances (3-star to 5-star).

### Key Features
* [cite_start]**Dynamic Appliance Selection**: Fetches a real-time list of household electronics directly from a SQLite database.
* [cite_start]**Efficiency Comparison**: Simultaneous calculation of 3-Star, 4-Star, and 5-Star ratings to showcase potential savings.
* [cite_start]**Interactive Data Visualization**: Real-time bar charts using **Chart.js** to compare consumption metrics and charges.
* [cite_start]**Bill Summarization**: Users can aggregate multiple appliances into a consolidated bill summary with a "Clear" and "Remove" functionality.
* [cite_start]**PDF Receipt Generation**: On-the-fly generation of downloadable receipts using **jsPDF**, including custom font support for currency symbols.

---

## 🏗️ Technical Architecture
[cite_start]The application is built using a client-server architecture to ensure high performance and responsiveness.

### Backend (Python & Flask)
* [cite_start]Handles RESTful API requests for appliance data and energy rates.
* [cite_start]Manages database connections and serves the dynamic frontend templates.

### Database (SQLite 3)
* [cite_start]**`appliance_master`**: Stores names and baseline consumption data.
* **`appliance_rating`**: Maps appliances to specific kWh consumption based on star ratings.
* **`energy_charges`**: Stores current tariff rates for different efficiency categories.

### Frontend (Modern Web Stack)
* **Tailwind CSS**: Used for a utility-first, mobile-responsive user interface.
* [cite_start]**JavaScript (ES6)**: Manages asynchronous `fetch` calls to the Flask API and handles client-side state for the bill summary.

---

## 🚀 Project Outcomes
[cite_start]This internship project served as a comprehensive bridge between academic theory and industry application.

### Technical Skills Gained
* **Full-Stack Development**: Mastered the integration of a Python-based backend with a dynamic JavaScript frontend.
* [cite_start]**Database Management**: Learned to design normalized relational schemas and write efficient SQL queries for real-time data retrieval.
* [cite_start]**API Management**: Gained experience in creating JSON-based API endpoints to update UI components without full page reloads.
* **Third-Party Integration**: Successfully incorporated external libraries like Chart.js and jsPDF for advanced functionality.

### Professional Skills Gained
* [cite_start]**Problem-Solving**: Encountered and resolved various technical challenges, such as handling non-standard characters in PDF generation.
* [cite_start]**Self-Learning**: Independently researched solutions for dynamic UI updates and specialized encoding methods.
* **Attention to Detail**: Ensured high accuracy in energy calculations and final data presentation.

---
