# Notebook: nb_plata_ventas
# Lakehouse: lh_uraba_supply | Workspace: uraba-supply-dev
# Paso 10 — Bronce ventas_pos → plata_ventas_linea (+ cuarentena)
#
# Pegar cada bloque en una celda PySpark del notebook de Fabric.
# El lakehouse lh_uraba_supply debe estar ADJUNTO al notebook.

# %% Celda 1 — Configuración
from pyspark.sql import functions as F
from pyspark.sql.window import Window

LAKEHOUSE_FILES = "Files/bronce"
PATH_VENTAS = f"{LAKEHOUSE_FILES}/ventas_pos/dt=2025-01-01/"
PATH_PRODUCTO = f"{LAKEHOUSE_FILES}/maestros/product_master.csv"
PATH_TIENDA = f"{LAKEHOUSE_FILES}/maestros/store_master.csv"

print("OK: configuración cargada")

# %% Celda 2 — Leer bronce
df_raw = (
    spark.read.option("header", True)
    .option("inferSchema", True)
    .csv(PATH_VENTAS)
)

print("Filas bronce:", df_raw.count())
df_raw.printSchema()
display(df_raw.limit(5))

# %% Celda 3 — Maestros (referencia DQ)
df_producto = (
    spark.read.option("header", True).option("inferSchema", True).csv(PATH_PRODUCTO)
)
df_tienda = (
    spark.read.option("header", True).option("inferSchema", True).csv(PATH_TIENDA)
)

# %% Celda 4 — Limpieza + flags DQ
df_tipado = (
    df_raw.withColumn("quantity", F.col("quantity").cast("decimal(18,2)"))
    .withColumn("unit_price", F.col("unit_price").cast("decimal(18,2)"))
    .withColumn("discount_amount", F.col("discount_amount").cast("decimal(18,2)"))
    .withColumn("line_id", F.col("line_id").cast("int"))
    .withColumn("sale_ts", F.to_timestamp("sale_ts"))
)

# Dedup: conservar una fila por PK
w = Window.partitionBy("transaction_id", "line_id").orderBy(F.col("sale_ts").desc_nulls_last())
df_ranked = df_tipado.withColumn("_rn", F.row_number().over(w))

df_flags = (
    df_ranked.withColumn("dq_void", F.col("status") == F.lit("void"))
    .withColumn("dq_duplicado", F.col("_rn") > 1)
    .withColumn("dq_qty_invalida", (F.col("quantity").isNull()) | (F.col("quantity") <= 0))
    .withColumn(
        "dq_ts_invalida",
        F.col("sale_ts").isNull(),
    )
)

# Join maestros
df_flags = (
    df_flags.join(
        df_tienda.select(F.col("store_code").alias("store_ok")),
        df_flags.store_code == F.col("store_ok"),
        "left",
    )
    .join(
        df_producto.select(
            F.col("sku_pos").alias("sku_pos_ok"),
            "sku_canonical",
            "product_name",
            "category_l1",
            "category_l2",
        ),
        df_flags.sku == F.col("sku_pos_ok"),
        "left",
    )
    .withColumn("dq_tienda_desconocida", F.col("store_ok").isNull())
    .withColumn("dq_sku_no_mapeable", F.col("sku_pos_ok").isNull())
)

df_flags = df_flags.withColumn(
    "dq_rechazo",
    F.col("dq_void")
    | F.col("dq_duplicado")
    | F.col("dq_qty_invalida")
    | F.col("dq_ts_invalida")
    | F.col("dq_tienda_desconocida")
    | F.col("dq_sku_no_mapeable"),
)

# %% Celda 5 — Separar plata vs cuarentena
df_cuarentena = df_flags.filter(F.col("dq_rechazo")).drop(
    "_rn", "store_ok", "sku_pos_ok"
)
df_plata = (
    df_flags.filter(~F.col("dq_rechazo"))
    .drop(
        "_rn",
        "store_ok",
        "sku_pos_ok",
        "dq_void",
        "dq_duplicado",
        "dq_qty_invalida",
        "dq_ts_invalida",
        "dq_tienda_desconocida",
        "dq_sku_no_mapeable",
        "dq_rechazo",
    )
    .withColumn("load_id", F.lit("plata_ventas_2025-01-01"))
    .withColumn("source_system", F.lit("rur_synthetic_generator"))
    .withColumn("updated_at_utc", F.current_timestamp())
)

n_raw = df_raw.count()
n_plata = df_plata.count()
n_cuarentena = df_cuarentena.count()
print(f"Bronce={n_raw} | Plata={n_plata} | Cuarentena={n_cuarentena}")

# %% Celda 6 — Guardar tablas Delta en el lakehouse
(
    df_plata.write.format("delta")
    .mode("overwrite")
    .option("overwriteSchema", "true")
    .saveAsTable("plata_ventas_linea")
)
(
    df_cuarentena.write.format("delta")
    .mode("overwrite")
    .option("overwriteSchema", "true")
    .saveAsTable("plata_cuarentena_ventas")
)

print("Tablas creadas: plata_ventas_linea, plata_cuarentena_ventas")
display(df_plata.limit(10))
