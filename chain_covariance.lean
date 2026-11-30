import Lean
import Lean.Data.Rat

namespace ChainCovariance

-- Product of the mean numerators of the intervening independent bonds.
def bondProduct (meanNumerator : Nat) : Nat → Nat
  | 0 => 1
  | d + 1 => bondProduct meanNumerator d * meanNumerator

theorem bondProductEqPower (meanNumerator d : Nat) :
    bondProduct meanNumerator d = meanNumerator ^ d := by
  induction d with
  | zero => rfl
  | succ d ih =>
    simp only [bondProduct, ih, Nat.pow_succ]

-- All three covariance numerators use the common denominator 16 * 4^d.
def denominator (d : Nat) : Nat := 16 * 4 ^ d
def baseNumerator : Nat := 16
def localNumerator (d : Nat) : Nat := 16 * 2 ^ d
def globalNumerator (d : Nat) : Nat := 15 + 4 ^ d
def localError (d : Nat) : Nat := localNumerator d - baseNumerator
def globalError (d : Nat) : Nat := globalNumerator d - baseNumerator

theorem powerPositive (base d : Nat) (h : 0 < base) : 0 < base ^ d := by
  induction d with
  | zero => exact Nat.zero_lt_succ 0
  | succ d ih =>
    rw [Nat.pow_succ]
    exact Nat.mul_pos ih h

theorem localDifferenceAndBound (d : Nat) :
    localError d + baseNumerator = localNumerator d ∧
    localError d ≤ localNumerator d := by
  have h : 0 < (2 : Nat) ^ d := powerPositive 2 d (by decide)
  have bound : baseNumerator ≤ localNumerator d := by
    simp only [baseNumerator, localNumerator]
    omega
  exact ⟨Nat.sub_add_cancel bound, Nat.sub_le _ _⟩

-- Compare with 3/64 by cross-multiplication at every positive separation.
theorem globalFloor (d : Nat) :
    3 * denominator (d + 1) ≤ 64 * globalError (d + 1) := by
  have h : 0 < (4 : Nat) ^ d := powerPositive 4 d (by decide)
  simp only [denominator, globalError, globalNumerator, baseNumerator, Nat.pow_succ]
  omega

def asRatio (n d : Nat) : Lean.Rat := Lean.mkRat (Int.ofNat n) (denominator d)

theorem distanceEight :
    asRatio (localError 8) 8 = 255 / 65536 ∧
    asRatio (globalError 8) 8 = 65535 / 1048576 ∧
    localNumerator 8 < globalError 8 :=
  ⟨rfl, rfl, by decide⟩

#print axioms bondProductEqPower
#print axioms powerPositive
#print axioms localDifferenceAndBound
#print axioms globalFloor
#print axioms distanceEight

end ChainCovariance
