import os
from tavily import TavilyClient
from dotenv import load_dotenv

load_dotenv()

client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))


def web_search(query: str, max_results: int = 5) -> str:
    
    try:
        response = client.search(
            query=query,
            max_results=max_results,
            search_depth="advanced"
        )
        results = response.get("results", [])
        if not results:
            return "No results found."

        output = []
        for r in results:
            output.append(f"**{r['title']}**\n{r['content']}\nSource: {r['url']}\n")

        return "\n---\n".join(output)

    except Exception as e:
        return f"Search failed: {str(e)}"
