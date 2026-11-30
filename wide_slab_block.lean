import Lean

namespace WideSlabBlock

inductive State where
  | pp | pm | mp | mm
  deriving DecidableEq

def firstPositive : State → Bool
  | .pp | .pm => true
  | .mp | .mm => false

def secondPositive : State → Bool
  | .pp | .mp => true
  | .pm | .mm => false

def faceWeight (p q : Nat) (positive : Bool) : Nat :=
  if positive then q + p else q - p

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

def states : List State := [.pp, .pm, .mp, .mm]

def sumStates (f : State → Nat) : Nat :=
  states.foldl (fun total state => total + f state) 0

def transferPower (p q : Nat) : Nat → State → State → Nat
  | 0, s, t => if s = t then 1 else 0
  | n + 1, s, t =>
      sumStates (fun middle => transferPower p q n s middle * transfer p q middle t)

-- The all-positive three-step path is a rank-one reference. The certificate
-- below bounds every entry of A^3 between this path and sixteen copies of it.
def rankReference (p q : Nat) (s t : State) : Nat :=
  transfer p q s .pp * transfer p q .pp .pp * transfer p q .pp t

def blockBound (p q : Nat) (s t : State) : Prop :=
  rankReference p q s t ≤ transferPower p q 3 s t ∧
    transferPower p q 3 s t ≤ 16 * rankReference p q s t

def allBlockBounds (p q : Nat) : Prop :=
  blockBound p q .pp .pp ∧ blockBound p q .pp .pm ∧
  blockBound p q .pp .mp ∧ blockBound p q .pp .mm ∧
  blockBound p q .pm .pp ∧ blockBound p q .pm .pm ∧
  blockBound p q .pm .mp ∧ blockBound p q .pm .mm ∧
  blockBound p q .mp .pp ∧ blockBound p q .mp .pm ∧
  blockBound p q .mp .mp ∧ blockBound p q .mp .mm ∧
  blockBound p q .mm .pp ∧ blockBound p q .mm .pm ∧
  blockBound p q .mm .mp ∧ blockBound p q .mm .mm

theorem blockCertificateQuarter : allBlockBounds 1 4 := by
  unfold allBlockBounds blockBound
  decide

theorem blockCertificateTuned : allBlockBounds 865 866 := by
  unfold allBlockBounds blockBound
  decide

theorem blockCertificateStress : allBlockBounds 2000 2001 := by
  unfold allBlockBounds blockBound
  decide

-- A two-step copy of the rank-one comparison fails at the stress parameter.
-- This is why the finite certificate groups three transfer steps.
theorem twoStepControlFails :
    16 * transfer 2000 2001 .pm .pp * transfer 2000 2001 .pp .pm <
      transferPower 2000 2001 2 .pm .pm := by
  decide

-- Removing the two plaquette field factors leaves an XOR walk. At separation
-- 48 its exact covariance change is (865/866)^192 - (1/4)^192.
def fieldFreeErrorNumerator : Nat := 865 ^ 192 * 4 ^ 192 - 866 ^ 192
def fieldFreeErrorDenominator : Nat := 866 ^ 192 * 4 ^ 192

theorem fieldFreeErrorExceedsBlockEnvelope :
    2 * 15 ^ 16 * fieldFreeErrorDenominator <
      16 ^ 16 * fieldFreeErrorNumerator := by
  decide

theorem fieldFreeDenominatorPositive : 0 < fieldFreeErrorDenominator := by
  decide

#print axioms blockCertificateQuarter
#print axioms blockCertificateTuned
#print axioms blockCertificateStress
#print axioms twoStepControlFails
#print axioms fieldFreeErrorExceedsBlockEnvelope
#print axioms fieldFreeDenominatorPositive

end WideSlabBlock
