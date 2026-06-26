class CustomEvent:
    """Represents a custom event with a name and data payload."""
    def __init__(self, name: str, data: dict = None):
        self.name = name
        self.data = data or {}

class EventDispatcher:
    """Manages event subscriptions and triggers them when fired."""
    def __init__(self):
        self._listeners = {}

    def subscribe(self, event_name: str, callback):
        if event_name not in self._listeners:
            self._listeners[event_name] = []
        self._listeners[event_name].append(callback)

    def dispatch(self, event: CustomEvent):
        if event.name in self._listeners:
            for callback in self._listeners[event.name]:
                callback(event)

# --- Example Usage ---
if __name__ == "__main__":
    dispatcher = EventDispatcher()

    # Define an event handler function
    def on_user_signup(event: CustomEvent):
        print(f"Event Triggered: {event.name}")
        print(f"Welcome, {event.data.get('username')}!")

    # Subscribe the function to a custom event
    dispatcher.subscribe("USER_SIGNUP", on_user_signup)

    # Fire or test the custom event
    new_user_event = CustomEvent("USER_SIGNUP", {"username": "Alice"})
    dispatcher.dispatch(new_user_event)

    def add_custom_event(event_name, event_date):
        """Prints the details of a custom event."""
        print(f"--- New Event Created ---")
        print(f"Event: {event_name}")
        print(f"Date: {event_date}")

    # Test the custom event
    if __name__ == "__main__":
        add_custom_event("Python 3.10 Workshop", "October 15, 2026")
