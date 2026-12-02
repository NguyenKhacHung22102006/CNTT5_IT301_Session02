"""Đo tính thích nghi của sorted() và minh họa tính ổn định của Timsort."""
import random
import timeit

SIZE = 200_000
REPEATS = 3


def build_inputs():
    rng = random.Random(42)
    random_values = [rng.randrange(SIZE * 10) for _ in range(SIZE)]
    ascending = sorted(random_values)
    descending = ascending[::-1]

    slightly_disordered = ascending[:]
    positions = rng.sample(range(SIZE), SIZE // 100)
    displaced_values = [slightly_disordered[position] for position in positions]
    rng.shuffle(displaced_values)
    for position, value in zip(positions, displaced_values):
        slightly_disordered[position] = value

    return {
        "Ngẫu nhiên": random_values,
        "Đã xếp": ascending,
        "Xếp ngược": descending,
        "Đã xếp, đảo 1% vị trí": slightly_disordered,
    }


def demonstrate_stability():
    players = [
        ("ShadowFox", 2350),
        ("Bông", 1980),
        ("KiraVN", 2350),
        ("MèoMun", 1520),
    ]
    ranked = sorted(players, key=lambda player: player[1], reverse=True)
    print("\nThứ tự sau khi xếp ổn định theo điểm giảm dần:")
    for name, score in ranked:
        print(f"{name}: {score}")


def main():
    print(f"sorted() với {SIZE:,} số (trung bình {REPEATS} lần, ms):")
    for label, values in build_inputs().items():
        elapsed_ms = timeit.timeit(lambda: sorted(values), number=REPEATS)
        print(f"{label}: {elapsed_ms * 1000 / REPEATS:.2f}")
    demonstrate_stability()


if __name__ == "__main__":
    main()
