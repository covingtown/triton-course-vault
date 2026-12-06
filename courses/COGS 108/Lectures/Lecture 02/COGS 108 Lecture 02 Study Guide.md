# COGS 108 Lecture 02: Data Structures

## What this lecture is about

Before you can analyze data you have to know what shape it comes in and how to get it into a shape your tools can use. Data sort into structured, semi-structured and unstructured kinds, and come in file formats you will meet (CSV, JSON, XML); **tidy** and **clean** are two different properties, and together they make data ready for use ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=4|S4]], [[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=35|S35]]). Unstructured sources (text, websites) get turned into tidy tables, and web data should be accessed politely ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=44|S44]]). The week is framed as giving you tools: wrangling with pandas, plus git and Anaconda for Discussion 1 ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=2|S2]]).

## Controlling your environment

Code behaves differently depending on more than your own software: the operating system, Python and the libraries all matter ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=3|S3]]). That is why Discussion 1 asks you to use conda. There are three flavors of environment control:

| Tool type | Examples | What it lets you do |
| --- | --- | --- |
| Package manager | pip | Install a given version of a package, upgrade, downgrade ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=3\|S3]]) |
| Virtual environment manager | conda, venv | Keep different Python + library environments and switch between them per project ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=3\|S3]]) |
| Virtual machine | docker, parallels | Keep different OS + Python + library environments per project, for complete control and reproducibility ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=3\|S3]]) |

For Discussion 1 you install git and Anaconda and get a GitHub login ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=2|S2]]).

## Three kinds of data

Data differ in how much organization is built in ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=4|S4]]):

| | Structured | Semi-structured | Unstructured |
| --- | --- | --- | --- |
| Where it lives | Database (SQL): tables with rows and columns | Not in a relational database, but still has organizational properties | Non-tabular ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=4\|S4]]) |
| Key property | Requires a relational key | Formats: CSV, XML, JSON | No relationships inherent in the data ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=4\|S4]]) |
| Share of all data | 5-10% | (not given) | 80% of the world's data by bytes ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=4\|S4]]) |
| Examples | Database tables | CSV, XML, JSON files | Images, text, audio, videos |

The semi-structured kind is what you will mostly use in this course ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=11|S11]]).

## Structured data: databases

A database is an organized collection of structured information. Databases manage huge datasets, control access to data, often ensure consistency across a huge number of users, let you pull out a subset with a query, and can run an analysis inside the database and return a report ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=5|S5]]).

> [!definition] Relational database
> A set of interdependent tables. Its three payoffs are efficient data storage, avoiding ambiguity, and increased data privacy ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=6|S6]]).

### How tables relate: unique identifiers

Information is spread across several tables, and entries in different tables are related to one another by a **unique identifier** ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=7|S7]]). The restaurant example has three tables that all share the `id` column ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=8|S8]]):

**restaurant**

| name | id | address | type |
| --- | --- | --- | --- |
| Taco Stand | AH13JK | 1 Main St. | Mexican |
| Pho Place | JJ29JJ | 192 Street Rd. | Vietnamese |
| Taco Stand | XJ11AS | 18 W. East St. | Fusion |
| Pizza Heaven | CI21AA | 711 K Ave. | Italian |

**health inspections**

| id | inspection_date | inspector | score |
| --- | --- | --- | --- |
| AH13JK | 2018-08-21 | Sheila | 97 |
| JJ29JJ | 2018-03-12 | D'eonte | 98 |
| JJ29JJ | 2018-01-02 | Monica | 66 |
| XJ11AS | 2018-12-16 | Mark | 43 |
| CI21AA | 2018-08-21 | Anh | 99 |

**rating**

| id | stars |
| --- | --- |
| AH13JK | 4.9 |
| JJ29JJ | 4.8 |
| XJ11AS | 4.2 |
| CI21AA | 4.7 |

([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=8|S8]])

Follow `JJ29JJ` (Pho Place) across the tables: one row in `restaurant`, two rows in `health inspections` (two separate inspections), one row in `rating` ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=8|S8]]). Each restaurant is described once, while its inspections are separate rows. Efficient data storage is one of the three payoffs of relational databases ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=6|S6]]).

> [!warning] Common confusion
> Names are not keys. Two different restaurants with the same name have different unique identifiers: the two Taco Stands are `AH13JK` and `XJ11AS` ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=9|S9]]). The identifier, not the name, removes ambiguity.

### Relational vs. non-relational

Relational databases (SQLite, MySQL, Postgres) work with tables with "relationships" established between tables. Non-relational (NoSQL) databases (Hadoop, Hive, Apache CouchBase) have no tables; they use key-value pairs to look up data ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=10|S10]]).

## Semi-structured data formats

Semi-structured data is often tabular, like a spreadsheet or SQL database, but not always. What defines it is that it is formatted using agreed-upon organization principles ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=11|S11]]).

### CSV

A CSV file has the extension `.csv`. Each column is separated by a comma and each row is separated by a new line ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=12|S12]]). The same file opened in a spreadsheet shows a grid with the first row as headers ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=13|S13]]):

```
Email,First Name,Last Name,Company,Snippet 1
example1@domain.com,John,Smith,Company 1,Snippet Sentence1
example2@gmail.com,Mary,Blake,Company 2,Snippet Sentence 2
example3@outlook.com,James,Joyce,Company 3,Snippet Sentence 3
```

([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=12|S12]])

### JSON

JSON stores **key-value pairs** and can hold nested, hierarchical data ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=14|S14]]). The simplest case is `{"Name": "Isabela"}`: `"Name"` is the key and `"Isabela"` is the value ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=14|S14]]).

Nesting means a value can itself hold more key-value pairs. In the restaurant-attributes example, `Take-out`, `Wi-Fi` and `Drive-Thru` are nested within `attributes`, and `dessert`, `latenight`, `lunch`, `dinner`, `breakfast` and `brunch` are nested within `Good For` ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=15|S15]]):

```mermaid
flowchart TD
    A["attributes"] --> B["Take-out: true"]
    A --> C["Wi-Fi: free"]
    A --> D["Drive-Thru: true"]
    A --> E["Good For"]
    E --> F["dessert: false"]
    E --> G["latenight: false"]
    E --> H["lunch: false"]
    E --> I["dinner: false"]
    E --> J["breakfast: false"]
    E --> K["brunch: false"]
```

([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=15|S15]])

### Detour: Jupyter notebooks are JSON

A Jupyter notebook file is itself JSON: a list of `cells`, each with a `cell_type` (markdown or code), `metadata` and a `source` list holding the text or code lines ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=16|S16]]).

> [!figure] Screenshot: a notebook file opened as raw JSON
> A text editor shows an `.ipynb` file as JSON with `"cells": [ ... ]`, alternating markdown and code cells, beside the Jupyter logo "is" the JSON logo. The point: a notebook is a JSON text file. ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=16|S16]])

This is why notebooks are painful under version control ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=17|S17]]). Every code cell has an `outputs` field, and when a cell produces a plot, the image is stored in the file as a long encoded text block (`"image/png": ...`) ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=18|S18]]). Those binary blobs cause problems when committing ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=20|S20]]).

Two workarounds are shown:
- **Clear output manually**: Cell → All Output → Clear → Save before committing. It removes the binary blobs, but it is a manual process, and collaborators on other machines must rerun the notebook to see the output, costing time and setup ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=19|S19]]). The slide announces three drawbacks and shows two.
- **A visual diffing tool**: ReviewNB is a GitHub app that offers visual diffing with an interface similar to the traditional Jupyter IDE, so problems with committing binary blobs disappear because the outputs are visualized ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=20|S20]]).

### XML

Extensible Markup Language is built from nodes, tags and elements, and holds nested, hierarchical data ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=22|S22]]). An opening tag (`<tag>`) and a closing tag (`</tag>`) bound an element; elements nest inside one another ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=22|S22]]). Example: a `customers` node containing `customer` elements, each with `customer_id`, `first_name`, `last_name` and `email` ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=23|S23]]).

```mermaid
flowchart TD
    A["customers"] --> B["customer"]
    B --> C["customer_id: 1"]
    B --> D["first_name: John"]
    B --> E["last_name: Doe"]
    B --> F["email: john.doe@example.com"]
```

Two more `customer` elements follow in the file (ids 2 and 3: Sam Smith, Jane Doe) ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=23|S23]]).

## Tidy data

> [!definition] Why wrangling matters
> "Good data scientists understand, in a deep way, that the heavy lifting of cleanup and preparation isn't something that gets in the way of solving the problem: it is the problem." (DJ Patil) ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=25|S25]])

Real data are often **untidy**. An Australian Bureau of Statistics spreadsheet is annotated with what is wrong: table junk at the top and bottom, a title and gender label embedded in the sheet, merged cells, a covariate used as a subheading, summary rows mixed in with the data, and NA entries ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=26|S26]]). **Data wrangling** converts it into a tidy table with one row per area, gender and age group, and columns for state, area, eligible participants, participation rate and total participants ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=27|S27]], [[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=28|S28]]).

> [!figure] Spreadsheet screenshot: untidy survey data vs. its tidy version
> Left: a crowded spreadsheet with red annotations marking each problem (table junk, merged cells, subheadings, summary rows, NA). Right: a plain table where every row is one area-gender-age group. Data wrangling is the arrow between them. ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=27|S27]])

### The four rules

1. Each **variable** you measure should be in a single column ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=29|S29]]).
2. Every **observation** of a variable should be in a different row ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=29|S29]]).
3. There should be one table for each type of data ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=29|S29]]).
4. If you have multiple tables, they should include a column in each with the same column label that allows them to be joined or merged ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=31|S31]]).

The examples use a survey of four people (IDs 1004, 4587, 1727, 6879). In the demographic table, `ID` is one column (rule 1) and one person, such as 1004 Smith Jane female Frederick MD Welder, fills one row (rule 2) ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=29|S29]]). For rule 3, demographic survey data and a doctor's office measurements table (ID, Height_inches, Weight_lbs, Insulin, Glucose) are kept in separate tables ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=30|S30]]). For rule 4, both tables carry an `ID` column with the same label, so they can be merged ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=31|S31]]).

**Demographic Survey Data**

| ID | LastName | FirstName | Sex | City | State | Occupation |
| --- | --- | --- | --- | --- | --- | --- |
| 1004 | Smith | Jane | female | Frederick | MD | Welder |
| 4587 | Nayef | Mohammed | male | Upper Darby | PA | Nurse |
| 1727 | Doe | Janice | female | San Diego | CA | Doctor |
| 6879 | Jordan | Alex | male | Birmingham | AL | Teacher |

**Doctor's Office Measurements Data**

| ID | Height_inches | Weight_lbs | Insulin | Glucose |
| --- | --- | --- | --- | --- |
| 1004 | 65 | 180 | 0.60 | 163 |
| 4587 | 75 | 215 | 1.46 | 150 |
| 1727 | 62 | 124 | 0.72 | 177 |
| 6879 | 77 | 160 | 1.23 | 205 |

([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=30|S30]], [[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=31|S31]])

Tidy data is rectangular data: a grid with a header row of variable names and one row per observation ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=32|S32]]). An example has columns id, sex, glucose, insulin and triglyc for ids 101 to 105 ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=32|S32]]).

### Why tidy?

Tidy data gives a consistent data structure, fosters tool development, requires only a small set of tools to be learned, and allows datasets to be combined ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=33|S33]]).

## Tidy is not clean

> [!warning] Common confusion
> Tidy data is NOT the same as clean data ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=33|S33]]). Tidy is about **shape** (the four rules). Clean is about **record quality**.

> [!definition] Data cleaning
> The process of detecting and correcting or removing data records that are incomplete, incorrect, inaccurate or irrelevant. It often includes making sure missing data is correctly marked and that duplicate records and other errors are removed ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=34|S34]]).

Data that is both tidy and clean is ready for use ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=35|S35]]). The four-person table makes the difference concrete ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=37|S37]]):

| Version | What it looks like | Why |
| --- | --- | --- |
| Tidy (not clean) | Columns ID, Last, First, sex, height. Sex values: female, male, **fem**, male | One variable per column, but Janice Doe's sex is entered inconsistently as "fem" ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=37\|S37]]) |
| Clean (not tidy) | Columns ID, Last, First, height_m, height_f. Missing values marked NA | Missing values are marked, but height is split across two columns by sex ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=37\|S37]]) |
| Tidy + Clean | Columns ID, Last, First, sex, height. Sex values: F, M, F, M | Both properties hold ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=37\|S37]]) |

([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=37|S37]])

Full tidy + clean table:

| ID | Last | First | sex | height |
| --- | --- | --- | --- | --- |
| 1004 | Smith | Jane | F | 65 |
| 4587 | Nayef | Mohammed | M | 72 |
| 1727 | Doe | Janice | F | 60 |
| 6879 | Jordan | Alex | M | 55 |

([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=37|S37]])

> [!example] Worked example
> Why is the `height_m` / `height_f` table not tidy? Height is a single variable, but it is spread over two columns according to sex (rule 1 broken). Why is the `sex` table not clean? Janice Doe's entry reads `fem` while the others use `female` and `male`, an inconsistency that a cleaning step must fix ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=37|S37]]).

## Unstructured data

Unstructured datasets record the state of the world in a more heterogeneous way, such as a large text corpus with images and links like Wikipedia, or the mix of notes and test results in personal medical records ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=38|S38]]). Types: text files and documents, websites and applications, sensor data, image files, audio files, video files, email data, social media data ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=39|S39]]).

The strategy is to turn the unstructured source into a **tidy dataset**, then compute results from it ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=41|S41]], [[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=43|S43]], [[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=46|S46]]). Three pipelines show it, and a fourth (sentiment analysis, [[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=40|S40]]) gives only the result:

| Source | Tidy dataset | Results |
| --- | --- | --- |
| Text: sentiment analysis of text ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=40\|S40]]) | (not shown) | Text labeled Positive: 70%, Negative: 20%, Neutral: 10% ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=40\|S40]]) |
| Text: a set of novels ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=41\|S41]]) | Columns Word, Novel, Frequency; rows good / Emma / 359, young / Emma / 192, friend / Emma / 166 | A grid of line plots |
| Website: a news site ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=43\|S43]]) | Columns date, lie, explanation, url | A calendar view of days with a public lie or falsehood |
| Text (lyrics): 15,000 songs that charted on the Billboard Hot 100 between 1958 and 2017 ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=46\|S46]]) | Columns song, Artist, Released, Reduction; e.g. Cheap Thrills / Sia / 2016 / 76 | A distribution of repetitiveness |

> [!figure] Pipeline diagram: unstructured text to tidy dataset to results
> Left, a box set of novels (text); middle, the small tidy table of word counts for Emma; right, a grid of line plots (results). The same text, tidy dataset, results pattern repeats in the website and lyrics examples. ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=41|S41]])

```mermaid
flowchart LR
    A["text / website"] --> B["tidy dataset"]
    B --> C["results"]
```

([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=41|S41]], [[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=43|S43]], [[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=46|S46]])

## Getting data from a website

Prefer API access. If there is no API, check whether web scraping is possible in a reasonable fashion. Be nice and don't slam the servers, and identify yourself as a scraper if at all possible ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=44|S44]]).

An API request goes in four steps ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=45|S45]]):

```mermaid
flowchart TD
    A["Website gives you a way to authenticate (e.g. keys or OAuth)"] --> B["You create a text string that asks for the thing you want in a particular way"]
    B --> C["You turn that text string into an HTTP request on the website"]
    C --> D["Website returns the thing you're looking for as XML or JSON or similar via HTTP"]
```

([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=45|S45]])

> [!figure] Title image: Python BeautifulSoup web scraping
> A title card for a Python BeautifulSoup web scraping tutorial, with no explanation of how scraping works. ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=42|S42]])

## Know for the exam

- [ ] Distinguish structured, semi-structured and unstructured data and give examples and rough shares of each ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=4|S4]])
- [ ] Explain what a relational database is and why unique identifiers (not names) relate tables ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=6|S6]], [[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=9|S9]])
- [ ] Contrast relational (SQL) with non-relational (NoSQL, key-value) databases ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=10|S10]])
- [ ] Read and recognize CSV, JSON (key, value, nesting) and XML (tags, elements, nodes) ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=12|S12]], [[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=14|S14]], [[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=22|S22]])
- [ ] Explain why a Jupyter notebook (a JSON file) is hard to version control ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=18|S18]], [[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=20|S20]])
- [ ] State the four tidy data rules and spot violations ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=29|S29]], [[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=31|S31]])
- [ ] Define data cleaning and explain how tidy differs from clean, using the four-person table ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=34|S34]], [[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=37|S37]])
- [ ] Describe the three levels of environment control: package manager, virtual environment manager, virtual machine ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=3|S3]])
- [ ] Describe polite web data access and the steps of API access ([[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=44|S44]], [[COGS 108 Lecture 02 Slides - Data Structures.pdf#page=45|S45]])
