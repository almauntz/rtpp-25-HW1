from utils import load_data
from analysis_a import *
from analysis_b import *


def main():
    """
    Glavna funkcija programa.
    Učitava dataset i pokreće analize oba studenta.
    """

    data = load_data("data/dataset.csv")

    # Rezultati analiza Studenta A
    result_a1 = analyze_question_a1(data)

    # Rezultati analiza Studenta B
    result_b1 = analyze_question_b1(data)

    print("Rezultat analize A1:", result_a1)
    print("Rezultat analize B1:", result_b1)


if __name__ == "__main__":
    main()