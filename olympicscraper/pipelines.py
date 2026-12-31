# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter


class OlympicscraperPipeline:
    def process_item(self, item):
        # Create an adapter for accessing the fields.
        adapter = ItemAdapter(item)

        # Process the season field.
        adapter["season"] = str(
            # Ensure it is a string.
            adapter["season"]
        )        

        # Process the year field.
        adapter["year"] = int(
            # Ensure it is an integer.
            adapter["year"]
        )

        # Process the participants field.
        adapter["participants"] = int(
                    # Ensure it is an integer and remove the comma from strings, e.g. 1,226 -> 1226, since it raises an error. 
                    adapter["participants"].replace(",","")
        )

        # Process the delegates field.
        if adapter["delegates"] == "92+1": # For the 2018 Winter Olympics there were 92 + 1 teams, where the "+ 1" team was composed of athlethes already part of the other 92 delegations, so we exclude it.
            adapter["delegates"] = "92"
            
        adapter["delegates"] = int(
            # Ensure it is an integer.
            adapter["delegates"]
        )
        return item
