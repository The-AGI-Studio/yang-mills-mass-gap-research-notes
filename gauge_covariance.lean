import Lean
import Lean.Data.Rat

namespace GaugeCovariance

-- A winding-loop pair separated by `distance` crosses this many plaquettes.
def area (width distance : Nat) : Nat := width * distance

-- The three covariance numerators use the common denominator 16 * 4^area.
def denominator (m : Nat) : Nat := 16 * 4 ^ m
def baseNumerator : Nat := 16
def localNumerator (m : Nat) : Nat := 16 * 2 ^ m
def globalNumerator (m : Nat) : Nat := 15 + 4 ^ m
def localError (m : Nat) : Nat := localNumerator m - baseNumerator
def globalError (m : Nat) : Nat := globalNumerator m - baseNumerator

theorem powerPositive (base exponent : Nat) (h : 0 < base) :
    0 < base ^ exponent := by
  induction exponent with
  | zero => exact Nat.zero_lt_succ 0
  | succ exponent ih =>
    rw [Nat.pow_succ]
    exact Nat.mul_pos ih h

-- The local action change has error at most 2^(-width*distance).
theorem localDecayBound (width distance : Nat) :
    localError (area width distance) + baseNumerator =
      localNumerator (area width distance) ∧
    localError (area width distance) ≤ localNumerator (area width distance) := by
  have h : 0 < (2 : Nat) ^ area width distance :=
    powerPositive 2 (area width distance) (by decide)
  have bound : baseNumerator ≤ localNumerator (area width distance) := by
    simp only [baseNumerator, localNumerator]
    omega
  exact ⟨Nat.sub_add_cancel bound, Nat.sub_le _ _⟩

-- Cross-multiplied comparison to 3/64 at every positive exponent.
theorem globalFloorAtPositiveExponent (m : Nat) :
    3 * denominator (m + 1) ≤ 64 * globalError (m + 1) := by
  have h : 0 < (4 : Nat) ^ m := powerPositive 4 m (by decide)
  simp only [denominator, globalError, globalNumerator, baseNumerator, Nat.pow_succ]
  omega

-- Positive width and separation make the winding strip contain at least one plaquette.
theorem wholeStripFloor (width distance : Nat)
    (hWidth : 0 < width) (hDistance : 0 < distance) :
    3 * denominator (area width distance) ≤
      64 * globalError (area width distance) := by
  have hArea : 0 < width * distance := Nat.mul_pos hWidth hDistance
  obtain ⟨m, hm⟩ := Nat.exists_eq_succ_of_ne_zero (Nat.ne_of_gt hArea)
  simp only [area, hm]
  exact globalFloorAtPositiveExponent m

def asRatio (numerator m : Nat) : Lean.Rat :=
  Lean.mkRat (Int.ofNat numerator) (denominator m)

theorem threeByTwoStrip :
    area 3 2 = 6 ∧
    asRatio (localError (area 3 2)) (area 3 2) = 63 / 4096 ∧
    asRatio (globalError (area 3 2)) (area 3 2) = 4095 / 65536 ∧
    64 * localError (area 3 2) ≤ denominator (area 3 2) ∧
    denominator (area 3 2) < 64 * globalError (area 3 2) :=
  ⟨rfl, rfl, rfl, by decide, by decide⟩

#print axioms powerPositive
#print axioms localDecayBound
#print axioms globalFloorAtPositiveExponent
#print axioms wholeStripFloor
#print axioms threeByTwoStrip

end GaugeCovariance
