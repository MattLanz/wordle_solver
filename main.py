import enum
import argparse
from random import choice
from enum import Enum
from loguru import logger
from dataclasses import dataclass, field

filepath = "dict.csv"

class CharStates(Enum):
    GREEN = "correct"
    YELLOW = "present"
    BLACK = "excluded"

@dataclass
class WordleSolver:
    path: str 
    scores: bool = True
    words: dict = field(init=False)

    # def __init__(self, filepath):
    #     self.path = filepath

    def __post_init__(self):
        self.words = self.read_words_from_path()
        logger.info("Read {} words from csv".format(len(self.words)))


    def read_words_from_path(self):
        with open(self.path, "r", encoding="utf-8") as file:
            WORDS = []
            for i,line in enumerate(file):
                if i == 0:
                    pass            
                word = line.split(",")[0].strip()
                if len(word) == 5 and word[0].islower():
                    WORDS.append(word)

        return WORDS


    @staticmethod
    def calculate_word_score(word, letters):
        score = sum([letters[char][i] for i, char in enumerate(word)])
        return score

    @staticmethod
    def pick_highest_score(words_with_scores) -> str:
        word = max(words_with_scores, key=words_with_scores.get)
        return word
    
    def get_scores(self) -> dict:
        words = self.words
        letters = {}
        for word in words:
            for i, char in enumerate(word):
                if char in letters.keys():
                    letters[char][i] += 1
                else: 
                    letters.update({char: [0 for x in range(5)]})
                    letters[char][i] += 1


        words_with_scores = {
            word: self.calculate_word_score(word, letters)
            for word in words
        }
        return words_with_scores

    @staticmethod
    def compare_strings(word, target):
        results = {i: (char, CharStates.BLACK) for i, char in enumerate(word)}
        for index, char in enumerate(word):
            if char in target:
                results[index] = (char, CharStates.YELLOW)
                if char == target[index]:
                    results[index] = (char, CharStates.GREEN)
        return results


    @staticmethod
    def update_mask(results, word):
        mask = []
        for key, (char, state) in results.items():
            if state == CharStates.YELLOW:
                mask.append(char in word and char != word[key])
            if state == CharStates.GREEN:
                mask.append(word[key] == char)
        return mask
    
    def reduce_subset(self, words, results):
        new_words = {
            word: words[word] 
            for word in list(filter(lambda x: all(self.update_mask(results=results, word=x)), list(words.keys())))
        }  
        return new_words
    

    def main(self, target_word):
        found = False
        iterations = 0
        
        subset = self.get_scores()
        while not found:
            iterations = iterations+1
            

            if self.scores:
                word = self.pick_highest_score(subset)
            else: 
                word = choice(list(subset.keys()))

            if word == target_word:
                # print("Found correct word in {} iterations".format(iterations))
                found = True
            logger.info("Starting iteration {}, picked word: {}".format(iterations, word))
            results = self.compare_strings(word, target_word)
            del(subset[word]) 
            subset = self.reduce_subset(subset, results)
        return iterations, word
    
if __name__ == "__main__":
    # Set up command line argument parsing
    parser = argparse.ArgumentParser(description="Wordle Solver - Choose between scoring or random mode")
    parser.add_argument(
        "--mode", 
        choices=["scores", "random"], 
        default="scores",
        help="Choose the solving mode: 'scores' for scoring-based selection or 'random' for random selection (default: scores)"
    )
    
    args = parser.parse_args()
    
    # Determine scores parameter based on CLI argument
    use_scores = args.mode == "scores"
    
    # Initialize the WordleSolver with the path to the dictionary file
    solver = WordleSolver(filepath, scores=use_scores)
    
    # Define the target word to be guessed
    target_word = input("Enter the target word (5 letters): ").strip().lower()
    
    # Validate the target word
    if len(target_word) != 5 or not target_word.islower():
        print("Please enter a valid 5-letter word in lowercase.")
    else:
        # Run the solver
        if solver.scores:
            print("Using scoring to pick words.")
            iterations, found_word = solver.main(target_word)
            print(f"Found the word '{found_word}' in {iterations} iterations.")
            
        else:
            print("Picking words randomly.")
            res = []
            while len(res) < 100:
                iterations, found_word = solver.main(target_word)
                res.append(iterations)

            avg_iterations = sum(res) / len(res)
            print(f"Found the word '{found_word}' in average {avg_iterations} iterations.")
