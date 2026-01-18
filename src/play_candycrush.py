import argparse
import csv
from board import Board
from game import play_one_game

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--games", type=int, default=100)
    parser.add_argument("--rows", type=int, default=11)
    parser.add_argument("--cols", type=int, default=11)
    parser.add_argument("--target", type=int, default=10000)
    parser.add_argument("--out", type=str, default="results/summary.csv")
    args = parser.parse_args()

    with open(args.out, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
            "game_id",
            "points",
            "swaps",
            "total_cascades",
            "reached_target",
            "stopping_reason",
            "moves_to_10000"
        ])

        for gid in range(args.games):
            board = Board(args.rows, args.cols)

            points, swaps, cascades, reached, reason, moves_to_10000 = \
                play_one_game(board, args.target)

            writer.writerow([
                gid,
                points,
                swaps,
                cascades,
                reached,
                reason,
                "" if moves_to_10000 is None else moves_to_10000
            ])

            print(f"Game {gid}: points={points}, swaps={swaps}, reason={reason}")

if __name__ == "__main__":
    main()
