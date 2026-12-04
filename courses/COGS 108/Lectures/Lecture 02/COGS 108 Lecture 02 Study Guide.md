# COGS 108 — Lecture 02: Data Structures

> [!abstract] Executive Summary & Scope (High-yield conceptual summary)
> This lecture establishes the fundamental data structures, environmental configuration tools, and preparation frameworks essential for modern data science. It contrasts structured relational databases (SQL, unique identifiers, foreign keys) with semi-structured formats (CSV, JSON, XML) and unstructured data types (images, audio, text corpora). Crucially, the module draws a sharp distinction between **Tidy Data** (structural rectangularity where variables are columns, observations are rows, and tables link via shared keys) and **Clean Data** (the absence of missing, erroneous, or duplicate records). Finally, the lecture introduces techniques for extracting web data via APIs and sentiment analysis pipelines (Slides 1–46).

---

## 1. Deep Theoretical Breakdown & Slide Analysis

### Environmental Control & Software Stack
- **Environment Reproducibility**: Code functionality is dictated not only by source code (managed via Git) but also by the underlying operating system, Python version, and installed libraries `(Slides 2–3)`.
- **Three Tiers of Environment Management**:
  - *Package Managers* (`pip`): Install, upgrade, and downgrade individual library versions `(Slide 3)`.
  - *Virtual Environment Managers* (`conda`, `venv`): Maintain isolated Python and library environments to switch between project requirements `(Slide 3)`.
  - *Virtual Machines* (`docker`, `parallels`): Provide complete operating system, Python, and library isolation for absolute reproducibility `(Slide 3)`.

### Taxonomy of Data Structures
- **Structured Data**: Comprises approximately 5–10% of global data by volume. Stored in SQL databases in tabular format (rows and columns) requiring relational keys `(Slide 4)`.
- **Semi-Structured Data**: Does not reside in a strict relational database but possesses inherent organizational properties and agreed-upon formatting principles (e.g., CSV, XML, JSON) `(Slides 4, 11)`.
- **Unstructured Data**: Comprises roughly 80% of global data by volume. Consists of non-tabular, heterogeneous data with no inherent structural relationships (e.g., images, text, audio, video) `(Slides 4, 38)`.

### Relational Databases & Structured Storage
- **Database Functions**: Manage massive datasets, control user access, ensure data consistency across concurrent users, execute queries to isolate subsets, and run analyses to generate reports `(Slide 5)`.
- **Core Benefits of Relational Databases**:
  1. *Efficient Data Storage* `(Slide 6)`.
  2. *Avoid Ambiguity*: Prevents naming collisions (e.g., two different restaurants named "Taco Stand" are disambiguated by unique primary and foreign keys) `(Slides 6, 9)`.
  3. *Increase Data Privacy* `(Slide 6)`.
- **Database Typologies**:
  - *Relational (SQL)*: SQLite, MySQL, Postgres. Relies on tables with explicit relationships established via unique identifiers `(Slides 7–10)`.
  - *Non-Relational (NoSQL)*: Hadoop, Hive, Apache CouchBase. Relies on key-value pairs rather than tables `(Slide 10)`.

### Semi-Structured Data Formats
- **CSV (Comma-Separated Values)**: Each column is separated by a comma, and each row is separated by a new line, utilizing the `.csv` extension `(Slide 12)`.
- **JSON (JavaScript Object Notation)**: Organizes data using key-value pairs and nested, hierarchical structures `(Slide 14)`. Attributes can be deeply nested within parent keys `(Slide 15)`.
- **XML (Extensible Markup Language)**: Organizes hierarchical data using nodes, opening/closing tags (`<tag>`, `</tag>`), and elements `(Slide 22)`.

### Tidy Data vs. Clean Data
- **The Centrality of Preparation**: Data cleanup and preparation is not a peripheral hurdle; as DJ Patil notes, *"it is the problem"* `(Slide 25)`.
- **Four Rules of Tidy Data**:
  1. Each measured variable must be in a single column `(Slide 29)`.
  2. Every observation of a variable must be in a different row `(Slide 29)`.
  3. There must be one table for each type of data `(Slide 30)`.
  4. Multiple tables must include a shared column label allowing them to be joined or merged `(Slide 31)`.
- **Rectangular Equivalence**: Tidy data is fundamentally rectangular data `(Slide 32)`.
- **Benefits of Tidy Data**: Establishes consistent data structure, fosters tool development, limits the required set of tools to be learned, and allows disparate datasets to be combined easily `(Slide 33)`.
- **Tidy vs. Clean**: TIDY data is *not* the same as CLEAN data `(Slide 33)`.
- **Data Cleaning**: The process of detecting, correcting, or removing data records that are incomplete, incorrect, inaccurate, or irrelevant. It ensures missing data is properly marked and duplicate records are expurgated `(Slide 34)`. Data that is *both* tidy and clean is ready for analysis `(Slide 35)`.

### Unstructured Data & Web Access
- **Unstructured Diversity**: Reflects the state of the world in heterogeneous formats, such as text corpora, web pages, medical records, sensor streams, and multimedia files `(Slides 38–39)`.
- **Text Mining & Sentiment Analysis**: Analyzing unstructured text corpora (e.g., sentiment scoring into positive, negative, and neutral percentages) and transforming text into tidy datasets (e.g., tracking word frequency by novel) `(Slides 40–41)`.
- **Web Data Extraction Protocols**:
  - *API Access (Preferred)*: Authenticate via keys or OAuth, construct a text query string, execute an HTTP request, and receive structured JSON or XML responses `(Slides 44–45)`.
  - *Web Scraping*: Used when no API exists; requires polite request rates (avoiding server overload) and self-identification as a scraper `(Slide 44)`.

---

## 2. Key Terminology & Comparative Taxonomy

| Term / Concept | Definition & Empirical Mechanics |
| :--- | :--- |
| **Structured Data** | Quantitative, tabular data stored in relational databases (SQL) with rows, columns, and relational keys. Comprises 5-10% of global data by volume. |
| **Semi-Structured Data** | Non-relational database data that still maintains organizational properties and agreed-upon formatting principles (e.g., CSV, JSON, XML). |
| **Unstructured Data** | Non-tabular, heterogeneous data lacking inherent structural relationships (e.g., images, text, audio, video). Comprises ~80% of global data by bytes. |
| **Relational Database** | An organized collection of interdependent tables linked by unique identifiers to ensure efficient storage, reduce ambiguity, and enhance privacy. |
| **Primary / Foreign Key** | Unique identifiers (`unique_identifier`) assigned to records across tables to relate entries unambiguously (e.g., linking restaurant names to health inspection scores). |
| **CSV (Comma-Separated Values)** | A semi-structured tabular format where columns are delimited by commas and rows are delimited by newlines, utilizing the `.csv` file extension. |
| **JSON (JavaScript Object Notation)** | A hierarchical data format utilizing key-value pairs to represent nested attributes and structured objects. |
| **XML (Extensible Markup Language)** | A markup format utilizing nodes, opening/closing tags (`<tag>`, `</tag>`), and nested elements to represent hierarchical data. |
| **Tidy Data** | A rectangular data organization standard where each variable is a column, every observation is a row, each data type has a single table, and tables share join keys. |
| **Clean Data** | Data that has undergone preprocessing to detect, correct, or remove incomplete, incorrect, inaccurate, duplicate, or irrelevant records and properly mark missing values. |
| **API (Application Programming Interface)** | A programmatic access method where a user authenticates via keys/OAuth, sends an HTTP request, and receives structured JSON or XML data. |
| **Web Scraping** | The automated extraction of content from websites when API access is unavailable, requiring controlled request rates and scraper identification. |

---

## 3. Structural Architecture & Systems Dynamics

```mermaid
graph TD
    A["Raw World Data Corpus"] --> B["Data Structural Classification"]
    
    B --> C["Structured Data (5-10%)"]
    B --> D["Semi-Structured Data"]
    B --> E["Unstructured Data (80%)"]
    
    C --> C1["Relational Databases (SQL)"]
    C --> C2["Tables with Rows & Columns"]
    C --> C3["Relational Keys Required"]
    
    D --> D1["CSV: Comma & Newline Delimited"]
    D --> D2["JSON: Key-Value Pairs & Nested Objects"]
    D --> D3["XML: Nodes, Tags, & Elements"]
    
    E --> E1["Text Corpora & Sentiment Analysis"]
    E --> E2["Multimedia (Images, Audio, Video)"]
    E --> E3["Websites & Sensor Data"]
    
    C1 --> F["Data Wrangling Pipeline"]
    D1 --> F
    E1 --> F
    
    F --> G["Tidy Data Transformation"]
    G --> G1["Variables in Single Columns"]
    G --> G2["Observations in Separate Rows"]
    G --> G3["Shared Join Keys Across Tables"]
    
    G --> H["Data Cleaning Process"]
    H --> H1["Detect & Remove Errors/Duplicates"]
    H --> H2["Correct Incomplete/Inaccurate Records"]
    H --> H3["Properly Mark Missing Values (NA)"]
    
    H --> I["Analysis-Ready Data"]
```

---

## 4. Quantitative & Statistical Formalism
*(Note: No formal mathematical equations or statistical formulas are introduced in Lecture 02; domain mechanics rely entirely on structural database theory, data organization rules, and programming interfaces.)*

---

## 5. Exam-Ready Active Recall & Scenario Drills

> [!question] Drill 1: Data Structure Classification
> A researcher downloads a massive collection of raw audio recordings and high-resolution security camera footage from a city traffic intersection. According to the data typology presented in Lecture 02, what percentage of global data do these files represent, and what structural classification do they fall under?
>
> > [!faq]- Click to reveal solution
> > **Answer:** These files represent **Unstructured Data**, which accounts for approximately **80% of the world's data by bytes**. Unstructured data is non-tabular, heterogeneous, and possesses no inherent relationships within the data.

> [!question] Drill 2: Relational Databases & Ambiguity
> Two different restaurants in a city are both named "Taco Stand." In a poorly designed flat file, this causes record collision and ambiguity. How do relational databases resolve this issue?
>
> > [!faq]- Click to reveal solution
> > **Answer:** Relational databases resolve this ambiguity by assigning a **unique identifier (primary/foreign key)** to each restaurant record. Even though the `name` field is identical ("Taco Stand"), their distinct unique identifiers (`AH13JK` vs. `XJ11AS`) ensure that health inspection dates, inspector names, and ratings are linked to the correct physical establishment without ambiguity.

> [!question] Drill 3: Tidy Data Rules
> A student is working with survey data where each participant's survey responses across four different time points are stored as four separate columns in a single row. Is this dataset considered "Tidy"? Why or why not?
>
> > [!faq]- Click to reveal solution
> > **Answer:** **No, this dataset is not Tidy.** According to Tidy Data Rule #1 (*Each variable you measure should be in a single column*) and Rule #2 (*Every observation of a variable should be in a different row*), storing repeated measures across wide columns violates rectangular tidy principles. The data should be reshaped (melted/pivoted) so that time point and the measured response are distinct vertical variables across separate rows for each observation.

> [!question] Drill 4: Tidy vs. Clean Data
> True or False: If a dataset is confirmed to be "Tidy," it is automatically "Clean" and ready for statistical modeling and machine learning analysis. Explain your reasoning.
>
> > [!faq]- Click to reveal solution
> > **Answer:** **False.** Tidy data and clean data are distinct concepts. While Tidy data refers to the structural rectangular organization of variables and observations, Clean data refers to the absence of missing, incorrect, inaccurate, duplicate, or irrelevant records. A dataset can be perfectly rectangular and tidy while still containing missing values (`NA`), erroneous data entry typos, or duplicate patient records. Both tidying and cleaning are required before data is ready for use.

> [!question] Drill 5: API vs. Web Scraping Protocols
> When extracting data from a dynamic website, what is the preferred extraction method, and what protocol does it follow?
>
> > [!faq]- Click to reveal solution
> > **Answer:** **API (Application Programming Interface) access is preferred.** The protocol involves: (1) Authenticating with the website via keys or OAuth; (2) Constructing a text string requesting the specific data; (3) Converting that text string into an HTTP request; and (4) Receiving the returned data in a structured format such as JSON or XML via HTTP.