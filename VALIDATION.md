# Bench validation plan

Draft for team review · No trials completed

## First comparison

The first question is whether the prototype collects a repeatable share of the load in one pass. An empty channel alone cannot answer it. Use a downstream catch tray so material that leaves the channel is still accounted for.

| Series | Change | Hold fixed | Record |
| --- | --- | --- | --- |
| Dry run | No load | Start and end positions | Travel, interference, stop behaviour in setup notes |
| Baseline | One type of clean, dry test debris | Fixture, load, placement and revision | Three mass fractions, time, outcome |
| Distribution | Clustered vs spread | Total mass, material, fixture and revision | Changes in collection or jams |
| Revision check | One design revision | Repeat the baseline conditions | Per-run values and any new failure mode |

The dry run is a setup check. Only loaded attempts go in the CSV. Start with three repeats of each loaded condition as a pilot. Retain failed attempts and report the sample count. Define any performance targets with the team before interpreting the pilot.

## Trial record

1. Assign a unique trial ID and revision. In the condition name, encode the material, load and placement. Record channel dimensions, bench configuration and balance resolution in the setup notes.
2. Tare the containers. Weigh the starting load and place it at the marked positions. Use the same moisture condition throughout the comparison.
3. Record elapsed seconds from the start of motion to the end mark or early stop. Use `complete` for a full pass, `jam` for a blockage and `abort` for any other early stop. Add the reason in `notes`.
4. Weigh the collected, remaining and escaped fractions separately. If a measurement is missing, keep the incomplete attempt in the lab notes. Never substitute zero for a missing reading.
5. Check the signed residual, in grams, as starting mass minus the sum of the three recovered fractions. A large positive residual could mean lost material. A negative residual warrants checking tare and moisture.

## Reading the report

The script groups rows by revision and condition. It counts every logged attempt, including jams and aborted passes, and lists the IDs of rows outside the absolute tolerance. It reports median collection percentage and median duration only for completed passes within tolerance. If a fraction exceeds the input mass, it also flags that row. A dash means no eligible passes.

Check the number of jams and excluded trials alongside medians. If two designs collect the same mass but one needs repeated intervention, the difference belongs in the design review. Keep original measurements and record the reason for any rerun.

[Back to project](README.md)
