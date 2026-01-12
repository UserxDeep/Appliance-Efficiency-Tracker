# Appliance-Efficiency-Tracker

[cite_start]A full-stack energy estimation and comparative analysis tool developed during my Summer Internship 2025 at **Assam Power Distribution Corporation Limited (APDCL)**[cite: 3, 23, 1156].

## 📋 Project Overview
[cite_start]The **Appliance-Efficiency-Tracker** is designed to demystify electricity consumption for residential consumers[cite: 115, 118]. [cite_start]It provides an intuitive interface for users to calculate estimated monthly costs and compare the long-term financial benefits of high-efficiency appliances (3-star to 5-star)[cite: 61, 62, 1158].

### Key Features
* [cite_start]**Dynamic Appliance Selection**: Fetches a real-time list of household electronics directly from a SQLite database[cite: 150, 151, 161].
* [cite_start]**Efficiency Comparison**: Simultaneous calculation of 3-Star, 4-Star, and 5-Star ratings to showcase potential savings[cite: 126, 155, 162].
* [cite_start]**Interactive Data Visualization**: Real-time bar charts using **Chart.js** to compare consumption metrics and charges[cite: 64, 165, 1147].
* [cite_start]**Bill Summarization**: Users can aggregate multiple appliances into a consolidated bill summary with a "Clear" and "Remove" functionality[cite: 156, 163, 164].
* [cite_start]**PDF Receipt Generation**: On-the-fly generation of downloadable receipts using **jsPDF**, including custom font support for currency symbols[cite: 166, 1132, 1135].

---

## 🏗️ Technical Architecture
[cite_start]The application is built using a client-server architecture to ensure high performance and responsiveness[cite: 145].

### Backend (Python & Flask)
* [cite_start]Handles RESTful API requests for appliance data and energy rates[cite: 145, 1140].
* [cite_start]Manages database connections and serves the dynamic frontend templates[cite: 212, 213, 1139].

### Database (SQLite 3)
* [cite_start]**`appliance_master`**: Stores names and baseline consumption data[cite: 187, 232].
* **`appliance_rating`**: Maps appliances to specific kWh consumption based on star ratings[cite: 201, 236].
* **`energy_charges`**: Stores current tariff rates for different efficiency categories[cite: 207, 243].

### Frontend (Modern Web Stack)
* **Tailwind CSS**: Used for a utility-first, mobile-responsive user interface[cite: 167, 1146].
* [cite_start]**JavaScript (ES6)**: Manages asynchronous `fetch` calls to the Flask API and handles client-side state for the bill summary[cite: 1120, 1145].

---

## 🚀 Project Outcomes
[cite_start]This internship project served as a comprehensive bridge between academic theory and industry application[cite: 1137, 1160].

### Technical Skills Gained
* **Full-Stack Development**: Mastered the integration of a Python-based backend with a dynamic JavaScript frontend[cite: 1139, 1144].
* [cite_start]**Database Management**: Learned to design normalized relational schemas and write efficient SQL queries for real-time data retrieval[cite: 1141, 1142].
* [cite_start]**API Management**: Gained experience in creating JSON-based API endpoints to update UI components without full page reloads[cite: 1119, 1140].
* **Third-Party Integration**: Successfully incorporated external libraries like Chart.js and jsPDF for advanced functionality[cite: 1147, 1148].

### Professional Skills Gained
* [cite_start]**Problem-Solving**: Encountered and resolved various technical challenges, such as handling non-standard characters in PDF generation[cite: 1129, 1130, 1150].
* [cite_start]**Self-Learning**: Independently researched solutions for dynamic UI updates and specialized encoding methods[cite: 1153].
* **Attention to Detail**: Ensured high accuracy in energy calculations and final data presentation[cite: 1152].

---
