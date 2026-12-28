# Drain-cleaning mechanism

**VIT Chennai · Team project · Testing and validation**

A drain can look clear after a cleaning pass even if the mechanism has only pushed debris farther along the channel. Our team is developing a mechanical drain cleaner. My part of the project is to measure how much debris the mechanism actually collects and how reliably it repeats the job.

## Progress · 28 December 2026

| Work | Status |
| --- | --- |
| Define the project and assign testing and validation | Complete |
| Draft a bench protocol, trial log and analysis script | Available here for team review |
| Fabricate the prototype and run the first loaded trials | Pending |
| Compare revisions under matched conditions | Pending initial measurements |

This repository covers the validation work. No physical test results have been recorded here yet.

## What counts as collection?

Each trial starts with a known mass of clean test material. At the end, the material goes into three categories.

```mermaid
flowchart TD
    A["Weighed load in a test channel"] --> B["One cleaning pass"]
    B --> C["Collected by mechanism"]
    B --> D["Left in channel"]
    B --> E["Escaped downstream"]
    C --> F["Check mass balance"]
    D --> F
    E --> F
    F --> G{"Within weighing tolerance?"}
    G -->|Yes| H["Compare collection and cycle time"]
    G -->|No| I["Flag the trial for review"]
```

**Collection efficiency** = 100 × collected mass / starting mass. A pass that pushes everything downstream scores zero. The analysis also records jammed attempts, so a promising average cannot hide a mechanism that stops frequently.

## Try the analysis

Python 3.9+ with the standard library is enough.

```sh
python analyse.py synthetic.csv --tolerance-g 1
python -m unittest -v
```

[The example rows](synthetic.csv) are invented to check the calculations. The 1 g tolerance is illustrative. Choose a tolerance for the actual balance before collecting measurements.

For a real run, copy [trials.csv](trials.csv) into a local working folder and follow the [validation plan](VALIDATION.md). Keep each revision and loading condition separate.

**Next milestone** · Agree on the bench dimensions and weighing method with the fabrication team, then record a baseline series with the first prototype.
