# Jet engine assembly in SOLIDWORKS

I modelled 56 parts and built the assembly in SOLIDWORKS, following the [CADD Science tutorial series](https://www.youtube.com/playlist?list=PLHOmyX_ml4rlZICHslVu9QrXzsaxNhPjF). The engine design comes from the series. I created the part models and assemblies, using standard library hardware for fasteners and a bearing.

![Full assembly with the outer casing, chambers and intake visible](images/assembly.jpg)

**[General assembly drawing (PDF)](drawings/Jet_Engine_General_Assembly.pdf)** · **[Parts list](data/parts.csv)** · **[Assembly review](REVIEW.md)** · **[STEP comparison](check_structure.py)**

## Inside the casing

Removing the casing from the view exposes the rows of blades along the shaft. The side view shows their spacing, while the oblique view shows the change in blade shape from row to row.

| Side views | Rotor detail |
| :---: | :---: |
| [![Side views of the casing and shaft](images/axial-views.jpg)](images/axial-views.jpg) | [![Rotor with its successive rows of blades exposed](images/rotor.jpg)](images/rotor.jpg) |

## How the assembly fits together

The drawing identifies the three top-level assemblies by item number. The table counts every part within each branch. A single chamber assembly, for example, contains 34 parts including its fasteners. Placing it six times accounts for 204 of the 715 parts in the model.

| Drawing item | Modelled part occurrences | Standard hardware | Total parts |
| :--- | ---: | ---: | ---: |
| 1. Exhaust | 283 | 0 | 283 |
| 2. Combustion stage | 32 | 282 | 314 |
| 3. Main axis | 59 | 59 | 118 |
| **Complete engine** | **374** | **341** | **715** |

The 715 count includes repetitions. The assembly also contains 17 subassembly occurrences from eight subassembly files. The top-level file is excluded from both counts.

## What the checks showed

The STEP export preserved all 83 parent–component rows and their quantities. The geometry review found unresolved overlaps, including one between the rear casing and the first turbine fan. This is a CAD modelling exercise. No manufacturing or operating performance has been validated.

The [review](REVIEW.md) explains how two components with the same name were distinguished and why one pair of files produced 200 interference results. To reproduce the structure comparison with Python 3.9 or later, run the following command from the repository root.

~~~sh
python check_structure.py
python -m unittest -v
~~~

The script reads the included CSV snapshots. The native CAD and STEP files are kept separately. The [first lesson](https://www.youtube.com/watch?v=APDynqPbQr0) covers the rear casing and the [final lesson](https://www.youtube.com/watch?v=kqbKiKQlJNQ) covers the top-level assembly.

Einojuhani Nurmi
