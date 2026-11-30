import Lean
import Lean.Data.Rat

namespace TorusCovariance

-- For reciprocal path weights a = b^(-m) and c = b^(-n), the covariance is
-- (a + c) / (a*c + 1).
def covarianceNum (a c : Nat) : Nat := a + c
def covarianceDen (a c : Nat) : Nat := a * c + 1

def localNum (m n : Nat) : Nat :=
  covarianceNum (2 ^ m) (2 ^ n) * covarianceDen (4 ^ m) (4 ^ n) -
    covarianceNum (4 ^ m) (4 ^ n) * covarianceDen (2 ^ m) (2 ^ n)

def localDen (m n : Nat) : Nat :=
  covarianceDen (2 ^ m) (2 ^ n) * covarianceDen (4 ^ m) (4 ^ n)

def nearArea (width distance : Nat) : Nat := width * distance
def farArea (width distance extra : Nat) : Nat := width * (distance + extra)

def asRatio (numerator denominator : Nat) : Lean.Rat :=
  Lean.mkRat (Int.ofNat numerator) denominator

-- At equal complementary areas m, b = p/q gives this covariance ratio.
def equalNum (p q m : Nat) : Nat := 2 * p ^ m * q ^ m
def equalDen (p q m : Nat) : Nat := q ^ (2 * m) + p ^ (2 * m)

def equalErrorNum (p q m : Nat) : Nat :=
  equalNum p q m * equalDen 1 4 m - equalNum 1 4 m * equalDen p q m

def equalErrorDen (p q m : Nat) : Nat := equalDen p q m * equalDen 1 4 m

theorem oneLePower (base exponent : Nat) (h : 1 ≤ base) :
    1 ≤ base ^ exponent := by
  induction exponent with
  | zero => exact Nat.le_refl 1
  | succ exponent ih =>
    rw [Nat.pow_succ]
    simpa using Nat.mul_le_mul ih h

theorem shorterPower (base exponent extra : Nat) (h : 1 ≤ base) :
    base ^ exponent ≤ base ^ (exponent + extra) := by
  rw [Nat.pow_add]
  simpa using Nat.mul_le_mul_left (base ^ exponent)
    (oneLePower base extra h)

theorem covarianceEnvelope (a c : Nat) (h : a ≤ c) :
    a * covarianceNum a c ≤ 2 * covarianceDen a c := by
  have hSquare : a * a ≤ a * c := Nat.mul_le_mul_left a h
  simp only [covarianceNum, covarianceDen, Nat.mul_add]
  omega

-- The complementary path adds no more than its open-strip weight 1/c.
theorem secondPathEnvelope (a c : Nat) :
    (a + c) * (a * c) ≤ (a + c) * covarianceDen a c := by
  exact Nat.mul_le_mul_left (a + c) (Nat.le_add_right (a * c) 1)

-- Changing b from 1/4 to 1/2 retains the area-decay rate, with prefactor two.
theorem localEnvelope (m extra : Nat) :
    2 ^ m * localNum m (m + extra) ≤ 2 * localDen m (m + extra) := by
  unfold localNum localDen
  calc
    _ ≤ 2 ^ m *
        (covarianceNum (2 ^ m) (2 ^ (m + extra)) *
          covarianceDen (4 ^ m) (4 ^ (m + extra))) :=
      Nat.mul_le_mul_left _ (Nat.sub_le _ _)
    _ ≤ _ := by
      simpa only [Nat.mul_assoc] using
        Nat.mul_le_mul_right (covarianceDen (4 ^ m) (4 ^ (m + extra)))
          (covarianceEnvelope (2 ^ m) (2 ^ (m + extra))
            (shorterPower 2 m extra (by decide)))

-- The two complementary strip areas are w*d and w*(d+k).
theorem torusLocalEnvelope (width distance extra : Nat) :
    2 ^ nearArea width distance *
        localNum (nearArea width distance) (farArea width distance extra) ≤
      2 * localDen (nearArea width distance) (farArea width distance extra) := by
  simpa only [nearArea, farArea, Nat.mul_add] using
    localEnvelope (width * distance) (width * extra)

theorem threeByFourTorus :
    nearArea 3 2 = 6 ∧ farArea 3 2 0 = 6 ∧
    asRatio (equalNum 1 4 6) (equalDen 1 4 6) = 8192 / 16777217 ∧
    asRatio (equalErrorNum 1 2 6) (equalErrorDen 1 2 6) =
      2113921152 / 68736258049 ∧
    equalErrorDen 1 2 6 < 64 * equalErrorNum 1 2 6 ∧
    32 * equalErrorNum 1 2 6 ≤ equalErrorDen 1 2 6 :=
  ⟨rfl, rfl, rfl, rfl, by decide, by decide⟩

-- This size-dependent local coupling is b = 1 - 1/(2m) at m = 6.
theorem sizeDependentControl :
    asRatio (equalErrorNum 11 12 6) (equalErrorDen 11 12 6) =
      1828858412180832256 / 2084963360096846897 ∧
    equalErrorDen 11 12 6 < 32 * equalErrorNum 11 12 6 :=
  ⟨rfl, by decide⟩

#print axioms oneLePower
#print axioms shorterPower
#print axioms covarianceEnvelope
#print axioms secondPathEnvelope
#print axioms localEnvelope
#print axioms torusLocalEnvelope
#print axioms threeByFourTorus
#print axioms sizeDependentControl

end TorusCovariance
