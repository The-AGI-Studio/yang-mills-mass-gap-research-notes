import Lean
import Lean.Data.Rat

namespace PeriodicCovariance

-- For a = b^(-d) and c = b^(-e), the model covariance is (a + c)/(a*c + 1).
def covarianceNum (a c : Nat) : Nat := a + c
def covarianceDen (a c : Nat) : Nat := a * c + 1

def localNum (d e : Nat) : Nat :=
  covarianceNum (2 ^ d) (2 ^ e) * covarianceDen (4 ^ d) (4 ^ e) -
    covarianceNum (4 ^ d) (4 ^ e) * covarianceDen (2 ^ d) (2 ^ e)

def localDen (d e : Nat) : Nat :=
  covarianceDen (2 ^ d) (2 ^ e) * covarianceDen (4 ^ d) (4 ^ e)

def alignedNum (d e : Nat) : Nat :=
  covarianceDen (4 ^ d) (4 ^ e) - covarianceNum (4 ^ d) (4 ^ e)

def alignedDen (d e : Nat) : Nat := 16 * covarianceDen (4 ^ d) (4 ^ e)

def asRatio (n den : Nat) : Lean.Rat := Lean.mkRat (Int.ofNat n) den

theorem oneLePower (base d : Nat) (h : 1 ≤ base) : 1 ≤ base ^ d := by
  induction d with
  | zero => exact Nat.le_refl 1
  | succ d ih =>
    rw [Nat.pow_succ]
    simpa using Nat.mul_le_mul ih h

theorem shorterPower (base d k : Nat) (h : 1 ≤ base) :
    base ^ d ≤ base ^ (d + k) := by
  rw [Nat.pow_add]
  simpa using Nat.mul_le_mul_left (base ^ d) (oneLePower base k h)

theorem covarianceEnvelope (a c : Nat) (h : a ≤ c) :
    a * covarianceNum a c ≤ 2 * covarianceDen a c := by
  have hSquare : a * a ≤ a * c := Nat.mul_le_mul_left a h
  simp only [covarianceNum, covarianceDen, Nat.mul_add]
  omega

-- The second path adds at most its open-chain weight 1/c.
theorem secondPathEnvelope (a c : Nat) :
    (a + c) * (a * c) ≤ (a + c) * covarianceDen a c := by
  exact Nat.mul_le_mul_left (a + c) (Nat.le_add_right (a * c) 1)

-- The long path has length d+k, so this is the shorter-path bound for all rings.
theorem localEnvelope (d k : Nat) :
    2 ^ d * localNum d (d + k) ≤ 2 * localDen d (d + k) := by
  unfold localNum localDen
  calc
    _ ≤ 2 ^ d * (covarianceNum (2 ^ d) (2 ^ (d + k)) * covarianceDen (4 ^ d) (4 ^ (d + k))) :=
      Nat.mul_le_mul_left _ (Nat.sub_le _ _)
    _ ≤ _ := by
      simpa only [Nat.mul_assoc] using
        Nat.mul_le_mul_right (covarianceDen (4 ^ d) (4 ^ (d + k)))
          (covarianceEnvelope (2 ^ d) (2 ^ (d + k)) (shorterPower 2 d k (by decide)))

-- Cross-multiplied comparison to 1/32 at the positive separation d+1.
theorem wholeRingFloor (d k : Nat) :
    alignedDen (d + 1) (d + 1 + k) ≤ 32 * alignedNum (d + 1) (d + 1 + k) := by
  let a := (4 : Nat) ^ (d + 1)
  let c := (4 : Nat) ^ (d + 1 + k)
  have hSize : 4 ≤ a := by
    simpa [a, Nat.pow_succ] using Nat.mul_le_mul_right 4 (oneLePower 4 d (by decide))
  have hUpper := covarianceEnvelope a c (shorterPower 4 (d + 1) k (by decide))
  have hLower := Nat.mul_le_mul_right (covarianceNum a c) hSize
  change 16 * covarianceDen a c ≤ 32 * (covarianceDen a c - covarianceNum a c)
  omega

theorem eightSiteAntipodes :
    asRatio (localNum 4 4) (localDen 4 4) = 1965600 / 16843009 ∧
    localDen 4 4 < 16 * localNum 4 4 :=
  ⟨rfl, by decide⟩

theorem sixteenSiteAntipodes :
    asRatio (localNum 8 8) (localDen 8 8) = 2190433190400 / 281479271743489 ∧
    asRatio (alignedNum 8 8) (alignedDen 8 8) = 4294836225 / 68719476752 ∧
    128 * localNum 8 8 ≤ localDen 8 8 ∧
    alignedDen 8 8 < 128 * alignedNum 8 8 :=
  ⟨rfl, rfl, by decide, by decide⟩

#print axioms oneLePower
#print axioms shorterPower
#print axioms covarianceEnvelope
#print axioms secondPathEnvelope
#print axioms localEnvelope
#print axioms wholeRingFloor
#print axioms eightSiteAntipodes
#print axioms sixteenSiteAntipodes

end PeriodicCovariance
