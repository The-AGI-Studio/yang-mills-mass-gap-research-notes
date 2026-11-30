import Lean

namespace WideSlabCovariance

inductive State where
  | pp | pm | mp | mm
  deriving DecidableEq

def states : List State := [.pp, .pm, .mp, .mm]

def firstPositive : State → Bool
  | .pp | .pm => true
  | .mp | .mm => false

def secondPositive : State → Bool
  | .pp | .mp => true
  | .pm | .mm => false

def faceWeight (p q : Nat) (positive : Bool) : Nat :=
  if positive then q + p else q - p

def boundaryLeft : State → Nat
  | .pp | .pm => 1
  | .mp | .mm => 256064

def boundaryRight : State → Nat
  | .pp | .pm => 1
  | .mp | .mm => 262144

def longitudinalWeight (p q : Nat) (s t : State) : Nat :=
  let firstSame := firstPositive s == firstPositive t
  let secondSame := secondPositive s == secondPositive t
  if firstSame && secondSame then
    q ^ 7 + 2 * p ^ 4 * q ^ 3 + p ^ 6 * q
  else if !firstSame && !secondSame then
    q ^ 7 + p ^ 6 * q - 2 * p ^ 4 * q ^ 3
  else
    q ^ 7 - p ^ 6 * q

def transfer (p q : Nat) (s t : State) : Nat :=
  faceWeight p q (firstPositive t) * faceWeight p q (secondPositive t) *
    longitudinalWeight p q s t

def sumStates (f : State → Nat) : Nat :=
  states.foldl (fun total state => total + f state) 0

def transferPower (p q : Nat) : Nat → State → State → Nat
  | 0, s, t => if s = t then 1 else 0
  | n + 1, s, t => sumStates (fun middle => transferPower p q n s middle * transfer p q middle t)

def initialLeft (p q : Nat) (s : State) : Nat :=
  boundaryLeft s * faceWeight p q (firstPositive s) * faceWeight p q (secondPositive s)

def leftMessage (p q outer : Nat) (t : State) : Nat :=
  sumStates (fun s => initialLeft p q s * transferPower p q outer s t)

def rightMessage (p q outer : Nat) (s : State) : Nat :=
  sumStates (fun t => transferPower p q outer s t * boundaryRight t)

def jointWeight (p q separation leftOuter rightOuter : Nat) (s t : State) : Nat :=
  leftMessage p q leftOuter s * transferPower p q separation s t * rightMessage p q rightOuter t

def reducedWeight (p q separation leftOuter rightOuter : Nat)
    (leftNegative rightNegative : Bool) : Nat :=
  sumStates (fun s =>
    if (!firstPositive s == leftNegative) then
      sumStates (fun t =>
        if (!firstPositive t == rightNegative) then
          jointWeight p q separation leftOuter rightOuter s t
        else 0)
    else 0)

structure Table where
  pp : Nat
  pn : Nat
  np : Nat
  nn : Nat

def measuredTable (p q separation leftOuter rightOuter : Nat) : Table :=
  { pp := reducedWeight p q separation leftOuter rightOuter false false
    pn := reducedWeight p q separation leftOuter rightOuter false true
    np := reducedWeight p q separation leftOuter rightOuter true false
    nn := reducedWeight p q separation leftOuter rightOuter true true }

def total (table : Table) : Nat := table.pp + table.pn + table.np + table.nn

def determinant (table : Table) : Nat := table.pp * table.nn - table.pn * table.np

def covarianceNumerator (p q separation leftOuter rightOuter : Nat) : Nat :=
  4 * determinant (measuredTable p q separation leftOuter rightOuter)

def covarianceDenominator (p q separation leftOuter rightOuter : Nat) : Nat :=
  total (measuredTable p q separation leftOuter rightOuter) ^ 2

def crossPerturbed (outer : Nat) : Nat :=
  covarianceNumerator 2000 2001 2 outer outer * covarianceDenominator 1 4 2 outer outer

def crossBaseline (outer : Nat) : Nat :=
  covarianceNumerator 1 4 2 outer outer * covarianceDenominator 2000 2001 2 outer outer

def errorNumerator (outer : Nat) : Nat :=
  let perturbed := crossPerturbed outer
  let baseline := crossBaseline outer
  if baseline ≤ perturbed then perturbed - baseline else baseline - perturbed

def errorDenominator (outer : Nat) : Nat :=
  covarianceDenominator 2000 2001 2 outer outer * covarianceDenominator 1 4 2 outer outer

theorem longitudinalSameBoth :
    longitudinalWeight 2 3 .pp .pp = 3243 := rfl

theorem longitudinalMixed :
    longitudinalWeight 2 3 .pp .pm = 1995 := rfl

theorem longitudinalOppositeBoth :
    longitudinalWeight 2 3 .pp .mm = 1515 := rfl

theorem measuredCovariancesNonnegative :
    let baselineBoundary := measuredTable 1 4 2 0 0
    let perturbedBoundary := measuredTable 2000 2001 2 0 0
    let baselineInterior := measuredTable 1 4 2 1 1
    let perturbedInterior := measuredTable 2000 2001 2 1 1
    baselineBoundary.pn * baselineBoundary.np ≤ baselineBoundary.pp * baselineBoundary.nn ∧
    perturbedBoundary.pn * perturbedBoundary.np ≤ perturbedBoundary.pp * perturbedBoundary.nn ∧
    baselineInterior.pn * baselineInterior.np ≤ baselineInterior.pp * baselineInterior.nn ∧
    perturbedInterior.pn * perturbedInterior.np ≤ perturbedInterior.pp * perturbedInterior.nn := by
  decide

theorem boundaryErrorExceedsEnvelope :
    108 * errorDenominator 0 < 125 * errorNumerator 0 := by
  decide

theorem interiorErrorBelowEnvelope :
    125 * errorNumerator 1 < 108 * errorDenominator 1 := by
  decide

theorem errorDenominatorsPositive :
    0 < errorDenominator 0 ∧ 0 < errorDenominator 1 := by
  decide

#print axioms longitudinalSameBoth
#print axioms longitudinalMixed
#print axioms longitudinalOppositeBoth
#print axioms measuredCovariancesNonnegative
#print axioms boundaryErrorExceedsEnvelope
#print axioms interiorErrorBelowEnvelope
#print axioms errorDenominatorsPositive

end WideSlabCovariance
