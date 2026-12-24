# Linux-Based Python Project for Calculating Average Soil Moisture Levels Using ESP32 Sensor Data

Reads soil moisture readings (CSV) collected from an ESP32 sensor, ignores invalid values and calculates the average.

## Run
    bash scripts/install.sh
    bash scripts/run.sh
    python3 tests/test_main.py

## Project Structure

```
.
├── .gitignore
├── README.md
├── config
│   └── settings.conf
├── data
│   ├── input
│   │   └── soil_moisture.csv
│   └── processed
├── docs
│   └── project_tree.txt
├── logs
│   └── execution.log
├── results
│   ├── output
│   │   └── average.txt
│   └── reports
├── scripts
│   ├── install.sh
│   └── run.sh
├── src
│   ├── main.py
│   └── modules
└── tests
    └── test_main.py

14 directories, 11 files
```
