# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html

from scrapy import Item, Field


# Define items.
class OlympicscraperItem(Item):
    # Defining the fields for our item.

    # The season of the Olympics.
    season = Field()
    
    # The year the Olympics were held.
    year = Field()

    # The number of individual participants.
    participants = Field()

    # The number of delegates registered.
    delegates = Field()
