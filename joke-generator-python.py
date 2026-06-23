"""
Random Joke Generator (Python version)
Uses the JokeAPI (https://jokeapi.dev) to fetch random jokes
"""

import requests
import sys

def get_random_joke(category='Any'):
    """
    Fetches a random joke from the JokeAPI
    
    Args:
        category (str): Optional category filter (general, knock-knock, programming, etc.)
    
    Returns:
        str: The joke text
    """
    url = f'https://v2.jokeapi.dev/joke/{category}?type=single'
    
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        
        data = response.json()
        
        if data.get('error'):
            raise Exception(data.get('message', 'Failed to fetch joke'))
        
        return data.get('joke', 'No joke available')
    
    except requests.exceptions.RequestException as error:
        raise Exception(f'API request failed: {error}')


def main():
    """Main function to display random jokes"""
    print('🎭 Random Joke Generator\n')
    
    try:
        # Fetch a general joke
        print('Fetching a random joke...\n')
        joke = get_random_joke('Any')
        print(f'😄 {joke}\n')
        
        # Fetch a programming joke
        print('Fetching a programming joke...\n')
        prog_joke = get_random_joke('Programming')
        print(f'💻 {prog_joke}\n')
        
        # Fetch a knock-knock joke
        print('Fetching a knock-knock joke...\n')
        knock_joke = get_random_joke('Knock-Knock')
        print(f'🚪 {knock_joke}\n')
    
    except Exception as error:
        print(f'Error: {error}', file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
