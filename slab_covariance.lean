import Lean
import Lean.Data.Rat

namespace SlabCovariance

structure EndpointTable where
  pp : Nat
  pn : Nat
  np : Nat
  nn : Nat

-- With plaquette mean p/q, the face weights are q+p and q-p.  Summing the
-- four side faces of a cube gives q^4+p^4 when its endpoint faces agree and
-- q^4-p^4 when they differ.
def positiveFace (p q : Nat) : Nat := q + p
def negativeFace (p q : Nat) : Nat := q - p
def equalSides (p q : Nat) : Nat := q ^ 4 + p ^ 4
def unequalSides (p q : Nat) : Nat := q ^ 4 - p ^ 4

def initialTable (p q : Nat) : EndpointTable :=
  { pp := positiveFace p q, pn := 0, np := 0, nn := negativeFace p q }

def extendTable (p q : Nat) (table : EndpointTable) : EndpointTable :=
  let a := positiveFace p q
  let c := negativeFace p q
  let h := equalSides p q
  let j := unequalSides p q
  { pp := table.pp * a * h + table.pn * a * j
    pn := table.pp * c * j + table.pn * c * h
    np := table.np * a * h + table.nn * a * j
    nn := table.np * c * j + table.nn * c * h }

def endpointTable (p q : Nat) : Nat → EndpointTable
  | 0 => initialTable p q
  | length + 1 => extendTable p q (endpointTable p q length)

def tableTotal (table : EndpointTable) : Nat :=
  table.pp + table.pn + table.np + table.nn

def determinant (table : EndpointTable) : Nat :=
  table.pp * table.nn - table.pn * table.np

def covarianceNumerator (p q length : Nat) : Nat :=
  4 * determinant (endpointTable p q length)

def covarianceDenominator (p q length : Nat) : Nat :=
  tableTotal (endpointTable p q length) ^ 2

def asRatio (numerator denominator : Nat) : Lean.Rat :=
  Lean.mkRat (Int.ofNat numerator) denominator

def errorNumerator (p q length : Nat) : Nat :=
  covarianceNumerator p q length * covarianceDenominator 1 4 length -
    covarianceNumerator 1 4 length * covarianceDenominator p q length

def errorDenominator (p q length : Nat) : Nat :=
  covarianceDenominator p q length * covarianceDenominator 1 4 length

-- This is the cross-multiplied identity relating one cell of a two-by-two
-- endpoint table to its row and column marginals.
theorem indicatorTableIdentity (a b c d : Nat) :
    a * (a + b + c + d) + b * c = (a + b) * (a + c) + a * d := by
  simp only [Nat.mul_add, Nat.add_mul, Nat.mul_comm] <;> omega

-- In the range p ≤ q ≤ 4p, the negative face weight is at most three fifths
-- of the positive face weight.
theorem faceWeightRatio (p q : Nat) (hpq : p ≤ q) (hqp : q ≤ 4 * p) :
    5 * (q - p) ≤ 3 * (q + p) := by
  omega

-- The elementary product bound is the square of the gap identity.
theorem squareGapIdentity (x gap : Nat) :
    (x + (x + gap)) ^ 2 = 4 * x * (x + gap) + gap ^ 2 := by
  simp only [Nat.pow_succ, Nat.pow_zero, Nat.one_mul, Nat.mul_one, Nat.mul_add,
    Nat.add_mul, Nat.mul_assoc, Nat.mul_comm gap x] <;> omega

theorem fourProductBound (x gap : Nat) :
    4 * x * (x + gap) ≤ (x + (x + gap)) ^ 2 := by
  rw [squareGapIdentity]
  exact Nat.le_add_right _ _

theorem threeCubeBaseline :
    asRatio (covarianceNumerator 1 4 3) (covarianceDenominator 1 4 3) =
      3317760000 / 72163470021903649 := rfl

theorem threeCubeTuned :
    asRatio (covarianceNumerator 15 16 3) (covarianceDenominator 15 16 3) =
      514637875129614336000000000000 /
        127317221207303510606877900463110721 := rfl

theorem threeCubeError :
    asRatio (errorNumerator 15 16 3) (errorDenominator 15 16 3) =
      36715646890219374331099746698071573774295040000 /
        9187652475865322393554247496533507139162784680920929 ∧
    errorNumerator 15 16 3 > 0 ∧
    8192 * errorNumerator 15 16 3 < errorDenominator 15 16 3 :=
  ⟨rfl, by decide, by decide⟩

#print axioms indicatorTableIdentity
#print axioms faceWeightRatio
#print axioms squareGapIdentity
#print axioms fourProductBound
#print axioms threeCubeBaseline
#print axioms threeCubeTuned
#print axioms threeCubeError

end SlabCovariance
