import jumper_world
import random
import math
import matplotlib.pyplot as plt


def clamp(num, min_value, max_value):
    # Helper function to keep a value between min_value and max_value
    return max(min_value, min(num, max_value))

class EvolutionaryAlgorithm:
    @staticmethod
    def selection_operator(population):
        population.sort(key=lambda ind: ind.fitness, reverse=True)
        return population[:len(population)//2]

    @staticmethod
    def variation_operator(population):
        offspring = []
        while len(offspring) < 20:
            for parent in population:
                offspring.append(parent.clone())
                if len(offspring) == 20:
                    break
        return offspring
    
class Individual:
    """
    This class encapsulates the variables associated with an Individual.
    """
    def __init__(self):
        """
        An individual contains a genome, a color parameter (rgb) and a fitness value
        The values of the genome are: 
        1. The angle at which the individual will jump 
        2. The force with which the individual jumps
        3. The width of the individual
        4. The height of the individual
        The values in the genome should be kept within a range of -1 to 1. 
        You can use the clamp function defined above to help you keep values within this range
        """
        # The genome defined as a 4 element list
        self.genome = [random.uniform(0.05, 0.2), random.uniform(0.5, 1), random.uniform(0, 1), random.uniform(0, 1)]

        # Random colors will give a visual indication of the population changing
        self.rgb = [random.uniform(0,255),random.uniform(0,255),random.uniform(0,255)]

        # Fitness is the perfomance metric, we call it fitness as an analogy to natural evolution
        self.fitness = -10000

        # Check if the genome is the correct length
        if len(self.genome) != 4:
            raise Exception("Ensure the genome contains 4 elements")
    
    def clone(self):
        """
        This function makes a "deep copy" of the individual. 
        Make sure to use this function when creating offspring
        """
        clone = Individual()
        for i in range(len(self.genome)):
            clone.genome[i] = self.genome[i]
        for i in range(len(self.rgb)):
            clone.rgb[i] = self.rgb[i]
        return clone

    def mutate(self):
        for i in range(len(self.genome)):
            self.genome[i] += random.uniform(-0.1, 0.1)
            self.genome[i] = clamp(self.genome[i], -1,1)
        for i in range(len(self.rgb)):
            self.rgb[i] = clamp(self.rgb[i] + random.uniform (-20, 20), 0, 255)


if __name__ == "__main__":
    game = jumper_world.Game()
    population = [Individual() for _ in range(20)]

    game.evaluate(population, generation=0)

    avg_fitness = []
    max_fitness = []

    for generation in range(1, 80):
        parents = EvolutionaryAlgorithm.selection_operator(population)
        offspring = EvolutionaryAlgorithm.variation_operator(parents)
        
        for individual in offspring:
            individual.mutate()
        
        game.evaluate(offspring, generation=generation)
        
        population = offspring

        avg_fitness.append(sum(ind.fitness for ind in population) / len(population))
        max_fitness.append(max(ind.fitness for ind in population))

plt.plot(avg_fitness, label="Average Fitness")
plt.plot(max_fitness, label="Max Fitness")
plt.xlabel("Generation")
plt.ylabel("Fitness")
plt.legend()
plt.show()
