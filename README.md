# AI Threat Risk Scoring System

## Overview

AI Threat Risk Scoring System is a cybersecurity intelligence platform that analyzes Indicators of Compromise (IOCs) such as IP addresses, URLs, CVEs, file hashes, and security logs. The system leverages Large Language Models (LLMs) through the Groq API to provide real-time threat assessment, risk scoring, MITRE ATT&CK mapping, threat categorization, and remediation recommendations. The backend is built using Flask and Python, while the frontend provides an interactive cyber-themed dashboard for threat analysis and reporting.

## Features

* Real-time AI-powered threat analysis
* Risk scoring from 0–100
* Severity classification:

  * Critical
  * High
  * Medium
  * Low
* MITRE ATT&CK technique tagging
* Threat categorization
* Confidence scoring
* IOC detail enrichment
* Remediation recommendations
* Batch IOC processing
* Drag-and-drop file uploads
* CSV, JSON, TXT, and LOG file support
* Automatic IOC extraction
* PDF report generation
* Analysis history tracking
* Responsive web interface

## Supported Indicators

### IP Addresses

Analyze suspicious IP addresses and identify malicious activity indicators.

### URLs

Detect phishing links, malware distribution domains, and suspicious websites.

### CVEs

Evaluate known vulnerabilities and determine exploit severity.

### File Hashes

Assess malware samples using MD5, SHA1, and SHA256 hashes.

### Raw Logs

Analyze security logs and detect potential threats.

## Technology Stack

### Backend

* Python 3
* Flask
* Flask-CORS
* Groq API
* JSON Processing

### Frontend

* HTML5
* CSS3
* Vanilla JavaScript
* jsPDF

### AI Model

* Llama 3.3 70B Versatile
* Powered by Groq

## System Architecture

```text
User Input
     │
     ▼
Frontend Dashboard
     │
     ▼
Flask REST API
     │
     ▼
Groq LLM Analysis Engine
     │
     ▼
Threat Intelligence Processing
     │
     ▼
Risk Scoring & Classification
     │
     ▼
Interactive Dashboard + PDF Report
```

## Project Structure

```text
AI-Threat-Risk-Scoring-System/
│
├── app.py
├── index.html
├── requirements.txt
├── README.md
│
└── static/
    └── index.html
```

## Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/AI-Threat-Risk-Scoring-System.git

cd AI-Threat-Risk-Scoring-System
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / Mac

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install flask
pip install flask-cors
pip install groq
```

Or:

```bash
pip install -r requirements.txt
```

## Configuration

Open `app.py` and replace:

```python
GROQ_API_KEY = "ENTER YOUR API KEY"
```

with your Groq API key.

## Running the Application

```bash
python app.py
```

The application will start on:

```text
http://localhost:3001
```

## API Endpoints

### Health Check

```http
GET /health
```

Response:

```json
{
  "status": "ok",
  "provider": "Groq"
}
```

### Analyze Threat Indicators

```http
POST /api/analyze
```

Request:

```json
{
  "iocs": [
    {
      "id": "1",
      "type": "IP",
      "value": "185.220.101.45"
    }
  ]
}
```

Response:

```json
{
  "results": [
    {
      "risk_score": 92,
      "severity": "CRITICAL",
      "confidence": 95,
      "threat_category": "Malware C2"
    }
  ]
}
```

## Example Use Cases

* Security Operations Centers (SOC)
* Threat Intelligence Teams
* Incident Response
* Cybersecurity Training
* Vulnerability Assessment
* Academic Research
* Security Monitoring

## Screenshots

Add project screenshots here:

```text
screenshots/dashboard.png
screenshots/results.png
screenshots/report.png
```

## Future Enhancements

* VirusTotal Integration
* AbuseIPDB Integration
* Threat Feed Aggregation
* User Authentication
* Database Storage
* Real-time Alerting
* SIEM Integration
* Dark Web Intelligence Support

## Security Notes

* Never expose your Groq API key publicly.
* Store API keys using environment variables in production.
* Validate uploaded files before deployment.
* Use HTTPS for production environments.

## Contributors

Datta Sai Karthikeya

## License

This project is developed for educational, research, and cybersecurity innovation purposes.

---

### Hackathon Project

**AI Threat Risk Scoring System** was developed as a cybersecurity-focused AI solution for threat intelligence, automated risk assessment, and incident response support using Generative AI and Large Language Models.
