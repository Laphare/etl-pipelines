import duckdb

result = duckdb.sql("""
    SELECT country_code,
           AVG(value) AS avg_population,
           COUNT(*) AS Total_Records,
           MIN(year) AS min_year,
           MAX(year) AS max_year

    FROM 'data/processed/population_data.parquet'
    GROUP BY country_code
    ORDER BY country_code
""").df()
print(result)