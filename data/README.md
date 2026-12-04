# Data

This folder holds the records that the application analysed and the outputs
of the recorded runs. Every file is fixed by a SHA-256 digest that a recorded
run stated when it read or wrote the file, and the tests fail if a file here
is not the one that run read or wrote.

## Layout

| Path | Content |
| --- | --- |
| `raw/class_A/`, `raw/class_B/` | Platform exports of two class sessions: the log of agent decisions and group operations, the decision log, the group summary, wrong quiz answers, the content of the stage fields, session statistics, and for one class a device-side export |
| `raw/inherited/event_table.csv` | An earlier coded table of the same records, read only to reconcile the rebuilt exchanges with it |
| `outputs/01_ingest/` | The exports read through the column map into tables with neutral column names |
| `outputs/02_events/` | Exchanges rebuilt from the bound log records, the links between records and exchanges, exclusions, and the reconciliation with the earlier table |
| `outputs/03_coded/` | Coded event sequences, codebook, crosswalk and code frequencies |
| `outputs/04_simulation/`, `outputs/04b_extension/`, `outputs/04c_dominance/` | Calibration values, collected estimates and procedure outcomes of the simulation runs, and their summary tables |
| `outputs/05_application/` | Tables of the application |
| `outputs/06_snapshot/` | A collected copy of the result tables |

## What fixes each file

- `raw/class_A/` and `raw/class_B/`: the digests in
  `provenance/input_digests.json`, which every run manifest repeats.
- `outputs/`: the output digests of the manifests in `provenance/manifests/`.
  A manifest names an output as `work/<stage>/<file>`; the released copy is
  `data/outputs/<stage>/<file>`.
- `raw/inherited/event_table.csv`: no manifest lists it as an input. Its
  digest is stated in `tests/test_data_release.py`, and the reconciliation
  table of the recorded run is produced again only from this file.

The file names under `raw/` were made neutral. The contents are the exports
byte for byte, as the digests show.

## Reading the records

The exports are in Chinese, as collected. `provenance/column_map.json` gives
the neutral column name for every header and the neutral label for every
coded value; the tables under `outputs/01_ingest/` are the same records under
those names. Free-text cells are kept as typed, including off-task remarks.
Some cells hold links to images that groups uploaded during the session; the
images are not part of this release and the links no longer resolve.

Groups are numbered within a class, and the exports have no field for the
name of a person. A case such as `A03` is group 3 of class A.

## Running the data stages on these records

Copy `config/paths.data.json` to `config/paths.local.json`, then:

    python run_stage.py all
    python run_stage.py application

The stages write to `work/release/`, which is ignored, and their run records
go to `work/release/provenance/`. The tables they write equal the files under
`outputs/` byte for byte; the slow test in `tests/test_data_release.py`
checks this.

## What is not here

The files of single simulation cells are not included. The cells of the
controlled grids and of the network grid can be produced again from the
configuration and the seed; the calibrated cells need the coded sequences
under `outputs/03_coded/` as well.
