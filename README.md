# Adversarial Algorithms And Architectures
I have made a detaled documentation of how adversarial search algorithms work and made different detailed architectures. Please find them below.

## Contents
1. [Adversarial Search](#adversarial-search)
2. [AI-Based Travel Planner](#ai-based-travel-planner)
3. [Knowledge Graphs](#knowledge-graphs)
4. [Bayesian Networks](#bayesian-networks)

---

## Adversarial Search
Explanation is in [Adversarial Search File](adversarial_search.md)

It explores game playing algorithms where an AI computes the optimal move against an opponent (You are the MAX player). All implementations use Tic Tac Toe as the base game environment and are tested using Json configuration.
Implemented:
- Minimax Search
- Alpha-Beta Pruning
- Heuristic Alpha-Beta Search
- Monte-Carlo Tree Search (MCTS)

## AI Based Travel Planner
Explanation is in [AI Travel Planner File](ai-based-travel-planner.md)

This is a high level system architecture designed to integrate existing domain knowledge bases (like Wine and Tourist Ontologies) with specific user preferences to compile a day by day itinerary. 

The core flow:
```
User Preferences + Ontology Data -> Filtering Algorithm -> GenAI Model -> Ranked Recommendations
```

## Knowledge Graphs
Explanation is in [Knowledge Graph File](knowledge-graph.md)

This section explores how to represent real world entities and their relationships. Instead of traditional tables, it focuses on building a network of interconnected nodes (Entities) and edges (Relationships) to provide accurate context for AI models.

## Bayesian Networks
Explanation is in [Bayesian Networks File](bayesian-networks.md)

This focuses on probabilistic graphical models used to reason under uncertainty. It uses a Directed Acyclic Graph (DAG) to map causal relationships and conditional dependencies, demonstrating how inference flows using the classic Alarm Network scenario.