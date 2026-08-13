from typing import List
from urllib import response

from tavily import TavilyClient

from app.config import TAVILY_API_KEY

from app.schemas import SearchResult


class SearchService:

    def __init__(self):

        self.client = TavilyClient(
            api_key=TAVILY_API_KEY
        )


    def search(
        self,
        query: str,
        max_results: int = 5,
    ) -> List[SearchResult]:

        response = self.client.search(

            query=query,

            search_depth="basic",

            max_results=max_results,

            include_answer=False,

            include_raw_content=False,
        )
        print("\nRAW TAVILY RESPONSE")
        print(response)

        results = []

        for item in response.get("results", []):

            results.append(

                SearchResult(

                    title=item.get("title", ""),

                    url=item.get("url", ""),

                    content=item.get("content", ""),

                    score=item.get("score", 0.0),

                )

            )

        return results


search_service = SearchService()