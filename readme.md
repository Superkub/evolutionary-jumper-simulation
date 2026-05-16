# Evolutionary Jumper Simulation

A physics-based simulation where virtual agents evolve over 80 generations
to improve their jumping ability using an evolutionary algorithm.

## What it does
Each individual agent has a genome with 4 values:
- Jump angle
- Jump force  
- Body width
- Body height

Each generation, the top 50% of agents are selected as parents, cloned into
offspring, and mutated slightly. Over 80 generations the population visibly
improves at reaching the target.

## What I built
1. Random genome initialization for 20 agents
2. Selection operator — sorts by fitness, keeps top 50%
3. Variation operator — clones parents, fixed population shrinking bug
4. Mutate function — adds random noise to genome, clamped between -1 and 1
5. Full evolutionary loop across 80 generations
6. Matplotlib fitness graph — average and max fitness per generation
7. Color mutation — agents visually change color each generation
8. Debugged 10+ bugs: population shrinking, indentation errors, generation counter showing None, duplicate generation 0

## Demo
- Video 1: First generations (random, uncoordinated jumping)
- Video 2: Last generation (optimized jumping)

## How to run
pip install pygame Box2D matplotlib
python evolution.py

## Course
ML2 — Compulsory Assignment 3, INN University