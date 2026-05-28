# Bayesian Networks
A Bayesian Network (BN) is a probabilistic graphical model that represents a set of variables and their conditional dependencies via a Directed Acyclic Graph (DAG). They are the standard representation for reasoning under uncertainty.

The system must:
- Model uncertainty using probability theory
- Represent conditional independence mathematically
- Answer probabilistic queries (Inference)
- Update beliefs given new evidence

## This Document contains the following
1. [Problem Representation Layer](#problem-representation-layer)
2. [Modeling and Inference Tools](#modeling-and-inference-tools)
3. [Implementation Pipeline](#implementation-pipeline)
4. [Example: The Alarm Network](#example-the-alarm-network)

---

## Problem Representation Layer
In this layer, it defines how the real world problem is mathematically structured.  
It contains:
- Nodes (Random Variables): Can be discrete (e.g, True/False) or continuous
- Edges (Dependencies): A directed arrow from Node A to Node B indicates that A directly influences B.
- Conditional Probability Tables (CPTs): Every node has a CPT quantifying the effect of the parents on the node, represented as P(Node | Parents)

## Modeling and Inference Tools
It provides the computational engines to build the graph and calculate posterior probabilities.  
Popular tools include:
- pgmpy: A pure Python library for probabilistic graphical models. Highly programmatic and excellent for exact/approximate inference.
- Netica: A robust commercial software with a GUI for drawing networks and compiling them into highly optimized junction trees.
- GeNIe / SMILE: Developed by the University of Pittsburgh, offering a strong graphical interface for decision-theoretic models.
- PyMC: Focuses more on probabilistic programming and Markov Chain Monte Carlo (MCMC) simulations for complex, continuous Bayesian models.

## Implementation Pipeline
The machine has to go through specific phases to answer a probabilistic query.  
The flow:
```
Define Structure (DAG) -> Define Parameters (CPTs) -> Compile/Build Model -> Insert Evidence -> Inference Engine -> Posterior Probabilities
```
Inference can be exact (e.g, Variable Elimination, Junction Tree algorithm) or approximate (e.g., Gibbs Sampling, Particle Filtering) depending on the network's complexity.

---

## Example: The Alarm Network
Scenario: You have a burglar alarm installed at home. It is fairly reliable at detecting a burglary, but also occasionally responds to minor earthquakes. You have two neighbors, John and Mary, who have promised to call you at work when they hear the alarm. John always calls when he hears the alarm, but sometimes confuses the telephone ringing with the alarm and calls then, too. Mary likes loud music and sometimes misses the alarm.  
A probabilistic graphical model used to reason under uncertainty. It models how independent root causes (Burglary, Earthquake) trigger an intermediate event (Alarm), which in turn prompts observable effects (Neighbors calling).

## This Architecture contains the following
1. [Causal Structure Layer](#causal-structure-layer)
2. [Probability Distribution Layer](#probability-distribution-layer)
3. [Inference Flow Layer](#inference-flow-layer)

---

## Causal Structure Layer
Defines the Directed Acyclic Graph (DAG) representing the causal flow:
Burglary & Earthquake (Roots) -> Alarm (Mechanism) -> JohnCalls & MaryCalls (Effects).

## Probability Distribution Layer
Assigns mathematical weights (Conditional Probability Tables) to the graph:
- Priors: Burglary and Earthquake have a very low baseline probability.
- Conditionals: The Alarm strongly depends on the roots. John is reliable but occasionally mistakes the phone for the alarm. Mary is less reliable and often misses the alarm.

## Inference Flow Layer
Propagates probabilities when new evidence is introduced:
- Diagnostic Reasoning: Observing JohnCalls increases the probability of the Alarm, which increases the probability of a Burglary.
- Explaining: If an Earthquake is simultaneously observed, it explains the alarm, causing the probability of a Burglary to drop back down.