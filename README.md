# Automated Data Ingestion and Scheduling Pipeline

[![Python](https://img.shields.io/badge/Python-3.11-blue)](https://www.python.org/)
[![AWS S3](https://img.shields.io/badge/Amazon_S3-Storage-orange)](https://aws.amazon.com/s3/)
[![ETL](https://img.shields.io/badge/ETL-Pipelines-green)](#)

---

## 🧩 Project Overview

This project demonstrates a **production-style automated data ingestion pipeline** that periodically fetches data from an external API, validates it, and stores it either on the **local filesystem** or **Amazon S3**. It supports **configurable scheduling, fault tolerance, logging**, and **data retention policies**, mimicking real-world data engineering workflows.

**Key Features:**
- Automated hourly API data ingestion
- Schema validation and error handling
- Configurable local or cloud storage (Amazon S3)
- Data partitioning and archival
- Scheduling via `cron` or `APScheduler`
- Logging and observability for pipeline health
- Fully reproducible and modular code structure

---

## 🧠 Solution Architecture
```text
External API (REST)
↓
Python Data Ingestion (requests, retries)
↓
Schema Validation (Pydantic / custom checks)
↓
Storage Layer
├─ Local File System (partitioned by date/hour)
└─ Amazon S3 (cloud storage, partitioned)
↓
Scheduler (cron / APScheduler)
↓
Data Retention & Archival
↓
Logging & Monitoring
```


---

## 🗂 Project Structure
```text
automated-api-ingestion/
├── api/
│ └── fetch_api_data.py # API ingestion with retries
├── storage/
│ ├── local_storage.py # Local storage partitioned by date/hour
│ └── s3_storage.py # AWS S3 storage using Boto3
├── scheduler/
│ └── scheduler.py # Hourly / configurable scheduling
├── validation/
│ └── schema_validation.py # API response validation
├── config/
│ └── settings.py # Environment variables & configuration
├── logs/
│ └── pipeline.log # Logging output
├── main.py # Pipeline entry point
├── requirements.txt # Python dependencies
└── README.md
```


---

## ⚡ Tech Stack

- **Programming Languages:** Python 3  
- **Data Engineering & Automation:** ETL Pipelines, Cron, APScheduler  
- **Cloud Storage:** Amazon S3, Boto3  
- **Data Validation:** Pydantic / Custom Schema Validation  
- **Logging & Monitoring:** Python `logging`  
- **Version Control & Tools:** Git, GitHub, VS Code  

---

## 🏃 How to Run
This pipeline can run **fully locally** without an AWS account, or optionally use **Amazon S3** if you have credentials.  


```bash

 1. Clone the repo
git clone https://github.com/<your-username>/automated-api-ingestion.git
cd automated-api-ingestion

2. Install dependencies
pip install -r requirements.txt

3. Configure Environment

Option A – Run fully locally (no AWS required)
    1. Open config/settings.py
    2. Set:
        USE_S3 = False
        LOCAL_DATA_PATH = "data"
    3. The pipeline will store all fetched data locally in data/ folder, partitioned by year/month/day/hour.
    4. Logs are saved in logs/pipeline.log.

Option B – Use Amazon S3 (optional)
    1. Set USE_S3 = True in config/settings.py
    2. Set your AWS credentials in terminal:
   
        export AWS_ACCESS_KEY_ID=<your_access_key>
        export AWS_SECRET_ACCESS_KEY=<your_secret_key>
        export AWS_DEFAULT_REGION=<your_region>
        ⚠️ Do not commit real keys to GitHub. Use a .env or placeholders for shared repos.
    3. The pipeline will upload the data to your S3 bucket, partitioned by year/month/day/hour.


4. Run the pipleline manually
python main.py

5. Run the pipeline on a schedule
python scheduler/scheduler.py 
This will automatically run the pipeline every FETCH_INTERVAL_MINUTES and store data in the configured storage layer. 


```

## 🧪 Data Storage & Retention

-- **Hot Data**: Last 7 days available for analytics
-- **Warm Data**: Older than 7 days, up to 30 days
-- **Cold/Archived Data**: Older than 30 days (archived or deleted)
-- **Partitioning**: Stored by year/month/day/hour for efficient retrieval




---

## ⚡ Tech Stack / Skills Demonstrated

- **Programming Languages:** Python 3  
- **Data Engineering & Automation:** ETL pipelines, cron, APScheduler, modular Python functions  
- **Cloud Storage & Object Management:** Amazon S3, Boto3, data partitioning  
- **Data Validation & Quality:** Schema validation, fault tolerance, retries  
- **Logging & Observability:** Python logging, pipeline monitoring, error handling  
- **Scheduling & Automation:** Configurable automated ingestion, backfills  
- **Software Practices:** Modular design, configuration management, version control with Git  


---

## 🏃 How to Run

This pipeline can run **fully locally** without an AWS account, or optionally use **Amazon S3** if you have credentials.  

### 1️⃣ Clone the repository

```bash
git clone https://github.com/<your-usernam

### 📫 Contact

Kamyavalli Mopidevi
GitHub: https://github.com/kamyavalli259/Automated_API_Ingestion_And_Scheduling_Pipeline 
LinkedIn: https://www.linkedin.com/in/kamyavallimopidevi259/ 

⭐ If you’re a recruiter or engineer reviewing this project, feel free to reach out!



