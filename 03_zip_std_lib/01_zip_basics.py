"""Zip Basics

The goal of this exercise is to map two sample lists together
The first try will be with explicit programming logic
The second try will be with the more "pythonic" method of doing things
"""


def run_explicit(models: list[str], accuracies: list[float]) -> None:
    # DONE: 1. Print each model along with it's accuracy formated as a percentage
    # IE. LogisticRegression: 82.0%
    for i, model in enumerate(models):
        print(f"{model}: {accuracies[i] * 100}%")

    # DONE: 2. Build a dictionary mapping each model to it's accuracy score
    model_dict = {}

    for i, model in enumerate(models):
        model_dict[model] = accuracies[i]

    print(model_dict)

    # DONE: 3. Find the best performing model name and it's score
    print(max(model_dict.items(), key=lambda model: model[1]))


def run_pythonic(models: list[str], accuracies: list[float]) -> None:

    # Use zip to work with multiple lists at once!
    for model, accuracy in zip(models, accuracies):
        print(f"{model}: {accuracy * 100}%")

    # More use of zip to keep code concise
    model_dict = dict(zip(models, accuracies))
    print(model_dict)

    # max() Will return a tuple, so we can unpack the tuple like this:
    best_model, best_score = max(model_dict.items(), key=lambda model: model[1])
    print(f"The best model is: {best_model} with {best_score * 100}%")


def main():
    models = ["LogisticRegression", "RandomForest", "XGBoost", "NeuralNet"]
    accuracies = [0.82, 0.89, 0.91, 0.87]

    print("<-----Explicit----->")
    run_explicit(models, accuracies)
    print("<-----Pythonic----->")
    run_pythonic(models, accuracies)


if __name__ == "__main__":
    main()
