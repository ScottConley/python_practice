"""
03_pathlib_and_itertools.py

Demonstrates file path manipulation and batch iteration using explicit
string/loop logic vs. Python's pathlib and itertools standard libraries.
"""

from pathlib import Path
import itertools


def explicit(raw_filenames: list[str], batches: list[list[int]]) -> None:
    """Filter CSV paths and slice flattened batches using basic strings and loops."""
    print("<-----Explicit----->")
    # DONE: 1. Filter for '.csv' files in raw_filenames, build full paths under
    #          'data/raw', and print the filename (without extension) and full path.
    for filename in raw_filenames:
        if filename[-4:] == ".csv":
            # I use 'stem' here because that's
            # the terminology that pathlib uses
            stem = "data/raw/" + filename[:-4]
            print(stem)
    # DONE: 2. Flatten batches into a single list using nested loops, then
    #          slice and print the first 4 sample IDs.
    flat_batches = []
    for batch in batches:
        for ele in batch:
            flat_batches.append(ele)

    # Remember that you don't need the trailing
    # colon unless you're specifying a custom step
    # for the slice! IE for [0:-1:] you don't need the last colon!
    print(flat_batches[:4])

    # A slightly more optimized way of the above flat_batches loop
    flat_batches_extend = []
    for batch in batches:
        flat_batches_extend.extend(batch)

    print(f"Batch list made with extend: {flat_batches_extend}")

    # Just for fun: let's demonstrate that you can do NESTED list comprehension
    flat_batches = [ele for batch in batches for ele in batch]
    print(f"Batch list made with list comprehension: {flat_batches}")


def pythonic(raw_filenames: list[str], batches: list[list[int]]) -> None:
    """Refactor using pathlib.Path, itertools.chain(), and itertools.islice()."""
    print("<-----Pythonic----->")
    # DONE: Refactor steps 1 and 2 here

    # Let's set our base directory using Path
    base_dir = Path("data/raw")

    # Path allows us to append files/directories to the path
    # using the "/" operator
    for filename in raw_filenames:
        full_path = base_dir / filename

        # Since we're using Path, we can now give it a suffix to look for
        if full_path.suffix == ".csv":
            # The "stem" is simply the filename without the suffix (IE ".csv")
            print(f"filename: {full_path.stem}")
            print(f"full path: {full_path}")

    # Now we can flatten the batches using itertools
    chained = itertools.chain.from_iterable(batches)

    # Now we can easily grab the first four items from that
    # Convert them to a list, and then print them
    first_four = list(itertools.islice(chained, 4))
    print(f"First four batches: {first_four}")

    # We can also flatten using shorthand like this
    chained = itertools.chain(*batches)
    first_four = list(itertools.islice(chained, 4))
    print(f"Shorthand first four: {first_four}")


def main() -> None:
    raw_filenames = [
        "train_batch_01.csv",
        "train_batch_02.csv",
        "val_batch_01.csv",
        "notes.txt",
        "test_batch_01.csv",
    ]
    batch_a = [101, 102, 103]
    batch_b = [104, 105]
    batch_c = [106, 107, 108]
    batches = [batch_a, batch_b, batch_c]

    explicit(raw_filenames, batches)
    pythonic(raw_filenames, batches)


if __name__ == "__main__":
    main()
