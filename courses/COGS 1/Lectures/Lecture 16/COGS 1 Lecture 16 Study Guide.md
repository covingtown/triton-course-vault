# COGS 1 Lecture 16: Generative, Malleable, and Personal User Interfaces

## What this lecture is about

The material is the transcript of a Stanford seminar talk, "Generative, Malleable, and Personal User Interfaces," given by a researcher from the Foundation Interface Lab, saved as a PDF and cited here page by page; there are no slides. The talk argues that AI should not be bolted onto today's app-based interfaces. It should generate an information environment built around what a person is trying to do, one the person can reshape and that fits them personally ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=1&selection=252,0,278,9|R12 PDF p. 1]] %%q: we think the generative, malleable, and personal user interface is a very promising direction%%). The talk moves from a historical analogy, to why apps fail complex activities, to a system called Jelly, to a pattern called overview-detail, and ends with audience questions. The transcript is automatic and has misheard words, so only the clear passages are used.

## The research question and three ways to use AI

The lab's overarching question is what the foundational principles of a productive and convivial information environment are, one where human cognition, digital computation and information representations are seamlessly integrated ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=1&selection=116,0,138,11|R12 PDF p. 1]] %%q: what are the foundational principles of a productive and convivial information environment%%).

The talk sorts the uses of AI in information activity into three types ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=1&selection=470,0,504,7|R12 PDF p. 1]] %%q: there are three main types, right? One is using these models to generate a specific type of content%%):

| Use of AI | What it does | Limit named in the talk |
| --- | --- | --- |
| Generate content | Speeds up information activity by supplying the content you need | Not stated |
| Chatbots | Help with exploratory activity, such as learning a new domain through a series of questions and answers | Very limited, because complex activities need diverse sources of information and different functionality |
| Agents (Anthropic's computer use, OpenAI's Operator) | Receive a request and then manipulate the apps or browser on your computer | The talk says this approach has a serious problem and cannot fully use human cognition and AI together |

Table sources: ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=1&selection=550,0,566,9|R12 PDF p. 1]] %%q: Another way of using AI is through these chatbots.%%) and ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=1&selection=674,0,696,13|R12 PDF p. 1]] %%q: many complex information activities require diverse sources of information and different functionality%%).

## Why replacing the human with AI repeats an old mistake

The talk uses history as a warning, quoting the line that history often rhymes ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=1&selection=972,0,984,6|R12 PDF p. 1]] %%q: history doesn't repeat itself but often rhymes%%).

1. In the first industrial revolution, one steam engine drove a whole factory through axles, belts and pulleys. The machine needing the most power had to sit close to the power source, so the factory layout was designed around power delivery ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=2&selection=250,0,276,9|R12 PDF p. 2]] %%q: the layout of the factory is uh designed to accommodate the power delivery mechanism%%).
2. When electricity arrived, the talk cites Eric Bunyelson and Andrew McCaffey, who found that people bought the largest electric motors and put them where the steam engine had been. They changed neither the layout nor how things were manufactured, and productivity barely improved for over thirty years ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=2&selection=370,0,394,12|R12 PDF p. 2]] %%q: They didn't change the factory layout, they didn't change how things are manufactured%%).
3. Productivity skyrocketed only when a new layout or manufacturing workflow was designed, one that fits the natural workflow of the material ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=2&selection=494,0,512,8|R12 PDF p. 2]] %%q: the new workflow meets the natural workflow of the material%%).

The parallel: in the app-based graphical user interface (the "first UI revolution"), you are the power source driving each app, and each app is like a machine ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=2&selection=600,0,620,3|R12 PDF p. 2]] %%q: we are the power source that drive the each individual app%%). Computer-use agents simply substitute AI for the human as the power source ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=2&selection=808,0,816,2|R12 PDF p. 2]] %%q: we're substituting human with AI%%). The lesson from history is to redesign the environment, not just swap the power source. The talk adds that HCI evidence already shows the application-centric paradigm does not suit complex information activity. Nardi's summary: it does not support the complexity, flexibility or sociality of human activity, and we should move beyond separate applications and file-and-folder systems ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=2&selection=980,0,1000,8|R12 PDF p. 2]] %%q: does not support the complexity, flexibility, or sociality of human activity%%).

The talk sets up three questions to answer ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=2&selection=1076,0,1090,9|R12 PDF p. 2]] %%q: what is the natural workflow of information activity?%%):

1. What is the natural workflow of information activity?
2. Why has the application-centric paradigm failed to achieve it?
3. What is different this time with AI?

## The natural workflow: dynamic, chaotic and personal

"Iterative process of collecting, processing and editing information" is true but not helpful. "Iterative" sugarcoats the complexity and does not reveal why the process is messy ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=2&selection=1312,0,1338,10|R12 PDF p. 2]] %%q: the word iterative, which we often use in HCI, is really sugarcoating the complexity%%).

> [!definition] Information activity: dynamic and personal
> It is **dynamic**, even chaotic: you find sources, judge which are useful, revise your goal, form a new understanding, then look for other things ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=3&selection=334,0,358,9|R12 PDF p. 3]] %%q: you need to s find all kinds of information sources, try to determine%%). It is **personal**: your goal is so specific that no single source meets it, and no application offers exactly the function you want ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=3&selection=512,0,532,4|R12 PDF p. 3]] %%q: no single source of information out there will meet your goal%%).

## Why apps fail: the mismatch

An app or web page is built by specific developers with their own idea of what users need, offering specific information and functions. A user in a specific context may want a slightly different goal, interface, information or function ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=3&selection=734,0,752,4|R12 PDF p. 3]] %%q: They somehow develop this understanding of how they think user%%). David Carger's phrase: no developer can predict all the ways a user will want to record, annotate and manipulate information ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=3&selection=968,0,984,4|R12 PDF p. 3]] %%q: no developer can predict all the ways a user%%).

> [!example] Worked example: the Airbnb app
> The speaker cares about price and rating when finding a place to stay, but the map shows no rating. To see it, the speaker must click each listing ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=3&selection=1112,0,1126,3|R12 PDF p. 3]] %%q: there's no rating on the map, right? For%%). The speaker also wants to know whether a place is pet friendly (the speaker has two dogs and wants to travel with them), but the developer chose which details appear on the card, and pet friendliness is not among them, so the speaker has to open a detail page ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=3&selection=1354,0,1368,3|R12 PDF p. 3]] %%q: The developer decides that for this entity, the%%).
>
> A filter does not fix this. If the speaker filters for pet friendly, every other place disappears, but the speaker wants places with a dog-friendly icon shown alongside places without one while weighing all the factors ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=4&selection=484,0,496,4|R12 PDF p. 4]] %%q: the software, yes, they provide some kind%%).

A second example: a faculty directory shows what the developer chose, so a student who wants office hours or research area must open each person's page ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=4&selection=572,0,594,4|R12 PDF p. 4]] %%q: As a student you may be curious about the faculty's office hour%%).

### It is an economic problem

Engelbart noticed the problem before digital applications or personal computers existed: systems are designed for a large statistical population, with no attempt to fit individuals, whereas a system that augments human intellect should adapt to the individual ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=4&selection=742,0,762,5|R12 PDF p. 4]] %%q: no attempts have have been made to fit the individual needs%%). The talk's diagnosis is that this is fundamentally an economic problem, not an HCI problem: it is cheaper to abstract the common needs of a large population and build reusable solutions than to build a custom solution for each user ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=4&selection=912,0,930,5|R12 PDF p. 4]] %%q: It is just more economic to abstract the common needs%%). That is why there is no grant-writing app, family travel app or dinner-party app: everybody does these differently ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=4&selection=998,0,1012,3|R12 PDF p. 4]] %%q: there's no grant writing or research proposal app%%).

The result is two bad options: **rigid apps** that dictate how to use them, or **bloated apps** that dump everything anyone might need into one app that becomes too complex to use ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=4&selection=1086,0,1100,4|R12 PDF p. 4]] %%q: we have rigid apps that developer think, okay%%).

### The problem at the activity level

Developers optimize the experience inside their own app. The operating system, which should help coordinate activity, offers little beyond virtual desktops ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=4&selection=1272,0,1288,9|R12 PDF p. 4]] %%q: the operating system who's supposed to provide more structure%%). Yet one activity spans many apps: research finds data science workers juggle 13 categories of applications in their daily work ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=4&selection=1398,0,1416,12|R12 PDF p. 4]] %%q: data science workers need to juggle 13 categories of applications%%). The consequences are a fragmented workflow, challenging information management, messy desktops and tab explosion ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=5&selection=340,0,362,10|R12 PDF p. 5]] %%q: we suffer from very fragmented workflow, right? And really challenging information management%%).

> [!warning] Common confusion
> The problem is not that individual apps are badly made. The talk says the developers are right for the most part ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=3&selection=770,0,782,5|R12 PDF p. 3]] %%q: And they're correct for the most part.%%). The problem is that a fixed, general-purpose design cannot match one person's specific goal, and nothing coordinates the many apps one activity needs ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=13&selection=1056,0,1076,4|R12 PDF p. 13]] %%q: the operating system provides no ways for us to coordinate them%%).

## Test case: OpenAI Operator and the dinner party

The speaker paid 200 dollars to try OpenAI's Operator on organizing a dinner party ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=5&selection=502,0,520,2|R12 PDF p. 5]] %%q: I paid a $200 to be able to use it%%). What happened:

- The chat gave useful things to think about and an initial menu. When asked for recipes, Operator opened a browser and searched online, returning a list of menus and recipes with links after about four or five minutes ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=5&selection=868,0,882,4|R12 PDF p. 5]] %%q: copy the channel. A text from the chat%%).
- When asked to list ingredients and check stores, it was still working after lunch; it had looped over a subset of ingredients for unknown reasons, so the speaker paused it ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=5&selection=1426,0,1446,6|R12 PDF p. 5]] %%q: operator somehow start to loop itself by uh over this subset%%).
- It refused to recommend bottled wine ("I'm unable to help with this"), and the speaker could do nothing about it, but it cheerfully recommended board games afterward ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=6&selection=240,0,250,4|R12 PDF p. 6]] %%q: I'm unable to help with this%%).
- After four hours the speaker still had no dinner plan they were happy with. The interface ended as a browser exploded with tabs plus a very long chat history, and the dinner plan had no concrete form: it was somewhere in the chat and the tabs ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=6&selection=686,0,700,4|R12 PDF p. 6]] %%q: I still got a browser exploded with tabs%%).

The lesson: the interface was the same as before, with no meaningful information organization, making it hard to overview, manage or iterate on the activity ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=6&selection=814,0,824,3|R12 PDF p. 6]] %%q: which make it really hard for%%). What the speaker wanted was an environment that aggregates only the relevant information and functionality and organizes the whole activity. The HCI community calls this the **activity-centered interface paradigm** (activity-centered computing) ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=6&selection=924,0,936,9|R12 PDF p. 6]] %%q: the activity-centered interface paradigm or activity-centered computing%%).

## The approach: generate the environment, not a sequence of actions

The hard part before large language models was that such an environment must support any user's activity, in any domain and of any complexity, and the goal can shift mid-activity ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=6&selection=1004,0,1020,10|R12 PDF p. 6]] %%q: they may of be of any domains, any complexity%%). The current approach generates a sequence of actions on top of the existing paradigm. The lab's idea is to generate a good environment first, then run actions on top of it, using a specification-based approach ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=6&selection=1136,0,1154,11|R12 PDF p. 6]] %%q: would it be possible to actually generate a good environment%%).

```mermaid
flowchart LR
    A["User prompt (and data)"] --> B["Activity specification: information entities and structure"]
    B --> C["UI specification: choose the right UI, compose everything"]
    C --> D["Rendered GUI-based activity environment"]
    D -. "user edits the activity specification" .-> B
    D -. "user edits individual UI elements" .-> D
```

Pipeline as described: ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=7&selection=354,0,376,3|R12 PDF p. 7]] %%q: the activity specification will guide the system like, okay, what are the%%). The user can directly manipulate the activity specification and individual UI elements, because the AI will make errors ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=7&selection=520,0,538,2|R12 PDF p. 7]] %%q: I also want to be able to adjust the UI%%). The target is a generative, malleable and personal activity environment ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=7&selection=604,0,616,11|R12 PDF p. 7]] %%q: generative mailable and the personal activity environment%%).

> [!definition] Activity specification vs. UI specification
> The **activity specification** is the model of the activity, its overall structure and the information entities involved ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=8&selection=1214,0,1234,10|R12 PDF p. 8]] %%q: It's just the model of the activity, right? The overall structure.%%). The **UI specification** guides the choice of the right UI and the composition of the elements ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=7&selection=402,0,418,2|R12 PDF p. 7]] %%q: the UI specification will basically guide the system to%%). In a follow-up prompt, the system changes the activity specification (for example adding dishes, ingredients or food restrictions), and the environment changes with it ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=6&selection=1484,0,1502,13|R12 PDF p. 6]] %%q: it will sort of try to change the activity specification%%).

## Jelly: the pipeline in use

Jelly was built by the speaker's PhD student to test the pipeline's efficacy ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=7&selection=680,0,696,8|R12 PDF p. 7]] %%q: built this system jelly. Which explores this uh pipeline%%). The demo follows a user, Millie:

1. She says she is moving to San Francisco. Jelly infers a moving plan and offers moving services and a budget; she deletes fields she does not need ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=7&selection=822,0,826,5|R12 PDF p. 7]] %%q: Jelly thinks she's%%).
2. She asks about areas to live. Jelly adds a safety level to each area; she turns the list into a table ranked by safety ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=7&selection=936,0,946,3|R12 PDF p. 7]] %%q: Jelly adds the safety level and%%).
3. She says her company is on Market Street. Jelly adds a commute time for each area and suggests the two with the shortest commute ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=7&selection=1074,0,1088,5|R12 PDF p. 7]] %%q: commute time for each area in the table%%).
4. She asks for apartments in those areas. They appear on a map with safety level and commute time ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=7&selection=1160,0,1166,9|R12 PDF p. 7]] %%q: Jelly then presents available%%).
5. She changes the location from San Francisco to New York and everything updates automatically, with the structures reusable for her decision ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=8&selection=80,0,94,3|R12 PDF p. 8]] %%q: Everything updates automatically and she can reuse the%%).
6. For a dinner party, Jelly first asks who she will invite and when, instead of generating the space straight away ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=8&selection=184,0,190,10|R12 PDF p. 8]] %%q: Instead of directly generating%%).
7. Saying she and Alice are vegan makes Jelly add a dietary preference to every guest and a dietary suitability property to every dish, then update the dishes that do not meet the restrictions ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=8&selection=354,0,370,6|R12 PDF p. 8]] %%q: Jelly adds a dietary preference to all the guests%%).
8. Jelly generates a shopping plan with ingredients and stores on a map; adding a guest updates the dishes and ingredients ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=8&selection=506,0,526,11|R12 PDF p. 8]] %%q: Jelly generates a shopping plan which contains a list of ingredients%%).

The connections established by the underlying schema are what let one change ripple through the environment.

### How the interface is built from the specification

The kind of data in the activity specification decides the UI element ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=8&selection=1278,0,1300,8|R12 PDF p. 8]] %%q: based on the type of data in the uh in the activity%%):

| Data in the specification | UI generated |
| --- | --- |
| Destination | Text box |
| Moving date (a time) | Date picker |
| Areas (an array of data) | List, one item per area |
| Apartments with a geographic location | Map; each apartment appears as a card and can expand to show more details |

Source: ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=8&selection=1310,0,1320,8|R12 PDF p. 8]] %%q: for that destination, I will generate%%) and ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=9&selection=260,0,272,5|R12 PDF p. 9]] %%q: each individual apartment will be shown twice%%).

### Limits the speaker names

- Jelly's data comes from a large language model, which the talk does not advocate because the data will have errors. The focus is the specification, and future versions could use correct APIs for reliable data ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=9&selection=430,0,438,3|R12 PDF p. 9]] %%q: we do not advocate for%%).
- Jelly's UI mapping rules are a small set, with limits: the organization of panels is not the most effective; clicking an item shows details, which repeats the Airbnb problem (apartment type, moving date and pet friendliness cannot be seen on the card); and the map cannot be opened in place instead of beside ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=9&selection=648,0,658,3|R12 PDF p. 9]] %%q: this UI do not have the%%).
- So the UI specification must be expressive enough to describe diverse, high-quality UIs, **AI-operable** so AI can set the configuration, and **end-user manipulable** so people can fix the AI's errors ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=9&selection=974,0,988,3|R12 PDF p. 9]] %%q: both AI or purple so that AI can%%).

## Design patterns as the building blocks

To describe numerous UIs, the lab drew on Christopher Alexander's pattern language for architecture, which has strongly influenced software engineering and user interfaces ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=9&selection=1102,0,1120,11|R12 PDF p. 9]] %%q: inspired by the work that is done by Christopher Alexander's%%).

> [!definition] Pattern (Alexander's notion)
> A pattern describes a problem that occurs over and over in an environment and the core solution to it, so that the solution can be used a million times over without doing it the same way twice ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=9&selection=1294,0,1310,5|R12 PDF p. 9]] %%q: use a solution a million times over without doing%%). To get this, identify the invariant, the common properties among the problems, and then vary the rest ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=9&selection=1406,0,1420,4|R12 PDF p. 9]] %%q: you need to identify the invariant in this%%).

Traditionally human designers apply patterns (the talk gives Apple's design guide as an example). The goal here is patterns that are AI-operable and user-manipulable ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=10&selection=368,0,392,4|R12 PDF p. 10]] %%q: we want this pattern to be uh AI operable and and the user%%).

### The overview-detail pattern

> [!definition] Overview-detail pattern
> Two views: an **overview** showing many information entities and a **detail** view giving detailed information about one entity. It serves the essential need to browse a large amount of things and then dive into specific ones ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=10&selection=562,0,578,8|R12 PDF p. 10]] %%q: One overview which shows a bunch of information entities%%).

It is everywhere: Amazon search results and product pages, Airbnb (map as overview, cards as detail), flight booking, email, Google Scholar and Google search ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=10&selection=700,0,720,8|R12 PDF p. 10]] %%q: When you shop on Amazon, the search result returns an overview%%). Each site gives a single fixed instantiation, with little or no customizability ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=10&selection=914,0,928,7|R12 PDF p. 10]] %%q: it uses a single instantiation of the pattern%%).

To make it malleable, the lab collected 156 diverse websites and found more than 300 instances of the pattern ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=10&selection=1146,0,1166,8|R12 PDF p. 10]] %%q: we were able to identify more than 300 from 156 websites%%). They distilled three key dimensions:

| Dimension | What it covers |
| --- | --- |
| Layout | The layouts within the overview, and the layout between overview and detail view |
| Composition | The mapping of data across the different views |
| Content | What kind of content is shown in the overview and what in the detail view |

Source: ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=10&selection=1196,0,1204,11|R12 PDF p. 10]] %%q: We distilled three key dimensions.%%).

### Malleable overview-detail in demos

- **Couch shopping.** The key attributes are width, height and length. Instead of opening every item, switch to attribute mode and surface those attributes in the overview. You can also hide details you do not care about, put overview and detail side by side, and drag an attribute from detail into overview ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=11&selection=304,0,326,2|R12 PDF p. 11]] %%q: Well when I buy couch, the most important attributes I care is%%).
- **AI-generated attributes.** If the system lacks an attribute, such as total cost, you can prompt AI to create it by combining existing ones. Generated attributes carry a mark that the AI generated them and errors may exist ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=11&selection=1058,0,1074,4|R12 PDF p. 11]] %%q: all the AI generated attributes will have this mark%%).
- **Layout recommendations.** Selecting one numerical attribute (seller's review) gets a histogram suggestion; selecting two numerical attributes gets a scatter plot ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=11&selection=1156,0,1172,10|R12 PDF p. 11]] %%q: because it's a single numerical value, the system recommends%%). A color property made by AI from text or image allows browsing in a color space ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=12&selection=148,0,172,8|R12 PDF p. 12]] %%q: it can look at the image, you know, generate the color uh property%%).
- **Reformatting attributes.** Vendors name things inconsistently, so AI can reformat the attributes (brand, resolution, frame rate) so they are easy to compare ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=12&selection=398,0,416,4|R12 PDF p. 12]] %%q: we can ask AI to reformat the attributes so that%%).
- **Hotels and food delivery.** Surface the rating onto the map to see price and rating together, pull a collect button onto the map to gather candidates and compare them later, and surface calories in a food-delivery overview ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=12&selection=574,0,590,3|R12 PDF p. 12]] %%q: I can surface the reading attribute on the map%%).

The overview-detail interface is ubiquitous because it supports one essential need: iteratively browsing many items to find interesting ones, then diving into specific ones ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=12&selection=1030,0,1050,8|R12 PDF p. 12]] %%q: The overview detail interface is a ubiquitous pattern because it supports%%).

The next step is a specification module: data as an array of JSON describing item attributes is connected to a schema and turned into a configuration of which attributes appear in overview and detail, and their composition and spatial layout. This becomes one module of the UI specification ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=12&selection=1222,0,1250,5|R12 PDF p. 12]] %%q: we can uh s consider all the data um with follow the uh an array%%). Other patterns could be modules too, such as the dashboard pattern and messaging (email, Slack, Reddit). The lab also wants a unified specification language for user interfaces, because HCI lacks a precise vocabulary for talking about UI and relies on intuition ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=13&selection=478,0,496,3|R12 PDF p. 13]] %%q: we don't really have a language. To talk about UI.%%).

## Personalization and the long lineage of the idea

Manipulation is good, but better still is when the default generation already meets personal needs. That requires context: what the user has been doing, the problem, and the configuration they set, so later generations are personalized ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=13&selection=806,0,826,2|R12 PDF p. 13]] %%q: context of what the user have been uh trying to do%%).

The talk's answers to its three questions ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=13&selection=976,0,1000,8|R12 PDF p. 13]] %%q: But I think it is very dynamic and very chaotic and very personal%%):

| Question | Answer |
| --- | --- |
| Natural workflow of information activity | Dynamic, chaotic and personal |
| Why the app paradigm fails | Apps are rigid, impersonal, bloated and siloed, and the operating system gives no way to coordinate them |
| What is different with AI | Use AI to generate the information organization, not only content, chat messages or actions on top of existing interfaces, so humans do not have to assemble the organization |

The vision goes back to the start of digital computing ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=13&selection=1238,0,1248,3|R12 PDF p. 13]] %%q: this vision towards generating, malleable, and%%):

| Person | Contribution named |
| --- | --- |
| Lick Leiter | The human brain and computing machine coupled tightly, which requires adapting to individual users |
| Engelbart | A system that augments human intellect should adapt to the individual's characteristics |
| Alan Kay | Personal and dynamic media |
| Jim Holand | Distributed cognition |
| Susan Bodker | Activity theory: look at the overall activity, not individual artifacts like apps |
| David Carger | A decade-long effort on Haystack to create a personal information environment |
| Michelle Badelafont and Wendy Mackay | Information substrates and a world without apps |

Source: ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=13&selection=1276,0,1292,5|R12 PDF p. 13]] %%q: Lick Leiter proposed that you know the human brain%%) and ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=14&selection=354,0,370,8|R12 PDF p. 14]] %%q: you know, have run this decade-long endeavor on haystack%%).

## Audience questions

- **When is an activity successful?** Success is helping the user reach the goal without disorientation, with the needed materials aggregated in the right place. People skip organizing because the payoff is unclear, so AI does the organizing and offers lightweight interaction to change it ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=14&selection=726,0,740,2|R12 PDF p. 14]] %%q: the ultimate success is you are trying to%%). The speaker adds, as an example, that a research grant is one activity that is later picked up and branches into or evolves into another grant ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=14&selection=1206,0,1222,5|R12 PDF p. 14]] %%q: another branch or maybe evolve to become another grant%%).
- **Is a constantly changing interface hard to learn?** Not necessarily. Traditional interfaces are static so learning accumulates, but with personalization, a structure made for one dinner party is reused next time and gradually expanded, so it evolves as something the user crafted ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=15&selection=364,0,386,2|R12 PDF p. 15]] %%q: we reuse the structure, right? And then you can gradually expand it%%).
- **What is the biggest risk?** A personal silo. Everything is generated just for you, so you lose information foraging, which benefits from seeing many different things. The same problem exists with all generated content: you refine the first good-enough output rather than browsing alternatives. One mitigation is keeping peripheral, other interesting information entities in the environment so users can integrate or remove them; the speaker also describes a paper from the previous year that tried to push people to diverge ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=15&selection=742,0,760,4|R12 PDF p. 15]] %%q: the biggest risk is you will have a personal silo%%). An audience member raised a related worry about information disparity: two people may buy the same product without knowing it because their UIs differ, losing the common ground static UIs give ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=15&selection=664,0,684,2|R12 PDF p. 15]] %%q: that doesn't give us that common ground that we used to%%).
- **Will people bother to customize?** The speaker notes the text file may be the most widely used malleable interface, and that people muddle through with whatever is good enough ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=15&selection=1456,0,1474,2|R12 PDF p. 15]] %%q: People are just muddling through whatever they're trying to do%%). A later audience member says this kind of tool needs substantial upfront setup. The speaker agrees it is hard and is curious whether users will change AI-generated interfaces or put up with them, weighing the cost of changing against staying in their work. Power users might change configurations, and good ones could spread to others ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=16&selection=808,0,818,5|R12 PDF p. 16]] %%q: I'm actually really curious about this.%%).
- **What happens to companies?** The speaker does not know. Companies might still serve data but also serve a malleable template with a default configuration; some might give up on UI and plug their data into well-designed UI modules. Designers would then make flexible UI packages that do not assume the context of use ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=17&selection=282,0,300,4|R12 PDF p. 17]] %%q: in the future maybe they will still serve the data%%).
- **How does this compare with networked note-taking tools (Rome, Association, Obsidian, as the transcript prints them)?** The aim is that users need not choose a camp: they can use Notion's block style, occasionally an Obsidian-style graph, and connect data between them. One interviewed writer, a programmer, built custom software to fit his workflow, which is not possible for every user because of the high skill ceiling ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=17&selection=968,0,980,6|R12 PDF p. 17]] %%q: they don't need to choose a camera%%).

## Know for the exam

- [ ] Name the three ways of using AI in information activity (generate content, chatbots, agents) and the limits the talk names for chatbots and agents ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=1&selection=470,0,504,7|R12 PDF p. 1]] %%q: there are three main types, right? One is using these models to generate a specific type of content%%)
- [ ] Explain the steam engine to electric motor analogy and what it implies about computer-use agents ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=2&selection=322,0,334,2|R12 PDF p. 2]] %%q: people simply just bought the largest uh%%)
- [ ] Describe information activity as dynamic, chaotic and personal ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=3&selection=302,0,326,8|R12 PDF p. 3]] %%q: the human information activity is very dynamic. It's actually a very chaotic process.%%)
- [ ] Explain why apps are rigid or bloated, using the Airbnb example and the economic argument ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=4&selection=912,0,930,5|R12 PDF p. 4]] %%q: It is just more economic to abstract the common needs%%)
- [ ] Describe the fragmented workflow problem (data science workers' many categories of applications, tab explosion) and what the Operator test showed ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=6&selection=742,0,756,6|R12 PDF p. 6]] %%q: there is no concrete form of it, right?%%)
- [ ] Define the activity-centered interface paradigm ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=6&selection=924,0,936,9|R12 PDF p. 6]] %%q: the activity-centered interface paradigm or activity-centered computing%%)
- [ ] Trace the pipeline: prompt, activity specification, UI specification, rendered environment, with user manipulation ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=7&selection=354,0,376,3|R12 PDF p. 7]] %%q: the activity specification will guide the system like, okay, what are the%%)
- [ ] Walk through Jelly, including how data types map to UI elements ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=8&selection=1278,0,1300,8|R12 PDF p. 8]] %%q: based on the type of data in the uh in the activity%%)
- [ ] Define a pattern (Alexander) and the overview-detail pattern with its three dimensions: layout, composition, content ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=10&selection=1196,0,1204,11|R12 PDF p. 10]] %%q: We distilled three key dimensions.%%)
- [ ] State why the specification must be both AI-operable and end-user manipulable ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=9&selection=974,0,988,3|R12 PDF p. 9]] %%q: both AI or purple so that AI can%%)
- [ ] Give the speaker's answers to the three framing questions ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=13&selection=976,0,1000,8|R12 PDF p. 13]] %%q: But I think it is very dynamic and very chaotic and very personal%%)
- [ ] Explain the personal-silo risk and a proposed mitigation ([[Stanford Seminar - Generative, Malleable, and Personal User Interfaces (transcript).pdf#page=15&selection=742,0,760,4|R12 PDF p. 15]] %%q: the biggest risk is you will have a personal silo%%)
