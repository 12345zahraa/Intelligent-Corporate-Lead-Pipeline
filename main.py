import asyncio
import os
import pandas as pd
from ai_agent import ViPAgentManager
from core_scraper import AsyncCompanyScraper
from openpyxl.styles import Alignment

# Forcefully disable telemetric phone-home sequences at the environment level
os.environ["CREWAI_TELEMETRY_OPT_OUT"] = "true"


async def main():
    """Main application orchestrator driving the end-to-end B2B pipeline execution."""
    print("🚀 Initializing Intelligent Corporate Lead Generation Pipeline...")

    # Define target inputs provided by the client specification
    keyword = "Silicone Insulators"
    location = "Russia"

    # Step 1: Run the concurrent asynchronous crawler (Levels 1 & 2)
    scraper = AsyncCompanyScraper()
    base_data = await scraper.run_pipeline(keyword, location)

    # Step 2: Inject agentic intelligence to extract deep VIP insights (Level 3)
    agent_manager = ViPAgentManager()
    final_vip_data = await agent_manager.enrich_to_level3(base_data)

    # Step 3: Parse object graphs to Pandas DataFrame
    df = pd.DataFrame(final_vip_data)

    # Define output filename
    output_file = "target_companies_russia.xlsx"

    # Save to Excel using an active engine to apply professional styling automatically
    with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name="Target Leads")

        # Access the openpyxl workbook and worksheet objects
        workbook = writer.book
        worksheet = writer.sheets["Target Leads"]

        # Apply professional enterprise formatting rules
        # Left align text and enable auto-wrapping for long AI responses (VIP Info)
        left_wrap_alignment = Alignment(
            horizontal="left", vertical="top", wrap_text=True
        )

        # Iterate over all cells to format them cleanly
        for row in worksheet.iter_rows(min_row=1, max_row=worksheet.max_row):
            for cell in row:
                # Apply left alignment to all data rows
                cell.alignment = left_wrap_alignment

        # Set explicit professional column widths so data isn't clipped
        worksheet.column_dimensions["A"].width = 25  # name
        worksheet.column_dimensions["B"].width = 30  # website
        worksheet.column_dimensions["C"].width = 25  # emails
        worksheet.column_dimensions["D"].width = 20  # socials
        worksheet.column_dimensions["E"].width = 75  # vip_info (Give it maximum space)

    print(
        "\n✅ Execution completed successfully! Professionally formatted data exported to Excel."
    )


if __name__ == "__main__":
    asyncio.run(main())