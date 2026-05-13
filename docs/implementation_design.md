# Implementation Design

## Quality scoring

| Dimension | Weight | Calculation |
|-----------|--------|-------------|
| Completeness | 60% | `100 - missing_pct` |
| Uniqueness | 40% | `100 - duplicate_pct` |

## Validation checks

1. **Required columns** — all columns listed under `schema.required_columns` must be present
2. **Column types** — columns listed under `schema.column_types` are verified against the declared type (`integer`, `float`)
3. **Allowed values** — columns listed under `schema.allowed_values` must contain only the declared values

## Transformation rules

| Rule type | Description |
|-----------|-------------|
| `rename_column` | Rename a column from `from` to `to` |
| `drop_column` | Remove a column from the dataset |
| `derive_column` | Concatenate multiple columns with a separator |
| `normalize_column` | Apply `uppercase`, `lowercase`, or `strip` to a string column |
| `cast_type` | Cast a column to `integer`, `float`, or `string` |
