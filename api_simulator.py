"""
api_simulator.py
A simulated API interaction script used for testing RESTful service logic.

This mock API client simulates fetching, posting, and updating data
from a hypothetical web service. It includes error handling and fake latency
to mimic real-world network conditions.
"""

import json
import random
import time
import logging

logging.basicConfig(level=logging.DEBUG, format="%(asctime)s [%(levelname)s] %(message)s")

class MockAPIClient:
    """A mock API client that simulates RESTful operations."""

    def __init__(self, base_url):
        self.base_url = base_url
        self.fake_database = {
            1: {"id": 1, "name": "Alice", "role": "Engineer"},
            2: {"id": 2, "name": "Bob", "role": "Designer"},
            3: {"id": 3, "name": "Charlie", "role": "Manager"},
        }

    def _simulate_network_delay(self):
        """Adds random delay to simulate network latency."""
        delay = random.uniform(0.2, 1.2)
        logging.debug("Simulating network delay of %.2f seconds", delay)
        time.sleep(delay)

    def get_user(self, user_id):
        """Simulates a GET request to fetch user data."""
        self._simulate_network_delay()
        user = self.fake_database.get(user_id)
        if not user:
            logging.warning("User with ID %d not found.", user_id)
            return {"error": "User not found"}
        logging.info("Fetched user data for ID %d", user_id)
        return user

    def post_user(self, user_data):
        """Simulates a POST request to add a new user."""
        self._simulate_network_delay()
        if not user_data.get("name") or not user_data.get("role"):
            logging.error("Invalid user data: %s", user_data)
            return {"error": "Missing required fields"}

        new_id = max(self.fake_database.keys()) + 1
        user_data["id"] = new_id
        self.fake_database[new_id] = user_data
        logging.info("Created new user with ID %d", new_id)
        return user_data

    def update_user(self, user_id, updates):
        """Simulates a PUT request to update existing user data."""
        self._simulate_network_delay()
        user = self.fake_database.get(user_id)
        if not user:
            logging.error("Cannot update. User with ID %d not found.", user_id)
            return {"error": "User not found"}

        user.update(updates)
        logging.info("Updated user %d: %s", user_id, updates)
        return user

    def export_to_json(self, filepath):
        """Exports fake database to a JSON file."""
        try:
            with open(filepath, "w", encoding="utf-8") as f:
                json.dump(self.fake_database, f, indent=4)
            logging.info("Exported data to %s", filepath)
        except Exception as e:
            logging.error("Error exporting data: %s", e)

if __name__ == "__main__":
    client = MockAPIClient("https://mockapi.local")
    print(client.get_user(1))
    print(client.post_user({"name": "Diana", "role": "Analyst"}))
    print(client.update_user(2, {"role": "Lead Designer"}))
    client.export_to_json("mock_data.json")
