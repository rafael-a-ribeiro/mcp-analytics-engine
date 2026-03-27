import os
from dotenv import load_dotenv
import sqlite3
import pandas as pd
import plotly.express as px
from jinja2 import Template
from datetime import datetime
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("AnalyticsEngine")
load_dotenv() # This loads variables from the .env file

# --- PATH CONFIGURATION ---
# Try to get the path from the environment; fall back to a local default if not found
DB_PATH = os.environ.get("PORTFOLIO_DB_PATH")
# Portfolio Tip: Log where the DB is coming from for transparency
print(f"Server initialized using database: {DB_PATH}")

TEMPLATE_PATH = "templates/salary_report.html"
OUTPUT_DIR = "reports"

@mcp.tool()
def generate_market_report(report_title: str) -> str:
    """
    Reads salary data from the warehouse and generates a professional 
    HTML report with interactive visualizations.
    """
    if not os.path.exists(DB_PATH):
        return f"Error: Database not found at {DB_PATH}"

    try:
        # 1. Extract & Transform (The 'ET' of ETL)
        with sqlite3.connect(DB_PATH) as conn:
            df = pd.read_sql_query("SELECT * FROM salary_benchmarks", conn)
        
        if df.empty:
            return "No data found in salary_benchmarks table. Run the scraper first!"

        # 2. Analytics Logic (Calculating averages by currency)
        # We use plotly to create a beautiful distribution box plot
        fig = px.box(
            df, 
            x="currency", 
            y="salary_value", 
            color="job_title",
            title="Salary Distribution by Region (Normalized)",
            points="all",
            template="plotly_dark"
        )
        chart_json = fig.to_json()

        # 3. Load Pattern and Render
        with open(TEMPLATE_PATH, "r") as f:
            template = Template(f.read())
        
        html_content = template.render(
            report_title=report_title,
            generated_at=datetime.now().strftime("%Y-%m-%d %H:%M"),
            chart_json=chart_json
        )

        # 4. Save and Return Path
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        file_name = f"{report_title.lower().replace(' ', '_')}.html"
        full_path = os.path.join(os.getcwd(), OUTPUT_DIR, file_name)
        
        with open(full_path, "w", encoding="utf-8") as f:
            f.write(html_content)

        return f"Report generated successfully: {full_path}"

    except Exception as e:
        return f"Analytics Failure: {str(e)}"

if __name__ == "__main__":
    mcp.run()