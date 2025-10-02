# Жадная черепашка: максимум монет с (1,1) до (X,Y), шаги только вправо/вниз.


def max_coins(grid):
    if not grid:
        return 0
    Y, X = len(grid), len(grid[0])
    dp = [0] * (X + 1)  # dp[j] — лучший суммарный сбор до текущей позиции
    for i in range(1, Y + 1):
        for j in range(1, X + 1):
            dp[j] = grid[i - 1][j - 1] + max(dp[j], dp[j - 1])  # сверху/слева
    return dp[X]


def main():
    grid = [
        [19, 8, 3, 12, 5],
        [0, 7, 16, 1, 14],
        [15, 18, 4, 17, 2],
        [3, 11, 6, 20, 13],
        [10, 2, 0, 15, 9],
    ]

    print(max_coins(grid))


if __name__ == "__main__":
    main()
