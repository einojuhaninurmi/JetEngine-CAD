# Assembly review

[Back to the model](README.md) · [Parts by configuration](data/parts.csv) · [SOLIDWORKS hierarchy](data/solidworks.csv) · [STEP hierarchy](data/step.csv)

The review used a read-only copy of Jet_engine.SLDASM in its Default configuration. SOLIDWORKS opened the assembly with zero reported errors and warnings. The exhaust branch uses its WORK configuration.

## Following the same part through two formats

In SOLIDWORKS, Combustion_chamber.SLDASM contains Combustion_chamber.SLDPRT. A list keyed only by the base name would turn this relationship into a reference back to itself.

| Product definition in this STEP file | Name | Role | Occurrences in the engine |
| ---: | :--- | :--- | ---: |
| 555863 | Combustion_chamber | Assembly | 6 |
| 845856 | Combustion_chamber | Part | 6 |

The comparison keeps the two STEP definition IDs separate. It matches each definition to a SOLIDWORKS document using its role, file stem and, for non-default configurations, the configuration suffix observed in this export. The IDs are specific to this file.

## Counts and scope

1. SOLIDWORKS returned 732 component occurrences across all levels, including 17 subassemblies. The 715 part occurrences form 69 distinct file and configuration combinations.
2. The STEP file contained 550 direct usage records. The same subassembly definition can be placed more than once. Expanding those relationships from the root recovers all 715 part occurrences.
3. Grouping identical direct children gives 83 parent–component rows in each snapshot. All direct quantities match. The expanded result also agrees with the flat parts list.

The 69 part rows consist of 56 project parts and 13 configurations drawn from nine external hardware files. The [comparison script](check_structure.py) checks the saved tables. It does not open SOLIDWORKS, parse a new STEP file, compare shapes or verify clearances.

## Interference review

The SOLIDWORKS interference check included hidden bodies and examined components inside subassemblies. Coincident faces were excluded. The check did not test bodies within a single multibody part against each other.

| Result | Count |
| :--- | ---: |
| Positive-volume overlap regions | 823 |
| Additional result flagged as possible, zero volume | 1 |
| Distinct component instance pairs with positive overlap | 479 |
| File pairs represented across all results | 50 |

**A repeated result.** Blade1.SLDPRT and Blade_nuppi.SLDPRT produced 200 regions across 100 distinct instance pairs. Grouping the results by file pair makes the repeated interface easy to identify.

**An open issue.** The largest single overlap was between Rear_casing.SLDPRT and Turbine_fan_1.SLDPRT. It measured approximately 72,815 mm³. Its cause has not been determined. Some other results involve standard fasteners. None were automatically dismissed.

The model remains as originally assembled. The matching part counts establish that the export retained the assembly structure. They do not establish that the parts fit.
