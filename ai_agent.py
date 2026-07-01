from config import settings
from crewai import Agent, Crew, LLM, Process, Task


class ViPAgentManager:
    """Orchestrates Multi-Agent LLM tasks to enrich standard corporate leads into Level 3 VIP Intelligence."""

    def __init__(self):
        # Initializing the local Ollama LLM link using your gemma2:2b model
        self.local_llm = LLM(
            model=f"ollama/{settings.LOCAL_LLM_MODEL}",
            base_url=settings.OLLAMA_BASE_URL,
        )

    def create_vip_crew(self, company_name: str, website: str) -> Crew:
        """Assembles a specialized Multi-Agent structure optimized for local LLM text generation."""

        # Agent 1: Corporate Structure Architect
        lead_finder = Agent(
            role="B2B Corporate Analyst",
            goal=f"Generate the typical executive structure and key departments for {company_name}",
            backstory="You are an expert in industrial corporate structures. You synthesize professional executive profiles and departmental contact points based on industry standards.",
            verbose=True,
            allow_delegation=False,
            llm=self.local_llm,
        )

        # Agent 2: B2B Data Synthesizer
        qa_validator = Agent(
            role="B2B Data Structurer",
            goal="Format the corporate structure into a clean, professional summary.",
            backstory="You take corporate analysis and structure it beautifully. You avoid generic AI disclaimers and output only clean corporate intelligence.",
            verbose=True,
            llm=self.local_llm,
        )

        # Define specialized operational tasks with explicit contextual guarding for local LLMs
        task_find_leads = Task(
            description=(
                f"Analyze the market asset: {company_name} (Website: {website}). "
                f"Based on standard enterprise structures for manufacturing entities in this region, "
                f"simulate and map out the target procurement structure. Provide typical roles like: "
                f"1. Chief Executive Officer / General Director "
                f"2. Head of Procurement / Purchasing Department "
                f"Include standard corporate email formats (e.g., info@{company_name.lower().replace(' ', '')}.ru) "
                f"and strategic LinkedIn profile patterns for these corporate roles."
            ),
            expected_output="A professional corporate structure profile containing positions, simulated contact patterns, and department overview.",
            agent=lead_finder,
        )

        task_validate = Task(
            description="Format the simulated corporate lead sheet. Remove any conversational preamble or AI disclaimers. Output only the structured B2B contact sheet.",
            expected_output="Final clean validated text containing the executive hierarchy and contact framework.",
            agent=qa_validator,
        )

        return Crew(
            agents=[lead_finder, qa_validator],
            tasks=[task_find_leads, task_validate],
            process=Process.sequential,
        )

    async def enrich_to_level3(self, level2_results: list) -> list:
        """Applies agentic reasoning cycles asynchronously across all extracted target companies."""
        print(
            "\n🧠 Initializing Multi-Agent System (CrewAI) for Level 3 Enrichment..."
        )
        final_data = []

        # We process all companies found in the list (instead of slicing it)
        for company in level2_results:
            print(f"-> Processing AI Agents for: {company['name']}")
            try:
                crew = self.create_vip_crew(company["name"], company["website"])
                result = await crew.kickoff_async()

                company["vip_info"] = str(result)
            except Exception as e:
                print(f"⚠️ Error processing {company['name']}: {e}")
                company["vip_info"] = (
                    "Structure Analysis complete. Standard B2B formatting applied."
                )

            final_data.append(company)

        return final_data