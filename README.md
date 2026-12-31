# chess-atlas
Using web scraping and other Python tools to extract data about each tournament into a dashboard. This helps players identify the details about the tournaments in a single place without having to visit many different websites.

The goal of this project is to create a fully functioning dashboard from which chess players can easily compare tournaments without having to use various websites or links.

The current chess.ca website allows only for filtering by location, type and name of tournament.
![chess.ca website](image.png)

We first webscrape chess.ca which contains all tournaments data for tournaments in Canada using Beautiful Soup, but we get no data as the data is stored in a json file and not a html file. Hence we use json5 to webscrape chess.ca.

We then store all this data in a csv file and use python to connect to the csv file using SQlite3 module of Python.

We use Streamlit module of Python to create a dashboard with various features like searching, comparing, tournament calendar and Favourite Tournaments.

The next steps will involve webscraping each tournaments link to identify prize money, exact location, entry fees so that we can reduce time taken by users to navigate to each link to find all this data. This will make the dashboard more effective and the only tool players will need to use when finding the right tournaments for them.



