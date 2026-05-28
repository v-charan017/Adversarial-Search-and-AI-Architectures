# AI-Based Travel Planner Architecture

The system must:
- Capture user preferences and constraints
- Integrate existing domain knowledge bases (Ontologies)
- Generate highly personalized recommendations
- Assess and optimize trip costs
- Compile a day by day itinerary

## This Architecture contains the following:
- [User Interaction Layer](#user-interaction-layer)
- [Knowledge Integration Layer](#knowledge-integration-layer)
- [Recommendation Engine](#recommendation-engine)
- [Cost Assessment Layer](#cost-assessment-layer)
- [Itinerary Generation Layer](#itinerary-generation-layer)

## User Interaction Layer
This layer handles all user communication and data collection.  
It captures:
- Desired destination or region
- Travel dates and duration
- Budget constraints
- Personal interests (e.g, adventure, history, culinary, wine tasting)
- Dietary restrictions

## Knowledge Integration Layer
The most important layer for reusing existing domain knowledge. Instead of building databases from scratch, this layer connects to established ontologies.  
It integrates:
- Wine Ontology: Maps geographical regions to grape varieties, vineyards and tasting profiles
- Tourist Places Ontology: Categorizes locations by historical significance, opening hours and accessibility
- Food Recommendation: Links local cuisines, popular restaurants, and specific dietary profiles (e.g, vegan, gluten free)

## Recommendation Engine
This layer filters the massive amount of knowledge base data down to what the user actually wants.  
The flow:
```
User Preferences + Ontology Data -> Filtering Algorithm -> GenAI Model -> Ranked Recommendations
```
GenAI is used here to parse complex or ambiguous user requests (e.g, "I want a relaxing trip with good red wine and old castles") and match them against the structured ontology nodes.

## Cost Assessment Layer
This layer ensures the recommendations do not exceed the user's budget.  
It handles:
- Dynamic pricing lookups (flights, hotels)
- Activity cost estimation
- Trade-off calculations (e.g, suggesting a cheaper hotel to afford a premium wine tour)

## Itinerary Generation Layer
This layer takes the final approved recommendations and builds the chronological trip plan.  
It handles:
- Travel time between locations
- Logical grouping of activities (e.g, doing all activities in the North part of the city on Day 1)
- Formatting the final output

---

# Implementation Using GenAI
To make the AI Travel Planner act more natural and act as a personalized agent, we can use an LLM API (like Google AI's API) for the final itinerary presentation.  
Hence the machine pipeline becomes:
```
Structured Itinerary Data -> Prompt Formatter -> GenAI Model -> Conversational Travel Plan
```
The prompt is formatted to sound like a human travel agent:  
"Act as a professional travel agent. Present this itinerary data in a friendly, exciting tone, highlighting why the selected wine tours match their preference for bold reds."