# How have the numbers of participating athletes and delegations
# changed over time in the Summer and Winter Olympic Games?

import requests
import scrapy


# Make a `GET` request to the Wikipedia.
# response = requests.get(
#     # The website.
#     "https://www.wikipedia.org/",

#     # We disclose who we are.
#     headers = {
#         "User-Agent": "AssignmentBot/1.0 (s.hristov@student.tue.nl)"
#     }
# )


class Olympics(scrapy.Spider):

    name = "olympics"
    start_urls = ["https://en.wikipedia.org/wiki/Summer_Olympic_Games"]

    custom_settings = {"USER_AGENT": "AssignmentBot/1.0 (s.hristov@student.tue.nl)"}

    # Parse the response and extract the data
    def parse(self, response):
        for olympic in response.css("tbody#mwBVo tr"):

            if len(olympic.css("td")) != 12:
                continue

            year = olympic.css("td")[0].css("::text").get()
            participants = olympic.css("td")[6].css("::text").get()
            delegates = olympic.css("td")[10].css("::text").get()

            # Provide the extracted data.
            yield {"year": year, "participants": participants, "delegates": delegates}


# uv run scrapy runspider summer_olymp.py -O summer_olymp.csv