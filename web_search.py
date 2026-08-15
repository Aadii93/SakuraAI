import os
import requests

from dotenv import load_dotenv

load_dotenv()

TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

TAVILY_URL = "https://api.tavily.com/search"


def web_search(
    query: str,
    max_results: int = 5,
    topic: str = "general",
):

    if not TAVILY_API_KEY:
        print("TAVILY_API_KEY is missing")
        return []

    payload = {
        "api_key": TAVILY_API_KEY,
        "query": query,
        "search_depth": "advanced",
        "topic": topic,
        "max_results": max_results,
        "include_answer": False,
        "include_raw_content": False,
    }

    try:

        response = requests.post(
            TAVILY_URL,
            json=payload,
            timeout=20,
        )

        print("TAVILY STATUS:", response.status_code)

        if response.status_code != 200:
            print(
                "TAVILY RESPONSE:",
                response.text[:1000],
            )
            return []

        data = response.json()

        results = []

        for item in data.get("results", []):

            title = item.get("title", "")
            content = item.get("content", "")
            url = item.get("url", "")

            if not title or not content:
                continue

            results.append(
                {
                    "title": title,
                    "content": content,
                    "url": url,
                }
            )

        print("TAVILY RESULTS:", len(results))

        return results

    except requests.exceptions.Timeout:

        print("TAVILY TIMEOUT")
        return []

    except requests.exceptions.RequestException as e:

        print("TAVILY REQUEST ERROR:", e)
        return []

    except Exception as e:

        print("TAVILY UNKNOWN ERROR:", e)
        return []