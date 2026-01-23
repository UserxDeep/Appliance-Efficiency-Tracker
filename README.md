# Appliance Efficiency Tracker

A full-stack energy estimation and comparative analysis tool developed during my Summer Internship 2025 at **Assam Power Distribution Corporation Limited (APDCL)**.

## 📋 Project Overview
The **Appliance-Efficiency-Tracker** is designed to demystify electricity consumption for residential consumers. It provides an intuitive interface for users to calculate estimated monthly costs and compare the financial benefits of high-efficiency appliances across 3-star, 4-star, and 5-star ratings.

### Key Features
* **Dynamic Appliance Selection**: Fetches a real-time list of household electronics directly from a SQLite database.
* **Efficiency Comparison**: Simultaneous calculation of multiple star ratings to showcase potential savings.
* **Interactive Data Visualization**: Integrated bar charts for comparing consumption metrics and charges.
* **Bill Summarization**: Ability to aggregate multiple appliances into a consolidated bill summary.
* **PDF Receipt Generation**: On-the-fly generation of downloadable receipts for user records.

---

## 🏗️ Technical Architecture
The application follows a robust client-server model to ensure high performance and responsiveness.



### Backend (Python & Flask)
* Defines routes for the web application and serves JSON-based API endpoints.
* Handles data retrieval logic and server-side computations.

### Database (SQLite 3)
* **Appliance Master**: Stores unique appliance names and baseline energy values.
* **Appliance Rating**: Links specific star ratings to their respective energy consumption (kWh).
* **Energy Charges**: Manages the cost per unit (Rupees) for different efficiency categories.

### Frontend (Modern Web Stack)
* **Tailwind CSS**: A utility-first CSS framework used for a responsive and clean user interface.
* **JavaScript (ES6)**: Manages asynchronous API calls and real-time UI updates without page reloads.
* **Chart.js**: Provides interactive graphical representations of consumption data.

---

## 🚀 Project Outcomes
This project successfully bridged the gap between academic theory and practical utility in a professional setting.

### Technical Skills Gained
* **Full-Stack Development**: Mastered the integration of a Python backend with a dynamic, interactive frontend.
* **Database Management**: Developed proficiency in relational database design, schema normalization, and SQL optimization.
* **API Development**: Gained hands-on experience creating RESTful endpoints to serve dynamic content.
* **Problem Solving**: Resolved technical challenges related to character encoding in PDF generation and real-time state management.

### Professional Skills Gained
* **End-to-End Project Ownership**: Managed the lifecycle from initial problem statement and data collection to final implementation.
* **Technical Documentation**: Produced a comprehensive technical report and maintainable codebase.
* **Attention to Detail**: Ensured accuracy in energy consumption data and complex bill calculations.

---
