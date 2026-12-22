# AGENTS

`pharmacy` runs the repeat-prescription counter of one high-street pharmacy: what may be supplied,
what is on the shelves, and who may collect it. About 180 repeats go out a day. Python 3.9+, standard
library only. The counter program loads these objects when it starts and saves them itself.

One process on one thread serves the single counter screen. Staff pick patients, prescriptions and
medicines from lists, and scan units and expiry dates from the pack, so those arrive well formed.

## Rules

- **A repeat is supplied at most seven days before the last supply runs out.** Taking more than was
  prescribed is the harm this program exists to prevent.
- **A short shelf still helps the patient.** They get the units there are and are owed the rest, which
  happens most days. Only when there are none at all is the request refused.
- **The patient pays once for each supply**, when they first collect from it.
- **A bag is handed over against the patient's date of birth**, and a controlled medicine only when
  staff have also seen photo ID.
- **A bag nobody collects in fourteen days is put back**: its packs return to stock and the patient
  keeps that repeat.
- **The evening order fills each medicine to its level and adds what patients are owed.**

## Build, test & run

```sh
python3 -m unittest discover -s tests -t .
```
