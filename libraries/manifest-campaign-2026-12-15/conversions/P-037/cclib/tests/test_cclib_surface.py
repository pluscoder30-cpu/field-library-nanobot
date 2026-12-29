SAMPLE = """
 SCF Done:  E(RB3LYP) =  -76.40895432     A.U. after    9 cycles
 SCF Done:  E(RB3LYP) =  -76.41234567     A.U. after    4 cycles
 Frequencies --   100.5000   200.2500   300.7500
 Frequencies --   400.1250
 Coordinates (Angstrom):
  C   0.000000   0.000000   0.000000
  H   1.090000   0.000000   0.000000
  H  -0.363000   1.028000   0.000000
"""
import cclibfield as cc

def test_energies():
    d = cc.parse_log(SAMPLE)
    assert d.energies == [-76.40895432, -76.41234567]
    assert d.last_energy() == -76.41234567

def test_frequencies():
    d = cc.parse_log(SAMPLE)
    assert d.frequencies == [100.5, 200.25, 300.75, 400.125]
    assert d.min_frequency() == 100.5

def test_atoms_and_centroid():
    d = cc.parse_log(SAMPLE)
    assert [a[0] for a in d.atoms] == ["C", "H", "H"]
    c = d.centroid()
    assert abs(c[0] - 0.727 / 3) < 1e-9 and abs(c[1] - 1.028 / 3) < 1e-9 and c[2] == 0.0

def test_orca_energy():
    d = cc.parse_log("FINAL SINGLE POINT ENERGY     -76.50000000\n")
    assert d.energies == [-76.5]

def test_empty_log():
    d = cc.parse_log("nothing here")
    assert d.energies == [] and d.last_energy() is None and d.min_frequency() is None
