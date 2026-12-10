import textwrap
import time
from crewai import Task
from agents.research_specialist import research_specialist_agent


research_task = Task(
    agent=research_specialist_agent,
    description=textwrap.dedent("""
        Research the topic: {topic}

        Provide:
        - Short introduction
        - 5 key findings
        - Recent developments
        - Conclusion

        Use the search tool. For each key finding, give the source name and URL
        from your search results. Never invent a source or a URL.
        Keep the answer concise.
    """),
    expected_output="A concise research summary",
    output_file="research_findings.md",
    callback=lambda output: time.sleep(45),
)