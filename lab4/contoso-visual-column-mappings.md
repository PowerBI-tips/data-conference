# Contoso visual column mappings

Which fields go in which visual role for the Contoso 1M model in `lab3/model/`. Every name below was checked against the TMDL in `lab3/model/Contoso 1M.SemanticModel/definition/tables/`. Names are case sensitive. Two table names contain a space: `currency exchange` and `order rows`.

This file is not a skill. It is a reference you point the agent at, next to the Skills for Fabric `powerbi-report-cli` skill. The Microsoft skill knows the PBIR format, the visual roles, validation, and Desktop reload. This file knows the Contoso model: which names are real, which columns look useful but are not, and what the numbers should be.

Measures come from the `Sales Measures` table that Lab 3 adds. If `Sales Measures` is missing, stop. Do not invent measures in a visual, and do not fall back to summing raw columns.

## Measures (Sales Measures)

| Measure | Format | Use it for |
| --- | --- | --- |
| `Sales Amount` | #,0.00 | The main number. Y axis, card, table value. |
| `Total Cost` | #,0.00 | Next to Sales Amount in a table. Not on its own card. |
| `Margin` | #,0.00 | Card, table value. |
| `Margin %` | 0.00% | Card, table value, tooltip. Do not put it on the same axis as Sales Amount. |
| `Orders` | #,0 | Card, table value. Total with no filter is 93,470. |
| `Customers` | #,0 | Card, table value. |
| `Sales YoY` | #,0.00 | Only if Lab 3 created it. Table value or tooltip. Check that it exists first. |

## Visual roles

PBIR role names come from the visual type. These are the roles for the visuals in this lab. The `powerbi-report-cli` skill can confirm them with `powerbi-report-author catalog describe <visualType>`.

| Visual | `visualType` | Role | What goes in it |
| --- | --- | --- | --- |
| Title | `textbox` | none | Plain text in `objects.general.paragraphs`. No fields. |
| KPI cards | `cardVisual` | `Data` | Up to 4 measures: Sales Amount, Margin, Margin %, Orders. |
| Year slicer | `slicer` | `Values` | `date[Year]`. One column only. |
| Sales by category | `clusteredBarChart` | `Category` | `product[CategoryName]` (8 values) |
| | | `Y` | `Sales Amount` |
| Sales over time | `lineChart` | `Category` | `date[Date]` |
| | | `Y` | `Sales Amount` |
| Sales by store country | `clusteredColumnChart` | `Category` | `store[CountryName]` (9 values, one of them is Online) |
| | | `Y` | `Sales Amount` |
| Top products | `tableEx` | `Values` | `product[Brand]` or `product[ProductName]`, then Sales Amount, Margin %, Orders |

## Good category columns

| Column | Distinct values | Note |
| --- | --- | --- |
| `product[CategoryName]` | 8 | Best first category. Audio, Computers, Home Appliances, and so on. |
| `product[Brand]` | 11 | Good for a bar chart or a table. |
| `product[SubCategoryName]` | 32 | Too many for a bar chart on a small page. Use in a table, or drill from CategoryName. |
| `store[CountryName]` | 9 | Includes `Online`, which is not a country. Call it out in the title or tooltip. |
| `customer[Continent]` | 3 | Australia, North America, Europe. Good for a slicer or a legend. |
| `customer[CountryFull]` | 8 | Full country names. `customer[Country]` is the two-letter code. |
| `sales[CurrencyCode]` | 5 | USD, GBP, EUR, CAD, AUD. |
| `date[Year]` | 11 | 2016 through 2026. Sales stop on 2025-12-31, so 2026 is empty. |
| `date[Date]` | 4,018 | Use on a line chart axis. |

## Columns to avoid in visuals

| Column | Why |
| --- | --- |
| Any column ending in `Key` | Keys. Lab 3 hides them. They are not labels. |
| `date[YearMonth]`, `date[YearMonthShort]` | Typed as date in Power Query, but the CSV holds text such as `January 2016`. Refresh can show errors. |
| `date[Month]`, `date[MonthShort]`, `date[DayofWeek]` | No sort-by column is set in this model, so they sort alphabetically (April, August, December). Use `date[Date]` or `date[Year]` instead. |
| `date[YearQuarter]` | Values look like `Q1-2016`. They sort by quarter before year. |
| `sales[Quantity]`, `sales[NetPrice]`, `sales[UnitPrice]`, `sales[UnitCost]`, `sales[ExchangeRate]` | Raw line values. Use the measures. A summed `ExchangeRate` is not a rate. |
| `LocalDateTable_*`, `DateTableTemplate_*` | Hidden auto date tables. Never reference them by name. |
| `orders`, `order rows` | There is no relationship from `sales` to `orders`. Mixing `orders` columns with `Sales Measures` gives wrong numbers. |
| `currency exchange` | Rates by date and currency pair. Not for this report. |

## Field reference shapes

A measure in a projection:

```json
{
  "field": {
    "Measure": {
      "Expression": { "SourceRef": { "Entity": "Sales Measures" } },
      "Property": "Sales Amount"
    }
  },
  "queryRef": "Sales Measures.Sales Amount",
  "nativeQueryRef": "Sales Amount"
}
```

A column in a projection:

```json
{
  "field": {
    "Column": {
      "Expression": { "SourceRef": { "Entity": "product" } },
      "Property": "CategoryName"
    }
  },
  "queryRef": "product.CategoryName",
  "nativeQueryRef": "CategoryName",
  "active": true
}
```

`Entity` is the table name exactly as in TMDL, with the space where there is one, and no quotes. `Property` is the column or measure name. `queryRef` is `Entity.Property`.

## Numbers to check

From the CSV files in `lab3/data/`, with no filter:

- Orders: 93,470
- Sales Amount: about 223.6 million
- Top category by Sales Amount: Computers, about 96.1 million. Last: Games and Toys.
- Sales dates: 2016-05-18 through 2025-12-31
