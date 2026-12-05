# CloudOpt – System Architecture

## Architecture Diagram

```mermaid
flowchart TD
    A["Cloud Resource Dataset (CSV)"] --> B["Data Ingestion"]
    B --> C["Data Cleaning"]
    C --> D["Cleaned Resource Data"]
    D --> E["SQLite Database"]
    D --> F["SQL Analytics"]
    D --> G["PySpark Analysis"]
    E --> H["Data Warehouse"]
    F --> I["Cost Analysis"]
    G --> J["Resource Utilization Analysis"]
    D --> K["AI Recommendation Engine"]
    I --> L["Streamlit Dashboard"]
    J --> L
    K --> L
    H --> L
    L --> M["Charts and Cost Insights"]
    L --> N["Optimization Recommendations"]
    L --> O["Downloadable CSV Report"]
```

## Architecture Explanation

1. **Data Source:** Provides simulated AWS EC2 resource information.
2. **Data Ingestion:** Reads the resource dataset.
3. **Data Cleaning:** Removes duplicate records and validates data.
4. **Database:** Stores structured cloud resource information using SQLite.
5. **SQL Analytics:** Performs cost-related queries.
6. **Data Warehouse:** Organizes data for analytical reporting.
7. **PySpark:** Analyzes resource utilization and identifies idle candidates.
8. **AI Recommendation Engine:** Uses rule-based logic to suggest optimization actions.
9. **Streamlit Dashboard:** Displays costs, charts, savings and recommendations.
10. **Report Generation:** Allows users to download optimization results.

## Data Flow

Raw Data → Ingestion → Cleaning → Database and Analytics → Recommendation Engine → Dashboard → Reports