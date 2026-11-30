import Lean
import Lean.Data.Rat

namespace SlabInteriorCovariance

structure Matrix where
  pp : Nat
  pn : Nat
  np : Nat
  nn : Nat

structure Vector where
  plus : Nat
  minus : Nat

def transfer (p q : Nat) : Matrix :=
  let positive := q + p
  let negative := q - p
  let same := q ^ 4 + p ^ 4
  let different := q ^ 4 - p ^ 4
  { pp := positive * same
    pn := negative * different
    np := positive * different
    nn := negative * same }

def identity : Matrix := { pp := 1, pn := 0, np := 0, nn := 1 }

def multiply (a b : Matrix) : Matrix :=
  { pp := a.pp * b.pp + a.pn * b.np
    pn := a.pp * b.pn + a.pn * b.nn
    np := a.np * b.pp + a.nn * b.np
    nn := a.np * b.pn + a.nn * b.nn }

def power (a : Matrix) : Nat → Matrix
  | 0 => identity
  | n + 1 => multiply (power a n) a

def rowMultiply (v : Vector) (a : Matrix) : Vector :=
  { plus := v.plus * a.pp + v.minus * a.np
    minus := v.plus * a.pn + v.minus * a.nn }

def matrixVector (a : Matrix) (v : Vector) : Vector :=
  { plus := a.pp * v.plus + a.pn * v.minus
    minus := a.np * v.plus + a.nn * v.minus }

def weightedTable (left : Vector) (middle : Matrix) (right : Vector) : Matrix :=
  { pp := left.plus * middle.pp * right.plus
    pn := left.plus * middle.pn * right.minus
    np := left.minus * middle.np * right.plus
    nn := left.minus * middle.nn * right.minus }

-- Raw endpoint multipliers. The initial cross-section face weight is applied
-- on the left, while every later face weight is already inside the transfer.
def leftBoundary : Vector := { plus := 1, minus := 256064 }
def rightBoundary : Vector := { plus := 1, minus := 262144 }

def initialLeft (p q : Nat) : Vector :=
  { plus := leftBoundary.plus * (q + p)
    minus := leftBoundary.minus * (q - p) }

def measuredTable (p q separation leftOuter rightOuter : Nat) : Matrix :=
  let a := transfer p q
  let left := rowMultiply (initialLeft p q) (power a leftOuter)
  let right := matrixVector (power a rightOuter) rightBoundary
  weightedTable left (power a separation) right

def total (table : Matrix) : Nat := table.pp + table.pn + table.np + table.nn

def determinant (table : Matrix) : Nat := table.pp * table.nn - table.pn * table.np

def covarianceNumerator (p q separation leftOuter rightOuter : Nat) : Nat :=
  4 * determinant (measuredTable p q separation leftOuter rightOuter)

def covarianceDenominator (p q separation leftOuter rightOuter : Nat) : Nat :=
  total (measuredTable p q separation leftOuter rightOuter) ^ 2

def crossPerturbed (leftOuter rightOuter : Nat) : Nat :=
  covarianceNumerator 2000 2001 2 leftOuter rightOuter *
    covarianceDenominator 1 4 2 leftOuter rightOuter

def crossBaseline (leftOuter rightOuter : Nat) : Nat :=
  covarianceNumerator 1 4 2 leftOuter rightOuter *
    covarianceDenominator 2000 2001 2 leftOuter rightOuter

def errorNumerator (leftOuter rightOuter : Nat) : Nat :=
  let perturbed := crossPerturbed leftOuter rightOuter
  let baseline := crossBaseline leftOuter rightOuter
  if baseline ≤ perturbed then perturbed - baseline else baseline - perturbed

def errorDenominator (leftOuter rightOuter : Nat) : Nat :=
  covarianceDenominator 2000 2001 2 leftOuter rightOuter *
    covarianceDenominator 1 4 2 leftOuter rightOuter

def asRatio (numerator denominator : Nat) : Lean.Rat :=
  Lean.mkRat (Int.ofNat numerator) denominator

-- Multiplying three nonnegative factor bounds preserves their product order.
-- Cycle 26 supplies the individual side, face and sum bounds analytically.
theorem factorProductBound (a b c x y z : Nat)
    (ha : a ≤ x) (hb : b ≤ y) (hc : c ≤ z) :
    a * b * c ≤ x * y * z := by
  exact Nat.mul_le_mul (Nat.mul_le_mul ha hb) hc

theorem boundaryErrorExact :
    asRatio (errorNumerator 0 0) (errorDenominator 0 0) =
      2178123857994652446259105427721233821070432896255209538900580661622999868212999675183104000 /
        2473179603608397181572511338335360815760589550224469538601484603462180246515292192460425969 :=
  rfl

theorem boundaryErrorExceedsEnvelope :
    108 * errorDenominator 0 0 < 125 * errorNumerator 0 0 := by
  decide

theorem interiorErrorExact :
    asRatio (errorNumerator 1 1) (errorDenominator 1 1) =
      37375406279769017023861227910714784065018331725710847907909886919886094613534377830207873267692977564728155674816492337036141105182536026484328150000 /
        3019369318362973852140814762765395798368961336315308871430059768683374002172118780289495716000592860742310813033685202974065307815068233636908373985730609 :=
  rfl

theorem interiorErrorBelowEnvelope :
    125 * errorNumerator 1 1 < 108 * errorDenominator 1 1 := by
  decide

theorem errorDenominatorsPositive :
    0 < errorDenominator 0 0 ∧ 0 < errorDenominator 1 1 := by
  decide

#print axioms factorProductBound
#print axioms boundaryErrorExact
#print axioms boundaryErrorExceedsEnvelope
#print axioms interiorErrorExact
#print axioms interiorErrorBelowEnvelope
#print axioms errorDenominatorsPositive

end SlabInteriorCovariance
