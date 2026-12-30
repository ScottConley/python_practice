"""Statistics Basics

The goal of this exercise is to find mean, median and standard deviation
First try it with explicit programming logic
Second try it the "pythonic" way
"""

import statistics


def explicit(latencies_ms: list[float]) -> None:
    print("<-----Explicit----->")
    # first we should sort the data set
    latencies_ms = sorted(latencies_ms)

    # DONE: Compute and print the mean
    mean = sum(latencies_ms) / len(latencies_ms)
    print(f"The mean latency is: {mean:.2f}")

    # DONE: Compute and print the median (handle both even and odd list lengths)
    if len(latencies_ms) % 2 == 0:
        median = (
            # // is Integer Floor Division - it rounds down to the nearest
            # integer... IE 7/2 = 3.5 -> 3
            latencies_ms[len(latencies_ms) // 2]
            # Have to do MINUS 1 here because index starts at 0!
            # IE if the list is 6 numbers, then the indices are 0, 1, 2, 3, 4, 5
            # meaning the middle indices are 2 and 3
            + latencies_ms[(len(latencies_ms) // 2) - 1]
        ) / 2
    else:
        # More integer floor division here
        median = latencies_ms[len(latencies_ms) // 2]

    print(f"The median is: {median:.2f}")

    # DONE: Compute and print the standard deviation (Use N-1 in the denominator)
    distance_squared_list = []

    for latency in latencies_ms:
        distance_squared_list.append((latency - mean) ** 2)

    variance = sum(distance_squared_list) / (len(latencies_ms) - 1)
    standard_deviation = variance**0.5
    print(
        f"The explicit standard deviation of the latencies is: {standard_deviation:.2f}"
    )

    # However, a better way to do this...
    # Using a generator expression (no square brackets) computes and sums
    # each squared difference on the fly without allocating a whole new list
    # in memory—a big win when datasets grow to millions of records.
    # so you don't need the brackets in [(latency - mean ) ** 2 for...]
    # since you don't have to build a new list!
    variance = sum((latency - mean) ** 2 for latency in latencies_ms) / (
        len(latencies_ms) - 1
    )
    standard_deviation = variance**0.5
    print(
        f"The cleaner standard deviation of the latencies is: {standard_deviation:.2f}"
    )


def pythonic(latencies_ms: list[float]) -> None:
    print("<-----Pythonic----->")
    # DONE: Compute and print the mean
    mean = statistics.mean(latencies_ms)
    print(f"The mean is: {mean:.2f}")

    # DONE: Compute and print the median (handle both even and odd list lengths)
    # Bonus - statistics.median internally sorts the list on it's own
    # so you don't need to sort the list like we did in the explicit function!
    median = statistics.median(latencies_ms)
    print(f"The median is: {median:.2f}")

    # DONE: Compute and print the standard deviation
    standard_deviation = statistics.stdev(latencies_ms)
    print(f"The standard deviation is: {standard_deviation:.2f}")


def main():
    # Play around with this data set by adding or taking away numbers
    # so you can see how the program handles even and odd numbers of data points
    latencies_ms = [42.5, 38.0, 55.2, 41.0, 39.8, 120.4, 40.1]

    explicit(latencies_ms)
    pythonic(latencies_ms)


if __name__ == "__main__":
    main()
