import random

#game board
board = [" "] * 9
# to reset the board
def reset_board():
     return [" " for  i in range(9)]


# to make a move if the position is empty
def make_move(board, position, player):

        if board[position] == " ":

            board[position] = player

            return True

        return False

#check if there is a winner
def check_winner(board):

        winning_positions = [

        (0, 1, 2),

        (3, 4, 5),

        (6, 7, 8),

        (0, 3, 6),

        (1, 4, 7),

        (2, 5, 8),

        (0, 4, 8),

        (2, 4, 6) ]

        for (a, b, c) in winning_positions:

            if board[a] == board[b] == board[c] != " ":

               return board[a] 
        return None
# to check if the game is a draw if there are no empty cells and no winner
def check_draw(board):

       no_winner = check_winner(board) is None

       full = " " not in board

       return full and no_winner
     
# to switch player
def switch_player(player):

    return "O" if player == "X" else "X"

def display(board):

    print("\n")

    print(board[0], "|", board[1], "|", board[2])

    print("---------")

    print(board[3], "|", board[4], "|", board[5])

    print("---------")

    print(board[6], "|", board[7], "|", board[8])

# to generate a population of chromosomes that represented from a list of positions 0-8 in random order
def generate_population(pop_size):
    population = []
    
    for _ in range(pop_size):
        chromosome = list(range(9))
        random.shuffle(chromosome)

        population.append(chromosome)
    
    return population
# to make the player chose the move depending on the gene of the chromosome
def choose_move(chromosome, board):
    for pos in chromosome:
        if board[pos] == " ":
            return pos
    return None

# to simulate a game between two chromosomes 
def playing(player,ch1,ch2):
    board=reset_board()
    while True:
        if player=="X":
            pos= choose_move(ch1, board)
            if pos is None:    # to end the function if there are no more positions
                return "Draw"
            make_move(board, pos, player)
            if (check_winner(board)=="X"):
                return "X"
        else:
            pos = choose_move(ch2, board)
            if pos is None:    # to end the function if there are no more positions
                return "Draw"
            make_move(board, pos, player)
            if (check_winner(board)=="O"):
                return "O"
        player = switch_player(player)


# to calculate fitness of a chromosome against the population 
def fitness(test_ch,pop):
    score_O = 0
    
    for ch in pop:

        if ch == test_ch:#to avoid playing against itself
            continue
        result = playing("O", ch, test_ch)
        if result == "O":
            score_O += 3
        elif result == "Draw":
            score_O += 1

    return test_ch,{"O": score_O }


# Selection Function based on tournament selection
def tournament_selection(pop, fitness_scores, k=3):
    selected_indices = []
    pop_size = len(pop)
       
    for _ in range(pop_size):  
        tournament_indices = random.sample(range(pop_size), k)  # sample k unique indices
        tournament_scores = {} # to store scores of tournament participants
        for i in tournament_indices:
            tournament_scores[i] = fitness_scores[i]['O']
        winner_index = max(tournament_scores, key=tournament_scores.get) #use dictionary for we need both index and score
        selected_indices += [winner_index]  # append the winning chromosome to the selection list
    return selected_indices # indices easier for crossover and mutation

# Crossover Function by Single-Point Crossover with repair
def crossover(parent1, parent2):
    cut_point = random.randint(1, 7)  # crossover point between 1 and 7 -> to ensure at least one gene from each parent
    # Child1
    child1_genes = parent1[:cut_point]  
    for gene in parent2:
        if gene not in child1_genes: # repair to avoid duplicates
            child1_genes += [gene]
    # Child2
    child2_genes = parent2[:cut_point]  
    for gene in parent1:
        if gene not in child2_genes: # repair to avoid duplicates
            child2_genes += [gene] 

    return child1_genes, child2_genes

# Mutation Function to prevent local optimum
def mutate(ch, mutation_rate=0.1):
    for i in range(len(ch)):
        if random.random() < mutation_rate: # 10% chance to mutate each gene
            j = random.randint(0, len(ch) - 1) # random index to swap 
            # Swap genes at position i and j
            ch[i], ch[j] = ch[j], ch[i]
    return ch

# Generation Loop
def run_generation(pop):
    # Fitness Evaluation
    fitness_scores = []
    for ch in pop:
        score = fitness(ch, pop)
        fitness_scores += [score[1]]  # Append only the score from dictionary not key
    
    # Selection
    selected_indices = tournament_selection(pop, fitness_scores, k=3)
    selected = []
    for i in selected_indices:
        selected.append(pop[i])

    # Crossover
    next_generation = []
    for i in range(0, len(selected), 2): 
        parent1 = selected[i] 
        parent2 = selected[i + 1] if i + 1 < len(selected) else selected[0] # to handle odd population size
        child1, child2 = crossover(parent1, parent2) 
        next_generation += [child1, child2] # add children to next generation

    # Mutation
    for i in range(len(next_generation)):
        next_generation[i] = mutate(next_generation[i])
    return next_generation # replacement old generation with new one

#Test the strategy
population_size = 20
num_generations = 10

population = generate_population(population_size)

for gen in range(num_generations):
    population = run_generation(population)
    

fitness_scores = [fitness(ch, population)[1] for ch in population]
best_index = max(range(len(population)), key=lambda i:fitness_scores[i]['O'])
best_chromosome = population[best_index]
print("Best Chromosome:", best_chromosome)
print("Best fitness O=", fitness_scores[best_index]['O'])


# Match
player = "X"
board = reset_board()
while True:
    display(board)
    if player=="X":
        pos = int(input("Choose your place (0->8): "))
        if pos not in range(9) or board[pos] != " ":
            print("Invalid move. Try again.")
            continue
        make_move(board, pos, "X")

    else:
        pos = choose_move(best_chromosome, board)
        if pos is None:  # to end the function if there are no more positions
            print("cannot move, Draw")
            break

        make_move(board,pos,player)

    winner = check_winner(board)
    if winner:
        display(board)
        print(f"The winner {winner}")
        break
    elif check_draw(board):
        display(board)
        print("Draw")
        break
    player = switch_player(player)