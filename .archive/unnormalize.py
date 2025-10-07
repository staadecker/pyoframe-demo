import polars as pl

df = pl.read_csv("foods_unnormalized.csv")

df = df.with_columns(
    [
        (pl.col(col) * pl.col("1939 price (cents)") / 100).round(5)
        for col in df.columns[3:]
    ]
)
df.write_csv("foods.csv")
