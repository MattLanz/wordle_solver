# Wordle Solver

A Python-based Wordle solver that can find target words using two different strategies: scoring-based selection or random selection.

## Features

- **Two solving modes:**
  - **Scores mode**: Uses letter frequency analysis to pick the most promising words
  - **Random mode**: Randomly selects words and runs multiple iterations to calculate average performance
- **Command-line interface** with configurable solving strategies
- **Performance tracking** with iteration counting
- **Word validation** to ensure proper 5-letter word format

## Requirements

- Python 3.6+
- Required packages:
  - `loguru` (for logging)
  - `dataclasses` (built-in for Python 3.7+)

## Installation

1. Clone or download this repository
2. Install the required dependencies:
   ```bash
   pip install loguru
   ```
3. Ensure you have the `dict.csv` file containing the word dictionary

## Usage

### Basic Usage

Run the solver with default scoring mode:
```bash
python main.py
```

### Command Line Options

- `--mode scores` (default): Use scoring-based word selection
- `--mode random`: Use random word selection with performance averaging

### Examples

**Scoring mode (default):**
```bash
python main.py --mode scores
```

**Random mode:**
```bash
python main.py --mode random
```

**Help:**
```bash
python main.py --help
```

## How It Works

### Scoring Mode
1. Analyzes letter frequency across all possible words
2. Calculates scores for each word based on letter positions
3. Always picks the highest-scoring available word
4. Runs once and reports the number of iterations needed

### Random Mode
1. Randomly selects words from the available pool
2. Runs 100 iterations to calculate average performance
3. Reports the average number of iterations needed

### Algorithm Steps
1. **Initialization**: Load words from `dict.csv` (5-letter words only)
2. **Word Selection**: Choose next word based on selected mode
3. **Comparison**: Compare guessed word with target word
4. **State Analysis**: Determine which letters are:
   - Green (correct position)
   - Yellow (correct letter, wrong position)  
   - Black (not in target word)
5. **Word Pool Reduction**: Filter remaining words based on feedback
6. **Iteration**: Repeat until target word is found

## File Structure

```
wordle_solver/
├── main.py          # Main solver script
├── dict.csv         # Word dictionary (5-letter words)
├── README.md        # This documentation
└── notebook.ipynb   # Jupyter notebook (optional)
```

## Dictionary Format

The `dict.csv` file should contain words in the following format:

```csv
word,definition
apple,A round fruit with red or green skin and crisp flesh.
brave,Ready to face and endure danger or pain; showing courage.
crane,A large, tall machine used for moving heavy objects by suspending them from a projecting arm or beam.
...
```


Only 5-letter lowercase words are processed by the solver.

## Classes and Methods

### WordleSolver Class

**Parameters:**
- `path` (str): Path to the dictionary CSV file
- `scores` (bool): Whether to use scoring mode (True) or random mode (False)

**Key Methods:**
- `main(target_word)`: Main solving logic
- `get_scores()`: Calculate word scores based on letter frequency
- `compare_strings(word, target)`: Compare guessed word with target
- `reduce_subset(words, results)`: Filter words based on feedback

### CharStates Enum
- `GREEN`: Letter in correct position
- `YELLOW`: Letter present but wrong position  
- `BLACK`: Letter not in target word

## Example Output

**Scoring Mode:**
```
Using scoring to pick words.
Starting iteration 1, picked word: arose
Starting iteration 2, picked word: build
Starting iteration 3, picked word: climb
Found the word 'climb' in 3 iterations.
```

**Random Mode:**
```
Picking words randomly.
Starting iteration 1, picked word: house
Starting iteration 2, picked word: plant
Starting iteration 3, picked word: climb
Found the word 'climb' in average 4.2 iterations.
```

## Performance

- **Scoring mode**: Typically finds words in 3-6 iterations
- **Random mode**: Performance varies significantly, provides statistical average over 100 runs

## Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.

## License

This project is open source and available under the MIT License.
