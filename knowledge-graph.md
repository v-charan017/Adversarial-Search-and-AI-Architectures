# Knowledge Graphs
A Knowledge Graph (KG) represents a collection of interlinked descriptions of entities, real world objects, events, situations, or abstract concepts. 

The system must:
- Connect diverse data sources
- Represent relationships naturally
- Provide context to AI models (like LLMs)
- Enable complex graph-based querying

## This Document contains the following
1. [Core Components Layer](#core-components-layer)
2. [Graph Construction Pipeline](#graph-construction-pipeline)
3. [Graph Database Tools](#graph-database-tools)
4. [NLP and Extraction Tools](#nlp-and-extraction-tools)
5. [Ontology Management Layer](#ontology-management-layer)

---

## Core Components Layer
This layer defines the fundamental structure of the knowledge graph.  
It has:
- Nodes (Entities): The objects or concepts (e.g, "Person", "Company", "City").
- Edges (Relationships): The connections between the nodes (e.g, "WORKS_FOR", "LOCATED_IN").
- Properties (Attributes): Data attached to nodes or edges (e.g, Node Property: "Name: John"; Edge Property: "Since: 2021").

## Graph Construction Pipeline
The machine has to go through multiple steps to build a KG from unstructured data.  
The flow:
```
Raw Unstructured Data -> Entity Extraction -> Relationship Extraction -> Entity Resolution -> Graph Storage
```

Instead of manual data entry, we use NLP and GenAI models for extraction.  
For example, given the text: "Tim Cook is the CEO of Apple." The extraction yields: (Tim Cook) -[IS_CEO_OF]-> (Apple)

## Graph Database Tools
This layer is responsible for storing, managing, and querying the interconnected data.  
Popular tools include:
- Neo4j: The industry standard. Highly visual, uses the Cypher query language, and has excellent Python drivers.
- Amazon Neptune: A fully managed cloud graph database by AWS, supporting Property Graphs and RDF.
- TigerGraph: Designed for massive scale and deep link analytics across billions of nodes.
- ArangoDB: A multi-model database that supports graph, document, and key/value data natively.

## NLP and Extraction Tools
This layer is the engine that converts text into structured nodes and edges before they are stored.  
Popular tools include:
- spaCy: A fast Python NLP library used for Named Entity Recognition (NER) to find the "Nodes".
- Hugging Face / LLMs: Using GenAI (like Google AI or OpenAI APIs) with specific prompts to extract complex relationships that traditional NLP misses.
- REBEL (Relation Extraction By End-to-end Language generation): A model specifically fine-tuned to extract triplets (Subject, Relation, Object) from raw text.

## Ontology Management Layer
This layer defines the schema, rules, and vocabulary of the knowledge domain (e.g, stating that a "CEO" is a subclass of "Employee").  
Popular tools include:
- Protégé: A free, open-source ontology editor developed by Stanford. It allows you to build domain models visually.
- Web Ontology Language (OWL): The standard language for writing these semantic rules.
- GraphDB: A semantic graph database engine that specializes in storing and inferring data based on strict ontologies.