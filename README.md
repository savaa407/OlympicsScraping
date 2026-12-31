clearly explain the /required environment, /dependencies, /installation, /execution commands, and /expected outputs.

The documentation explains the /research question, /data source(s), operationalization choices
(i.e., collection scope, extracted variables, and data cleaning), collection period, /relevant limitations,
and /individual team member contributions.


See "pyproject.toml" for required packages.


# Olympics Web Scraper

## Project Description

### 1. Abstract
This project implements a web scraper using Python and Scrapy to collect
historical data on participation in the Summer and Winter Olympic Games over the years.

The collected data is processed through a Scrapy item pipeline and
exported into a CSV file for further statistical analysis.

### 2. Research Question
This web scraper project is made, with the purpose of helping to answer the following question:

"How have the numbers of participating athletes and delegations changed
over time in the Summer and Winter Olympic Games?"

### 3. Data Sources

All data is collected from Wikipedia:

- [Summer Olympic Games](https://en.wikipedia.org/wiki/Summer_Olympic_Games)
- [Winter Olympic Games](https://en.wikipedia.org/wiki/Winter_Olympic_Games)

More specifically the scraper gets information from the tables containing historical data,
regarding participation throughout the different editions of the Olympics, using CSS selectors.

## Operationalization Choices

### 4. Collection Scope
The scope of the collection has been limited to the Olympic competitions, organized the IOC(International Olympic Committe).

### 5. Extracted Variables
| Variable | Data Type | Description |
|---|---|---|
| season | String | Summer or Winter Olympic Games |
| year | Integer | Year of the Olympic Games |
| participants | Integer | Total number of participating athletes |
| delegates | Integer | Number of participating delegations |

### 6. Data Cleaning
The extracted data is processed using a Scrapy item pipeline.

The following transformations are applied:

- Conversion of numerical strings into integers;
- Removal of "," thousands separators from numerical values;
- Exclusion of cancelled and future Olympic editions;
- Handling of exceptional numerical representations.
(E.g. Regarding the participating teams in the 2018 Winter Olympics, it is recorded as `92+1` on Wikipedia.
The value is converted to `92`, since the participants of the `+1` team were already part of the other `92` delegations.

### 7. Project Structure

```text
OlympicsScraping/
├── olympicscraper/
│   ├── spiders/
│   │   ├── __init__.py
│   │   └── olympic.py
│   ├── __init__.py
│   ├── items.py
│   ├── middlewares.py
│   ├── pipelines.py
│   └── settings.py
├── .gitignore
├── scrapy.cfg
├── pyproject.toml
├── uv.lock
├── olympics.csv
└── README.md
```

#### Main Components

- `olympic.py`: Extracts data from the Wikipedia webpages.
- `items.py`: Defines the structure of the scraped items.
- `pipelines.py`: Cleans and transforms the extracted data.
- `settings.py`: Contains the Scrapy project configuration.
- `scrapy.cfg`: Contains the Scrapy project settings.
- `pyproject.toml`: Defines project requirements and dependencies.
- `uv.lock`: Records resolved dependency versions.
- `olympics.csv`: Contains the resulting dataset.

## Installation and Reproducibility


### 8. Environment and Dependencies

#### Required Environment

- Python 3.14 or newer;
- uv package;
- Git.

#### Python Dependencies

- `scrapy`;
- `requests`;
- `itemadapter`;
- `ipython`.

The project dependencies and Python version requirements are also specified in `pyproject.toml`.

/The `uv.lock` file ensures reproducibility by recording the exact
/resolved dependency versions.

### 9. Installation

Clone the GitHub repository:

```powershell
git clone https://github.com/savaa407/OlympicsScraping.git
```

Navigate to the project directory:

```powershell
cd OlympicsScraping
```

Install the required dependencies using uv:

```powershell
uv sync
```

### 10. Execution

To execute the web scraper, run the following command from the
project directory:

```powershell
uv run scrapy crawl olympic -O olympics.csv
```

The command furthermore exports the extracted data into a CSV file and
overwrites the existing file, if one is already present.

### 11. Expected Output

The scraper generates a file named `olympics.csv`, containing the
variables, defined in Section 5.

Each row represents one edition of the Olympic games.

Example output:

| season | year | participants | delegates |
|---|---:|---:|---:|
| Summer | 1896 | 241 | 14 |
| Summer | 1900 | 1226 | 26 |
...

## Other

### 12. Responsible Web Scraping

The scraper identifies itself through a custom User-Agent and
collects publicly available information from Wikipedia.

Only the webpages necessary to answer the research question
are requested, minimizing unnecessary traffic.

### 13. Limitations

The scraper depends on the current HTML structure of the Wikipedia
webpages. Changes to the table structure, element identifiers or
formatting may require adjustments to the CSS selectors.

The accuracy of the collected data depends on the information
available on Wikipedia.

### 14. Individual Contributions
Sava Hristov(student_nr: 2284081)- Web Scraper and Documentation;
Raya Georgieva(student_nr: )- Data Analysis and Presentation;
