"""Print the reference approval tag for a DOI: REF- plus the first hex characters of the
SHA-256 of the normalised DOI (lower case, without a resolver prefix).

    python3 -I scripts/doi_code.py 10.1038/s41586-021-03819-2          -> REF-2d088b
    python3 -I scripts/doi_code.py --length 8 10.1038/s41586-021-...   -> REF-2d088b12  (after a collision)
"""
import argparse
import hashlib


def normalise(doi):
    doi = doi.strip().lower()
    for prefix in ("https://doi.org/", "http://doi.org/", "https://dx.doi.org/",
                   "http://dx.doi.org/", "doi:", "doi.org/"):
        if doi.startswith(prefix):
            doi = doi[len(prefix):]
            break
    return doi.strip().rstrip(".")


def code(doi, length=6):
    return "REF-" + hashlib.sha256(normalise(doi).encode()).hexdigest()[:length]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("doi", nargs="+")
    parser.add_argument("--length", type=int, default=6,
                        help="hex characters in the code (6; use 8 only after a collision)")
    parser.add_argument("--verbose", action="store_true",
                        help="also print the normalised DOI before each code")
    arguments = parser.parse_args()
    for one in arguments.doi:
        if arguments.verbose:
            print(normalise(one), code(one, arguments.length))
        else:
            print(code(one, arguments.length))
