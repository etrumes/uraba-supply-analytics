#!/usr/bin/env python3
"""
Generador reproducible de datos sintéticos — Urabá Supply Analytics.
Contratos: docs/04-data-sources-and-contracts.md
Política: docs/13-policy-synthetic-data-and-authenticity.md
"""

from __future__ import annotations

import argparse
import csv
import json
import random
import uuid
from collections.abc import Iterable
from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

GENERATOR_VERSION = "1.0.0"
DATA_AUTHENTICITY_CLASS = "synthetic"
SOURCE_SYSTEM = "rur_synthetic_generator"
COT_OFFSET = "-05:00"

STORES: list[dict[str, str | int | float]] = [
    {
        "store_code": "URA-APA-01",
        "store_name": "Punto Apartadó Centro",
        "municipality": "Apartadó",
        "region": "Urabá",
        "sales_area_m2": "420",
    },
    {
        "store_code": "URA-TUR-01",
        "store_name": "Punto Turbo Principal",
        "municipality": "Turbo",
        "region": "Urabá",
        "sales_area_m2": "380",
    },
    {
        "store_code": "URA-CAR-01",
        "store_name": "Punto Carepa",
        "municipality": "Carepa",
        "region": "Urabá",
        "sales_area_m2": "310",
    },
    {
        "store_code": "URA-CHI-01",
        "store_name": "Punto Chigorodó",
        "municipality": "Chigorodó",
        "region": "Urabá",
        "sales_area_m2": "295",
    },
    {
        "store_code": "URA-MUT-01",
        "store_name": "Punto Mutatá",
        "municipality": "Mutatá",
        "region": "Urabá",
        "sales_area_m2": "260",
    },
    {
        "store_code": "URA-NEC-01",
        "store_name": "Punto Necoclí",
        "municipality": "Necoclí",
        "region": "Urabá",
        "sales_area_m2": "340",
    },
    {
        "store_code": "URA-SPU-01",
        "store_name": "Punto San Pedro de Urabá",
        "municipality": "San Pedro de Urabá",
        "region": "Urabá",
        "sales_area_m2": "220",
    },
    {
        "store_code": "URA-ARB-01",
        "store_name": "Punto Arboletes",
        "municipality": "Arboletes",
        "region": "Urabá",
        "sales_area_m2": "210",
    },
]

CATEGORIES: list[tuple[str, str]] = [
    ("abarrotes", "granos"),
    ("abarrotes", "lacteos"),
    ("bebidas", "gaseosas"),
    ("bebidas", "jugos"),
    ("aseo", "personal"),
    ("aseo", "hogar"),
    ("fruver", "frutas"),
    ("fruver", "verduras"),
    ("snacks", "dulces"),
    ("snacks", "salados"),
]

SUPPLIERS = [f"PROV-{i:03d}" for i in range(1, 16)]


def money(value: float) -> str:
    return str(Decimal(value).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def iso_ts(d: date, hour: int, minute: int, second: int) -> str:
    return (
        f"{d.isoformat()}T{hour:02d}:{minute:02d}:{second:02d}{COT_OFFSET}"
    )


@dataclass(frozen=True)
class Product:
    sku_canonical: str
    sku_pos: str
    product_name: str
    category_l1: str
    category_l2: str
    uom: str
    base_price: float


def build_products(rng: random.Random, count: int) -> list[Product]:
    products: list[Product] = []
    for i in range(1, count + 1):
        cat_l1, cat_l2 = rng.choice(CATEGORIES)
        uom = rng.choice(["UN", "UN", "UN", "KG", "LT"])
        base = rng.uniform(1500, 45000)
        canonical = f"SKU-{i:05d}"
        pos_variant = canonical if rng.random() > 0.08 else f"POS{i:05d}"
        products.append(
            Product(
                sku_canonical=canonical,
                sku_pos=pos_variant,
                product_name=f"Producto demo {cat_l1} {i}",
                category_l1=cat_l1,
                category_l2=cat_l2,
                uom=uom,
                base_price=base,
            )
        )
    return products


def write_csv(path: Path, fieldnames: list[str], rows: Iterable[dict]) -> int:
    path.parent.mkdir(parents=True, exist_ok=True)
    count = 0
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for row in rows:
            writer.writerow(row)
            count += 1
    return count


def write_metadata(path: Path, payload: dict) -> None:
    meta_path = path.with_suffix(path.suffix + ".meta.json")
    meta_path.write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )


def seasonality_multiplier(d: date) -> float:
    # Puentes y fines de semana ligeramente más altos (demo)
    mult = 1.0
    if d.weekday() >= 5:
        mult += 0.12
    if d.month in (11, 12):
        mult += 0.08
    if d.month == 6:
        mult += 0.05
    return mult


def generate_pos_day(
    rng: random.Random,
    d: date,
    stores: list[dict],
    products: list[Product],
    target_lines: int,
) -> list[dict]:
    rows: list[dict] = []
    mult = seasonality_multiplier(d)
    lines = int(target_lines * mult)
    for _ in range(lines):
        store = rng.choice(stores)
        product = rng.choice(products)
        txn = str(uuid.UUID(int=rng.getrandbits(128)))
        line_id = 1
        qty = rng.randint(1, 5)
        unit_price = product.base_price * rng.uniform(0.95, 1.15)
        discount = money(0) if rng.random() > 0.2 else money(unit_price * 0.05)
        hour = rng.randint(7, 21)
        minute = rng.randint(0, 59)
        second = rng.randint(0, 59)
        status = "completed" if rng.random() > 0.02 else "void"
        rows.append(
            {
                "transaction_id": txn,
                "line_id": line_id,
                "store_code": store["store_code"],
                "sku": product.sku_pos,
                "sale_ts": iso_ts(d, hour, minute, second),
                "quantity": money(float(qty)),
                "unit_price": money(unit_price),
                "discount_amount": discount,
                "status": status,
            }
        )
    return rows


def inject_pos_anomalies(rng: random.Random, rows: list[dict]) -> list[dict]:
    if not rows:
        return rows
    dup_count = max(1, int(len(rows) * 0.02))
    for _ in range(dup_count):
        rows.append(dict(rng.choice(rows)))
    if rows:
        neg_targets = max(1, int(len(rows) * 0.005))
        indices = rng.sample(range(len(rows)), k=min(neg_targets, len(rows)))
        for idx in indices:
            row = dict(rows[idx])
            row["quantity"] = money(-abs(float(row["quantity"])))
            rows[idx] = row
    return rows


def generate_inventory_day(
    rng: random.Random,
    d: date,
    stores: list[dict],
    products: list[Product],
) -> list[dict]:
    rows: list[dict] = []
    for store in stores:
        for product in products:
            qty = rng.randint(0, 120)
            location = rng.choice(["floor", "backroom"])
            rows.append(
                {
                    "snapshot_date": d.isoformat(),
                    "store_code": store["store_code"],
                    "sku": product.sku_pos,
                    "qty_on_hand": money(float(qty)),
                    "location_type": location,
                }
            )
    return rows


def inject_inventory_anomalies(rng: random.Random, rows: list[dict]) -> list[dict]:
    if not rows:
        return rows
    neg_count = max(1, int(len(rows) * 0.01))
    indices = rng.sample(range(len(rows)), k=min(neg_count, len(rows)))
    for idx in indices:
        row = dict(rows[idx])
        row["qty_on_hand"] = money(-rng.uniform(1, 15))
        rows[idx] = row
    return rows


def generate_po_batch(
    rng: random.Random,
    d: date,
    stores: list[dict],
    products: list[Product],
    batch_size: int,
) -> list[dict]:
    rows: list[dict] = []
    for _ in range(batch_size):
        po_id = f"PO-{d.strftime('%Y%m%d')}-{rng.randint(1000, 9999)}"
        line_id = 1
        product = rng.choice(products)
        store = rng.choice(stores)
        delivery = d + timedelta(days=rng.randint(2, 14))
        status = rng.choices(
            ["open", "received", "cancelled"],
            weights=[0.55, 0.35, 0.10],
            k=1,
        )[0]
        rows.append(
            {
                "po_id": po_id,
                "po_line_id": line_id,
                "supplier_id": rng.choice(SUPPLIERS),
                "sku": product.sku_pos,
                "store_code": store["store_code"],
                "order_qty": money(float(rng.randint(10, 200))),
                "expected_delivery_date": delivery.isoformat(),
                "status": status,
            }
        )
    return rows


def write_masters(out_dir: Path, products: list[Product]) -> None:
    masters = out_dir / "maestros"
    store_fields = [
        "store_code",
        "store_name",
        "municipality",
        "region",
        "sales_area_m2",
    ]
    write_csv(masters / "store_master.csv", store_fields, STORES)

    product_rows = [
        {
            "sku_canonical": p.sku_canonical,
            "sku_pos": p.sku_pos,
            "product_name": p.product_name,
            "category_l1": p.category_l1,
            "category_l2": p.category_l2,
            "uom": p.uom,
            "is_active": "true",
        }
        for p in products
    ]
    product_fields = [
        "sku_canonical",
        "sku_pos",
        "product_name",
        "category_l1",
        "category_l2",
        "uom",
        "is_active",
    ]
    write_csv(masters / "product_master.csv", product_fields, product_rows)


def run(args: argparse.Namespace) -> dict:
    rng = random.Random(args.seed)
    products = build_products(rng, args.sku_count)
    start = date.fromisoformat(args.start_date)
    out_root = Path(args.output_dir)
    extracted_at = datetime.now(timezone.utc).replace(microsecond=0).isoformat()

    pos_fields = [
        "transaction_id",
        "line_id",
        "store_code",
        "sku",
        "sale_ts",
        "quantity",
        "unit_price",
        "discount_amount",
        "status",
    ]
    inv_fields = [
        "snapshot_date",
        "store_code",
        "sku",
        "qty_on_hand",
        "location_type",
    ]
    po_fields = [
        "po_id",
        "po_line_id",
        "supplier_id",
        "sku",
        "store_code",
        "order_qty",
        "expected_delivery_date",
        "status",
    ]

    summary = {
        "generator_version": GENERATOR_VERSION,
        "seed": args.seed,
        "days": args.days,
        "start_date": args.start_date,
        "files": [],
    }

    write_masters(out_root, products)

    for offset in range(args.days):
        d = start + timedelta(days=offset)
        dt_folder = f"dt={d.isoformat()}"

        pos_rows = generate_pos_day(
            rng, d, STORES, products, args.pos_lines_per_day
        )
        if args.inject_anomalies:
            pos_rows = inject_pos_anomalies(rng, pos_rows)
        pos_path = (
            out_root
            / "bronce"
            / "ventas_pos"
            / dt_folder
            / f"ventas_pos_{d.isoformat()}.csv"
        )
        pos_count = write_csv(pos_path, pos_fields, pos_rows)
        meta = {
            "data_authenticity_class": DATA_AUTHENTICITY_CLASS,
            "is_demonstration_only": True,
            "source_system": SOURCE_SYSTEM,
            "generator_version": GENERATOR_VERSION,
            "seed": args.seed,
            "extracted_at_utc": extracted_at,
            "row_count": pos_count,
        }
        write_metadata(pos_path, meta)
        summary["files"].append(str(pos_path.relative_to(out_root)))

        inv_rows = generate_inventory_day(rng, d, STORES, products)
        if args.inject_anomalies:
            inv_rows = inject_inventory_anomalies(rng, inv_rows)
        inv_path = (
            out_root
            / "bronce"
            / "inventario_diario"
            / dt_folder
            / f"inventario_diario_{d.isoformat()}.csv"
        )
        inv_count = write_csv(inv_path, inv_fields, inv_rows)
        write_metadata(inv_path, {**meta, "row_count": inv_count})
        summary["files"].append(str(inv_path.relative_to(out_root)))

        po_rows = generate_po_batch(
            rng, d, STORES, products, args.po_lines_per_day
        )
        po_path = (
            out_root
            / "bronce"
            / "ordenes_compra"
            / dt_folder
            / f"ordenes_compra_{d.isoformat()}.csv"
        )
        po_count = write_csv(po_path, po_fields, po_rows)
        write_metadata(po_path, {**meta, "row_count": po_count})
        summary["files"].append(str(po_path.relative_to(out_root)))

    manifest_path = out_root / "manifest_generacion.json"
    manifest_path.write_text(
        json.dumps(summary, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    return summary


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Genera CSV sintéticos para Urabá Supply Analytics (bronce)."
    )
    parser.add_argument("--seed", type=int, default=42, help="Semilla RNG")
    parser.add_argument(
        "--days",
        type=int,
        default=90,
        help="Días de historia a generar",
    )
    parser.add_argument(
        "--start-date",
        default="2025-01-01",
        help="Fecha inicial (YYYY-MM-DD)",
    )
    parser.add_argument(
        "--sku-count",
        type=int,
        default=250,
        help="SKUs activos (reduce filas inventario vs doc 04)",
    )
    parser.add_argument(
        "--pos-lines-per-day",
        type=int,
        default=3000,
        help="Líneas POS objetivo por día",
    )
    parser.add_argument(
        "--po-lines-per-day",
        type=int,
        default=40,
        help="Líneas OC por día",
    )
    parser.add_argument(
        "--output-dir",
        default=str(
            Path(__file__).resolve().parent / "output"
        ),
        help="Directorio de salida",
    )
    parser.add_argument(
        "--no-inject-anomalies",
        action="store_true",
        help="Desactiva duplicados y cantidades negativas de prueba DQ",
    )
    args = parser.parse_args()
    args.inject_anomalies = not args.no_inject_anomalies
    return args


def main() -> None:
    args = parse_args()
    summary = run(args)
    print(
        f"OK: {len(summary['files'])} archivos en {args.output_dir} "
        f"(semilla={args.seed}, días={args.days})"
    )


if __name__ == "__main__":
    main()