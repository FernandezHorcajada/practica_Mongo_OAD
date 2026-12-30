import pandas as pd

INPUT_CSV = "datos poblacion.csv"
OUTPUT_CSV = "poblacion_larga.csv"

# 1. Leer saltando las 3 filas iniciales de metadatos (la 4.ª queda como cabecera)
df = pd.read_csv(INPUT_CSV, skiprows=3, encoding="utf-8-sig")

# 2. Normalizar nombres de columnas por si vienen con espacios o tildes
df.columns = [c.strip() for c in df.columns]

# 3. Detectar columnas de años (p. ej. "1960", "1961", ..., "2025")
year_cols = [c for c in df.columns if c.isdigit()]

# 4. Pasar de formato ancho (años en columnas) a formato largo (filas)
df_long = df.melt(
    id_vars=["Country Name", "Country Code"],
    value_vars=year_cols,
    var_name="Year",
    value_name="Population",
)

# 5. Limpiar nulos y tipar Year y Population como enteros
df_long["Year"] = pd.to_numeric(df_long["Year"], errors="coerce")
df_long["Population"] = pd.to_numeric(df_long["Population"], errors="coerce")
df_long = df_long.dropna(subset=["Country Code", "Year", "Population"]).copy()

df_long["Year"] = df_long["Year"].astype(int)
df_long["Population"] = df_long["Population"].astype("int64")

# 6. Ordenar y exportar
df_long = df_long.sort_values(["Country Code", "Year"]).reset_index(drop=True)
df_long.to_csv(OUTPUT_CSV, index=False)

print(f"Listo: {len(df_long)} filas guardadas en {OUTPUT_CSV}")
