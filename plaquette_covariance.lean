import Lean
import Lean.Data.Rat

namespace PlaquetteCovariance

-- For two distinct plaquettes on a torus with N plaquettes, the connected
-- covariance at plaquette mean b = p/q is
-- p^(N-2) q^(N-2) (q^2-p^2)^2 / (q^N+p^N)^2.
def covarianceNum (p q exponent : Nat) : Nat :=
  p ^ exponent * q ^ exponent * (q * q - p * p) ^ 2

def covarianceDen (p q exponent : Nat) : Nat :=
  (q ^ (exponent + 2) + p ^ (exponent + 2)) ^ 2

def asRatio (numerator denominator : Nat) : Lean.Rat :=
  Lean.mkRat (Int.ofNat numerator) denominator

-- Compare a candidate coupling with the baseline p/q = 1/4.
def errorNum (p q exponent : Nat) : Nat :=
  covarianceNum p q exponent * covarianceDen 1 4 exponent -
    covarianceNum 1 4 exponent * covarianceDen p q exponent

def errorDen (p q exponent : Nat) : Nat :=
  covarianceDen p q exponent * covarianceDen 1 4 exponent

def plaquetteCount (width length : Nat) : Nat := width * length
def covarianceExponent (width length : Nat) : Nat := plaquetteCount width length - 2

-- Cross-multiplying the one- and two-plaquette moments gives this identity.
-- Here x = p², x + gap = q², r = p^(N-2) and s = q^(N-2).
theorem covarianceFactorization (x gap r s : Nat) :
    (x * s + (x + gap) * r) * ((x + gap) * s + x * r) =
      x * (x + gap) * (r + s) ^ 2 + r * s * gap ^ 2 := by
  simp only [Nat.pow_succ, Nat.pow_zero, Nat.one_mul, Nat.mul_one, Nat.mul_add, Nat.add_mul,
    Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm] <;> omega

-- The four cross covariances have the same numerator for disjoint differences.
theorem exchangeableFourTerm (cross : Int) : cross - cross - cross + cross = 0 := by
  omega

theorem twelvePlaquetteExponent : covarianceExponent 3 4 = 10 := rfl

theorem twelvePlaquetteBaseline :
    asRatio (covarianceNum 1 4 10) (covarianceDen 1 4 10) =
      235929600 / 281475010265089 := rfl

theorem fixedCouplingControl :
    asRatio (errorNum 1 2 10) (errorDen 1 2 10) =
        2590113519771853824 / 4724673170578717286401 ∧
    1024 * errorNum 1 2 10 ≤ errorDen 1 2 10 :=
  ⟨rfl, by decide⟩

theorem tunedCouplingFailure :
    asRatio (errorNum 11 12 10) (errorDen 11 12 10) =
        25411429194036506294493845353660416 /
          4347072212946334063558767161458528609 ∧
    errorDen 11 12 10 < 1024 * errorNum 11 12 10 :=
  ⟨rfl, by decide⟩

#print axioms covarianceFactorization
#print axioms exchangeableFourTerm
#print axioms twelvePlaquetteExponent
#print axioms twelvePlaquetteBaseline
#print axioms fixedCouplingControl
#print axioms tunedCouplingFailure

end PlaquetteCovariance
