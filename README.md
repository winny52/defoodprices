# Food Price Analytics Pipeline

An end-to-end data engineering pipeline that extracts, transforms, and visualizes food commodity prices across various counties in Kenya. This project demonstrates a full **Modern Data Stack** implementation on a local machine.

## 🏗️ Architecture
The pipeline follows a **Medallion Architecture** (Raw > Staging > Mart):
1.  **Extraction (Python):** Custom scripts to ingest raw WFP (World Food Programme) data into a PostgreSQL "Bronze" layer.
2.  **Transformation (dbt):** * **Staging:** Cleaning headers, casting types, and handling nulls.
    * **Mart:** Aggregating daily prices into monthly county-level averages (`monthly_avg_prices`).
3.  **Visualization (Grafana):** Interactive dashboards for trend analysis and regional price benchmarking.

## 🚀 Getting Started

### Prerequisites
* **Python 3.12** (Stable version recommended)
* **PostgreSQL** (Running locally)
* **Grafana** (Running on port 3000)

### Installation & Setup
1. **Clone the repository:**
   ```bash
   git clone [https://github.com/winny52/defoodprices.git](https://github.com/winny52/defoodprices.git)
   cd defoodproject
