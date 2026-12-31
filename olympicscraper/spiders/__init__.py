# This package will contain the spiders of your Scrapy project
#
# Please refer to the documentation for information on how to create and manage
# your spiders.

import scrapy


# Define the spider for the Book items.
class OlympicSpider(scrapy.Spider):
    # The unique name for the spider.
    name = "olympic"

    # The allowed domains for the spider to scrape.
    allowed_domains = ["https://www.wikipedia.org/"]

    # The starting URL for the spider to begin scraping.
    start_urls = [
        "https://en.wikipedia.org/wiki/Summer_Olympic_Games",
        "https://en.wikipedia.org/wiki/Winter_Olympic_Games"
    ]

    def parse(self, response):
        # Extract olympics information using `CSS` selectors.

        if "Summer_Olympic_Games" in response.url: # We check if we are in the Summer Olympics page.
            season = "Summer" # Indicate we are in the summer season.
            selector = "tbody#mwBVo tr" # Set the selector, which is for the Summer Olympics page, that goes to the relative table in the page, where our relevant data is.
        else:
            season = "Winter" # Indicate we are in the winter season.
            selector = "tbody#mwCJI tr" # Set the selector, which is for the Winter Olympics page, that goes to the relative table in the page, where our relevant data is.

        for olympic in response.css(selector): # Iterate over the rows of the table in browser page.

            if len(olympic.css("td")) != 12: # Check if the fields in the row are 12, since if they are not, that would indicate that standard Olympics were not held for that year.
                continue # If that is true than skip to the next year.

            year = olympic.css("td")[0].css("::text").get() # Extract the year.
            participants = olympic.css("td")[6].css("::text").get() # Extract the number of participants.
            delegates = olympic.css("td")[10].css("::text").get() # Extract the number of delegates/nations.

            # Provide the extracted data.
            yield {"season": season, "year": year, "participants": participants, "delegates": delegates}


#  uv run scrapy crawl olympic -O olympics.csv