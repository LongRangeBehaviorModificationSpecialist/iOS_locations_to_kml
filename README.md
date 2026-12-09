## Introduction

- This script parses location data from supported databases present in the iOS file system and formats the data into a KML file.

### Syntax

---

```cmd
python.exe .\make_kml.py --source [SOURCE] --dest [DESTINATION] [--make_csv|None] --db_type [DATABASE_OPTION] --start_time "YYYY-MM-DD HHMMSS" --end_time "YYYY-MM-DD HHMMSS" --tz_code "[TIMEZONE]"
```

### Script Help

---

- Create a .kml file by reading the location records from the database specified by the user.

- The `--source` argument is the file path to the database file.

- The `--dest` argument is the directory in which you would like the results file(s) written.

  - Enclose the `--source` and `--dest` file paths in double quotes if there are spaces in the path.

- For the `--make_csv` argument, add it if you want a CSV file created containing the data returned from the query; omit if not.

- For the `--db_type` argument, use the corresponding number for the database you want to examine:

  - `1` = **Cache.sqlite** (Location History, Table: `ZRTCLLOCATIONMO`),
  - `2` = **cache_encryptedB.db** (WiFi locations, Table: `WifiLocation`),
  - `3` = **cache_encryptedB.db** (LTE locations, Table: `LteCellLocation`),
  - `4` = **Cloud-V2.sqlite** (Significant Locations, Table: `ZRTADDRESSMO`),
  - `5` = **Local.sqlite** (Significant Location Visits, Table: `ZRTLEARNEDLOCATIONOFINTERESTVISITMO`),
  - `6` = **Local.sqlite** (Vehicle Locations, Table: `ZRTVEHICLEEVENTHISTORYMO`), or
  - `7` = **healthdb_secure.sqlite** (Health Workout Locations, Table: `location_series_data`)

- The `--start_time` and `--end_time` values are given as a *string*.  Enter the time using `YYYY-MM-DD HHMMSS` format (e.g., `"2026-02-02 130000"`).  Enter the hours using 24-hour format.

- For the `--tz_code` argument, use the values listed below to indicate the time zone of the `--start_time` and `--end_time` values.  Use double quotes around the values (e.g., `--tz_code "ET"`):

  - `ET`  = America/New_York
  - `CT`  = America/Chicago
  - `MT`  = America/Denver
  - `AZ`  = America/Phoenix
  - `PT`  = America/Los_Angeles
  - `AKT` = America/Anchorage
  - `HT`  = Pacific/Honolulu
  - `UTC` = UTC Time Zone (+00:00)

#### To-Do

---

- Add error handling for all functions.
