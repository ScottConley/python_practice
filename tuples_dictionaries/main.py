"""Practice working with tuples and dictionaries"""

# We'll use this later for a third example
from collections import Counter, defaultdict

# Prompt: Imagine you have a list of incoming network events
# They're represented as (endpoint, status_code) tuples

events = [
    ("/api/login", 200),
    ("/api/data", 500),
    ("/api/login", 200),
    ("/api/upload", 403),
    ("/api/data", 200),
    ("/api/data", 500),
    ("/api/login", 401),
]

# Write a python script that loops through events
# It should build a dictionary called error_counts
# The dictionary counts only failed requests
# Any status code >=400 per endpoint


def event_loop(events):
    error_counts = {}

    # Here, let's be very specific on what python is
    # logically going to do

    # Remember, you can upack tuples into
    # two separate variables like this
    for endpoint, status_code in events:
        if status_code >= 400:
            if endpoint not in error_counts:
                error_counts[endpoint] = 1
            else:
                error_counts[endpoint] += 1

    return error_counts


# Now, let's do the same thing in half the lines using
# python idioms that seem like "black magic" at first


def cooler_event_loop(events):
    error_counts = {}

    # And here, let's do the tricky
    # "black magic" programming way
    for endpoint, status_code in events:
        if status_code >= 400:
            error_counts[endpoint] = error_counts.get(endpoint, 0) + 1

    return error_counts


def counter_event_loop(events):
    # In this one, let's use the counter function
    # from the standard python library

    error_counts = Counter(
        endpoint for endpoint, status_code in events if status_code >= 400
    )

    return error_counts


def defaultdict_event_loop(events):
    # In this function, we'll use the default dictionary
    # from the standard python library

    error_counts = defaultdict(int)

    for endpoint, status_code in events:
        if status_code >= 400:
            error_counts[endpoint] += 1

    return error_counts


def main():

    print("Here are the error counts: ")
    error_counts = event_loop(events)
    print(f"{error_counts}\n")

    print("Here's a cooler way to get it: ")
    error_counts = cooler_event_loop(events)
    print(f"{error_counts}\n")

    print("Here are the error counts using the python standard-library Counter: ")
    error_counts = counter_event_loop(events)
    print(f"{error_counts}\n")

    print("Here are the error counts using the python standard-library defaultdict: ")
    error_counts = defaultdict_event_loop(events)
    print(error_counts)


if __name__ == "__main__":
    main()
