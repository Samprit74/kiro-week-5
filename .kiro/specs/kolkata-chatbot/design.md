# Design Document: Kolkata Chatbot

## Overview

A command-line Python chatbot that serves as a friendly local Kolkata guide. The application will use a simple conversation loop to interact with users, providing personalized recommendations for street food and Adda places based on the steering file knowledge base.

## Architecture

The chatbot follows a simple command-line interface pattern:
- **Main Loop**: Handles user input/output and conversation flow
- **Response Engine**: Processes user queries and generates appropriate responses
- **Knowledge Base**: Contains structured information about Kolkata recommendations
- **Persona Handler**: Maintains the Bengali local guide character throughout interactions

## Components and Interfaces

### Main Application (app.py)
- `main()`: Entry point that initializes the chatbot and starts the conversation loop
- `chat_loop()`: Handles continuous user interaction until exit
- `process_user_input(input_text)`: Routes user queries to appropriate handlers

### Response Engine
- `generate_response(user_input)`: Main response generation logic
- `get_street_food_recommendations(query)`: Handles food-related queries
- `get_adda_place_recommendations(query)`: Handles location-related queries
- `get_greeting()`: Returns the initial greeting message

### Knowledge Base
- `STREET_FOOD_DATA`: Dictionary containing food items, locations, and descriptions
- `ADDA_PLACES_DATA`: Dictionary containing places, cultural context, and practical info
- `BENGALI_PHRASES`: Common Bengali terms and their usage contexts

## Data Models

### Food Recommendation
```python
{
    "name": str,           # Food item name
    "description": str,    # Cultural context and taste description
    "locations": [str],    # Famous spots to find this food
    "price_range": str,    # Budget indication
    "best_time": str       # Optimal time to visit
}
```

### Adda Place
```python
{
    "name": str,           # Place name
    "type": str,           # Category (cafe, park, cultural spot)
    "atmosphere": str,     # Description of the vibe
    "transportation": [str], # How to reach
    "best_time": str,      # When to visit
    "cultural_significance": str  # Why it's special
}
```

## Correctness Properties

*A property is a characteristic or behavior that should hold true across all valid executions of a system-essentially, a formal statement about what the system should do. Properties serve as the bridge between human-readable specifications and machine-verifiable correctness guarantees.*

### Property 1: Street food queries return priority items
*For any* user query about street food, the response should contain at least one item from the priority list (Puchka, Kathi Roll, Mishti Doi, Fish preparations, Rosogolla)
**Validates: Requirements 2.1**

### Property 2: Food recommendations include location information
*For any* food recommendation response, it should contain location or spot information where the food can be found
**Validates: Requirements 2.2**

### Property 3: Food recommendations include budget information
*For any* food recommendation, the response should contain price range or budget-related information
**Validates: Requirements 2.4**

### Property 4: Adda queries return key locations
*For any* user query about Adda places, the response should contain at least one location from the key places list
**Validates: Requirements 3.1**

### Property 5: Adda recommendations include cultural context
*For any* Adda place recommendation, the response should contain cultural significance or atmosphere details
**Validates: Requirements 3.2**

### Property 6: Place recommendations include timing information
*For any* place recommendation, the response should mention best times to visit or timing considerations
**Validates: Requirements 3.3**

### Property 7: Location suggestions include transportation details
*For any* location recommendation, the response should contain transportation options or accessibility information
**Validates: Requirements 3.4**

### Property 8: Unclear queries prompt clarification
*For any* ambiguous or unclear user input, the chatbot should respond with a clarification request while maintaining character
**Validates: Requirements 4.3**

### Property 9: Responses contain Bengali terminology
*For any* chatbot response, it should appropriately use Bengali terms like "Dada", "Adda", or "Jhol" when contextually relevant
**Validates: Requirements 4.4**

### Property 10: Application handles input gracefully
*For any* user input (including edge cases), the application should continue running without crashing
**Validates: Requirements 5.4**

## Error Handling

The chatbot should gracefully handle various error conditions:
- Invalid or empty user input
- Unrecognized queries outside the domain
- System interruptions (Ctrl+C for graceful exit)
- Malformed data in the knowledge base

## Testing Strategy

The testing approach combines unit tests for specific behaviors and property-based tests for universal correctness:

**Unit Tests:**
- Verify specific greeting message format and content
- Test individual recommendation functions with known inputs
- Validate application startup and initialization
- Test command-line interface functionality

**Property-Based Tests:**
- Test recommendation quality across various query types
- Verify response format consistency across all interactions
- Test application stability with random user inputs
- Validate Bengali terminology usage across responses

Each property test should run a minimum of 100 iterations to ensure comprehensive coverage through randomization.
