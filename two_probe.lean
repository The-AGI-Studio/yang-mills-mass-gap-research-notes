import Lean.Data.Rat

namespace TwoProbe

-- Coordinates in the orthogonal mode basis. The pairing carries the weights.
abbrev Probe := Lean.Rat × Lean.Rat

def pairing (u v : Probe) : Lean.Rat :=
  (15 / 16) * u.1 * v.1 + (1 / 16) * u.2 * v.2

def transfer (v : Probe) : Probe := ((1 / 4) * v.1, (7 / 8) * v.2)

def minus (u v : Probe) : Probe := (u.1 - v.1, u.2 - v.2)

def positiveProbe : Probe := (1, 1)
def negativeProbe : Probe := (1, -1)
def difference : Probe := minus positiveProbe negativeProbe

def ratio (v : Probe) : Lean.Rat := pairing v (transfer v) / pairing v v
def threshold : Lean.Rat := 3 / 4

theorem exactRatios :
    pairing positiveProbe positiveProbe = 1 ∧
    pairing negativeProbe negativeProbe = 1 ∧
    pairing difference difference = 1 / 4 ∧
    ratio positiveProbe = 37 / 128 ∧
    ratio negativeProbe = 37 / 128 ∧
    ratio difference = 7 / 8 :=
  ⟨rfl, rfl, rfl, rfl, rfl, rfl⟩

-- The conclusion of the separate-probe test fails for their difference.
theorem diagonalTestInsufficient :
    ratio positiveProbe < threshold ∧
    ratio negativeProbe < threshold ∧
    threshold < ratio difference :=
  ⟨rfl, rfl, rfl⟩

theorem differenceDoesNotPass : ¬ (ratio difference ≤ threshold) :=
  fun passes => passes (show threshold < ratio difference from rfl)

#print axioms exactRatios
#print axioms diagonalTestInsufficient
#print axioms differenceDoesNotPass

end TwoProbe
