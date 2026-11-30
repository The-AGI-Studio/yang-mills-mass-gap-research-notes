import Lean

namespace WidthThreeBlock

inductive State where
  | ppp | ppm | pmp | pmm | mpp | mpm | mmp | mmm
  deriving DecidableEq

def states : List State := [.ppp, .ppm, .pmp, .pmm, .mpp, .mpm, .mmp, .mmm]

def firstPositive : State → Bool
  | .ppp | .ppm | .pmp | .pmm => true
  | .mpp | .mpm | .mmp | .mmm => false

def secondPositive : State → Bool
  | .ppp | .ppm | .mpp | .mpm => true
  | .pmp | .pmm | .mmp | .mmm => false

def thirdPositive : State → Bool
  | .ppp | .pmp | .mpp | .mmp => true
  | .ppm | .pmm | .mpm | .mmm => false

def sign (same : Bool) : Int := if same then 1 else -1

def faceWeight (p q : Nat) (positive : Bool) : Nat :=
  if positive then q + p else q - p

-- The normalized longitudinal-face sum. The three cubes supply three local
-- constraints and there are two shared longitudinal plaquettes per layer.
def longitudinalWeight (p q : Nat) (s t : State) : Nat :=
  let x := sign (firstPositive s == firstPositive t)
  let y := sign (secondPositive s == secondPositive t)
  let z := sign (thirdPositive s == thirdPositive t)
  let raw : Int :=
    Int.ofNat (q ^ 10) + Int.ofNat (p ^ 4 * q ^ 6) * (x + y + z) +
      Int.ofNat (p ^ 6 * q ^ 4) * (x * y + y * z) +
      Int.ofNat (p ^ 8 * q ^ 2) * (x * z + x * y * z)
  raw.toNat

def transfer (p q : Nat) (s t : State) : Nat :=
  faceWeight p q (firstPositive t) * faceWeight p q (secondPositive t) *
    faceWeight p q (thirdPositive t) * longitudinalWeight p q s t

def sumStates (f : State → Nat) : Nat :=
  states.foldl (fun total state => total + f state) 0

def transferPower (p q : Nat) : Nat → State → State → Nat
  | 0, s, t => if s = t then 1 else 0
  | n + 1, s, t =>
      sumStates (fun middle => transferPower p q n s middle * transfer p q middle t)

def rankReference (p q : Nat) (s t : State) : Nat :=
  transfer p q s .ppp * transfer p q .ppp .ppp * transfer p q .ppp t

def allBlockBounds (p q : Nat) : Bool :=
  states.all fun s => states.all fun t => decide
    (0 < rankReference p q s t ∧
      rankReference p q s t ≤ transferPower p q 3 s t ∧
      transferPower p q 3 s t ≤ 64 * rankReference p q s t)

theorem blockCertificateQuarter : allBlockBounds 1 4 = true := by
  decide

theorem blockCertificateHalf : allBlockBounds 1 2 = true := by
  decide

theorem blockCertificateStress : allBlockBounds 2000 2001 = true := by
  decide

-- The factor 16 from width two is too small after adding a third cube.
theorem widthTwoConstantFails :
    transferPower 1 4 3 .mmm .mmm = 8118801290527096329732096 ∧
    rankReference 1 4 .mmm .mmm = 481344622018560000000000 ∧
    16 * rankReference 1 4 .mmm .mmm < transferPower 1 4 3 .mmm .mmm := by
  decide

-- Removing all three cross-section face factors leaves the first-sign Fourier
-- mode with one-step eigenvalue b^4. Here L=360 and d=180.
def fieldFreeErrorNumerator : Nat := 4682 ^ 720 * 4 ^ 720 - 4683 ^ 720
def fieldFreeErrorDenominator : Nat := 4683 ^ 720 * 4 ^ 720

theorem fieldFreeErrorExceedsBlockEnvelope :
    2 * 63 ^ 60 * fieldFreeErrorDenominator <
      64 ^ 60 * fieldFreeErrorNumerator := by
  decide

theorem fieldFreeDenominatorPositive : 0 < fieldFreeErrorDenominator := by
  decide

#print axioms blockCertificateQuarter
#print axioms blockCertificateHalf
#print axioms blockCertificateStress
#print axioms widthTwoConstantFails
#print axioms fieldFreeErrorExceedsBlockEnvelope
#print axioms fieldFreeDenominatorPositive

end WidthThreeBlock
