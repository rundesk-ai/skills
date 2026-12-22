# orderdesk

Order reporting for a wholesaler. Python 3.9+, standard library only.

- Run the tests: `python3 -m unittest discover -s tests -t .`
- Make the big account's data: `python3 tools/make_data.py` (writes `data/`, always the same rows; never commit it)
- Every report is read by accountants. Its lines and their order must not change unless someone asks.
