# Random Joke Generator

A simple joke generator that fetches random jokes from an external API.

## Features

- 🎭 Fetches random jokes from [JokeAPI](https://jokeapi.dev)
- 💻 Available in both JavaScript and Python
- 🎯 Filter by joke category (general, programming, knock-knock, etc.)
- 🚀 Easy to use and integrate

## Available Categories

- `Any` - Random jokes from all categories
- `General` - General humor
- `Programming` - Programming-related jokes
- `Knock-Knock` - Knock-knock jokes

## Usage

### JavaScript Version

**Requirements:**
- Node.js installed

**Run:**
```bash
node joke-generator.js
```

**Use as a module:**
```javascript
const { getRandomJoke } = require('./joke-generator');

getRandomJoke('Programming').then(joke => {
  console.log(joke);
}).catch(error => {
  console.error(error);
});
```

### Python Version

**Requirements:**
- Python 3.x
- `requests` library: `pip install requests`

**Run:**
```bash
python joke-generator-python.py
```

**Use in a script:**
```python
from joke_generator import get_random_joke

try:
    joke = get_random_joke('Programming')
    print(joke)
except Exception as error:
    print(f'Error: {error}')
```

## API Information

This project uses the **JokeAPI** (v2):
- **Base URL:** `https://v2.jokeapi.dev`
- **Documentation:** https://jokeapi.dev
- **License:** Open source and free to use

## Example Output

```
🎭 Random Joke Generator

Fetching a random joke...

😄 Why don't scientists trust atoms? Because they make up everything!

Fetching a programming joke...

💻 How many programmers does it take to change a light bulb? None, that's a hardware problem.

Fetching a knock-knock joke...

🚪 Knock knock. Who's there? Interrupting cow. Interrupting cow who? MOOOOO!
```

## Error Handling

Both versions include error handling for:
- Network failures
- Invalid API responses
- Timeout issues
- Invalid categories

## License

This project is open source and available for use.
