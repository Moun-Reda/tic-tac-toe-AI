# tic-tac-toe-AI
# Tic-Tac-Toe AI Using Genetic Algorithm

This project implements an intelligent Tic-Tac-Toe player using a Genetic Algorithm (GA) in Python.  
The AI learns optimal playing strategies by evolving a population of chromosomes that represent move priorities.

The project was developed as a team project, where each member contributed to different components of the system.

---

## Project Overview

The goal of this project is to train an AI agent that can play Tic-Tac-Toe efficiently by:

- Representing strategies as chromosomes
- Evaluating their performance through simulated games
- Applying genetic operations (selection, crossover, mutation)
- Evolving better strategies over multiple generations

At the end of training, the best chromosome is used to play against a human player.

---

## How It Works

### Chromosome Representation

Each chromosome is a permutation of numbers from 0 to 8, representing board positions in priority order.

Example:

[4, 0, 2, 8, 6, 1, 3, 5, 7]

The AI tries positions in this order and selects the first available move.

---

### Genetic Algorithm Process

1. Population Initialization  
2. Fitness Evaluation  
3. Tournament Selection  
4. Crossover with Repair  
5. Mutation  
6. Generation Replacement  
7. Evolution Over Multiple Generations  

---

## Main Features

- Genetic Algorithm based learning  
- Tournament selection  
- Single-point crossover with repair  
- Mutation to avoid local optimum  
- Game simulation engine  
- Human vs AI mode  
- Console-based interface  

---

## Technologies Used

- Python 3  
- Random module  
- Artificial Intelligence concepts  
- Evolutionary Algorithms  

---

## How to Run

### 1. Clone the Repository

git clone https://github.com/your-username/tic-tac-toe-ga.git  
cd tic-tac-toe-ga  

### 2. Run the Program

python main.py  

(Replace main.py with your file name if different)

---

## How to Play

- You play as X  
- The AI plays as O  
- Choose a position from 0 to 8  

Board positions:

0 | 1 | 2  
---------  
3 | 4 | 5  
---------  
6 | 7 | 8  

Enter a number when prompted.

---

## Team Work & Contributions

This project was developed collaboratively as a team.

### My Contribution

I was responsible for implementing the core evaluation and simulation logic of the AI, including:

- Move selection strategy  
- Game simulation between chromosomes  
- Fitness evaluation system  

These components determine how the AI selects moves and how strong each strategy is during training.

---
