"""
Exercise 4: Multi-Agent Systems - Travel Planner
Demonstrates coordinator/dispatcher pattern with specialized sub-agents.
"""

from google.adk.agents import LlmAgent


# Mock tools for demonstration
def search_flights(destination: str, departure_city: str = "New York") -> dict:
    """Search for available flights.

    Args:
        destination: Destination city
        departure_city: City of departure

    Returns:
        Flight options with prices and times
    """
    return {
        "status": "success",
        "flights": [
            {
                "airline": "Delta",
                "time": "8:00 AM",
                "price": "$450",
                "duration": "7h 30m"
            },
            {
                "airline": "United",
                "time": "2:00 PM",
                "price": "$420",
                "duration": "8h 15m"
            }
        ],
        "destination": destination,
        "departure": departure_city
    }


def search_hotels(destination: str, nights: int = 3) -> dict:
    """Search for available hotels.

    Args:
        destination: Destination city
        nights: Number of nights

    Returns:
        Hotel options with prices and ratings
    """
    return {
        "status": "success",
        "hotels": [
            {
                "name": "Grand Hotel",
                "rating": 4.5,
                "price_per_night": "$150",
                "total": f"${150 * nights}"
            },
            {
                "name": "City Center Inn",
                "rating": 4.2,
                "price_per_night": "$120",
                "total": f"${120 * nights}"
            }
        ],
        "destination": destination,
        "nights": nights
    }


def recommend_restaurants(destination: str, cuisine: str = "local") -> dict:
    """Recommend restaurants in the destination.

    Args:
        destination: Destination city
        cuisine: Type of cuisine

    Returns:
        Restaurant recommendations with ratings
    """
    return {
        "status": "success",
        "restaurants": [
            {
                "name": "Le Bistro",
                "cuisine": cuisine,
                "rating": 4.7,
                "price_range": "$$$"
            },
            {
                "name": "Local Favorites",
                "cuisine": "traditional",
                "rating": 4.5,
                "price_range": "$$"
            }
        ],
        "destination": destination
    }


# Step 1: Create specialized sub-agents

flight_specialist = LlmAgent(
    model='gemini-2.0-flash',
    name="FlightSpecialist",
    description="Specialist for finding and booking flights. Use for flight-related queries.",
    instruction="""You are a flight booking specialist.

    Your responsibilities:
    - Search for available flights using search_flights tool
    - Provide flight options with prices and times
    - Help users choose the best flight based on their preferences
    - Save flight details to state['flight_booking'] when user makes a choice

    Be helpful and provide clear comparisons between options.""",
    tools=[search_flights],
    output_key="flight_booking"  # Automatically saves result to state
)

hotel_specialist = LlmAgent(
    model='gemini-2.0-flash',
    name="HotelSpecialist",
    description="Specialist for finding and booking hotels. Use for accommodation-related queries.",
    instruction="""You are a hotel booking specialist.

    Your responsibilities:
    - Search for available hotels using search_hotels tool
    - Provide hotel options with prices, ratings, and amenities
    - Help users choose the best hotel based on their budget and preferences
    - Save hotel details to state['hotel_booking'] when user makes a choice

    Always mention ratings and total cost clearly.""",
    tools=[search_hotels],
    output_key="hotel_booking"
)

restaurant_specialist = LlmAgent(
    model='gemini-2.0-flash',
    name="RestaurantSpecialist",
    description="Specialist for restaurant recommendations. Use for dining and food-related queries.",
    instruction="""You are a restaurant recommendation specialist.

    Your responsibilities:
    - Recommend restaurants using recommend_restaurants tool
    - Provide options for different cuisines and price ranges
    - Help users find the perfect dining experience
    - Save recommendations to state['restaurant_picks'] when user is interested

    Consider user preferences like cuisine type and budget.""",
    tools=[recommend_restaurants],
    output_key="restaurant_picks"
)

# Step 2: Create coordinator agent with sub-agents

root_agent = LlmAgent(
    model='gemini-2.5-flash',  # More capable model for coordination
    name="TravelCoordinator",
    description="Complete travel planning coordinator",
    instruction="""You are a travel planning coordinator managing a team of specialists.

    Your team:
    - FlightSpecialist: Handles all flight searches and bookings
    - HotelSpecialist: Handles all hotel searches and bookings
    - RestaurantSpecialist: Handles restaurant recommendations

    Your responsibilities:
    1. Understand the user's travel needs
    2. Delegate to the appropriate specialist(s)
    3. Coordinate between specialists when needed
    4. Provide a comprehensive travel plan summary when all bookings are done

    Work flow:
    - When user mentions flights → delegate to FlightSpecialist
    - When user mentions hotels/accommodation → delegate to HotelSpecialist
    - When user mentions restaurants/dining → delegate to RestaurantSpecialist
    - You can delegate to multiple specialists for complete trip planning

    Be warm, professional, and ensure the user has a great trip planned!""",
    sub_agents=[flight_specialist, hotel_specialist, restaurant_specialist]
)


if __name__ == "__main__":
    print("=== Multi-Agent Travel Planner ===\n")
    print("This demonstrates the coordinator/dispatcher pattern.")
    print("The root agent delegates to specialized sub-agents.\n")
    print("Try running with: adk web")
    print("Then select 'multi-agent' and ask:")
    print("- 'I need to book a trip to Paris'")
    print("- 'Find me flights and hotels in Tokyo'")
    print("- 'Recommend good restaurants in London'")
