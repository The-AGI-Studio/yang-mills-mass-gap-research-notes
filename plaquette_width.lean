import Lean

namespace PlaquetteWidth

inductive OneState where
  | plus | minus
  deriving DecidableEq

def oneStates : List OneState := [.plus, .minus]

def onePositive : OneState → Bool
  | .plus => true
  | .minus => false

def oneFaceWeight (positive : Bool) : Nat := if positive then 3 else 1

def oneLongitudinal (s t : OneState) : Nat :=
  if onePositive s == onePositive t then 17 else 15

def oneTransfer (s t : OneState) : Nat :=
  oneFaceWeight (onePositive t) * oneLongitudinal s t

def oneSum (f : OneState → Nat) : Nat :=
  oneStates.foldl (fun total state => total + f state) 0

def onePower : Nat → OneState → OneState → Nat
  | 0, s, t => if s = t then 1 else 0
  | n + 1, s, t => oneSum (fun middle => onePower n s middle * oneTransfer middle t)

def onePlusWeight (n : Nat) (s : OneState) : Nat := onePower n s .plus
def oneTotal (n : Nat) (s : OneState) : Nat := oneSum (onePower n s)

inductive ThreeState where
  | ppp | ppm | pmp | pmm | mpp | mpm | mmp | mmm
  deriving DecidableEq

def threeStates : List ThreeState := [.ppp, .ppm, .pmp, .pmm, .mpp, .mpm, .mmp, .mmm]

def firstPositive : ThreeState → Bool
  | .ppp | .ppm | .pmp | .pmm => true
  | .mpp | .mpm | .mmp | .mmm => false

def secondPositive : ThreeState → Bool
  | .ppp | .ppm | .mpp | .mpm => true
  | .pmp | .pmm | .mmp | .mmm => false

def thirdPositive : ThreeState → Bool
  | .ppp | .pmp | .mpp | .mmp => true
  | .ppm | .pmm | .mpm | .mmm => false

def sign (same : Bool) : Int := if same then 1 else -1

def threeLongitudinal (s t : ThreeState) : Nat :=
  let x := sign (firstPositive s == firstPositive t)
  let y := sign (secondPositive s == secondPositive t)
  let z := sign (thirdPositive s == thirdPositive t)
  let raw : Int := 2 ^ 10 + 2 ^ 6 * (x + y + z) + 2 ^ 4 * (x * y + y * z) +
    2 ^ 2 * (x * z + x * y * z)
  raw.toNat

def threeTransfer (s t : ThreeState) : Nat :=
  oneFaceWeight (firstPositive t) * oneFaceWeight (secondPositive t) *
    oneFaceWeight (thirdPositive t) * threeLongitudinal s t

def threeSum (f : ThreeState → Nat) : Nat :=
  threeStates.foldl (fun total state => total + f state) 0

def threePower : Nat → ThreeState → ThreeState → Nat
  | 0, s, t => if s = t then 1 else 0
  | n + 1, s, t => threeSum (fun middle => threePower n s middle * threeTransfer middle t)

def threePlusWeight (n : Nat) (s : ThreeState) : Nat :=
  threeSum (fun target => if secondPositive target then threePower n s target else 0)

def threeTotal (n : Nat) (s : ThreeState) : Nat := threeSum (threePower n s)

def threeRowBetween (n : Nat) (s : ThreeState) : Bool := decide
  (0 < threeTotal n s ∧
   threePlusWeight n .pmp * threeTotal n s ≤ threePlusWeight n s * threeTotal n .pmp ∧
   threePlusWeight n s * threeTotal n .ppp ≤ threePlusWeight n .ppp * threeTotal n s)

def allThreeRowsBetween (n : Nat) : Bool := threeStates.all (threeRowBetween n)

theorem onePlaquetteDiameters :
    (onePlusWeight 1 .plus * oneTotal 1 .minus -
        onePlusWeight 1 .minus * oneTotal 1 .plus) * 341 =
      16 * oneTotal 1 .plus * oneTotal 1 .minus ∧
    (onePlusWeight 2 .plus * oneTotal 2 .minus -
        onePlusWeight 2 .minus * oneTotal 2 .plus) * 90037 =
      192 * oneTotal 2 .plus * oneTotal 2 .minus := by
  decide

theorem threePlaquetteDiameters :
    allThreeRowsBetween 1 = true ∧ allThreeRowsBetween 2 = true ∧
    (threePlusWeight 1 .ppp * threeTotal 1 .pmp -
        threePlusWeight 1 .pmp * threeTotal 1 .ppp) * 58483 =
      3267 * threeTotal 1 .ppp * threeTotal 1 .pmp ∧
    (threePlusWeight 2 .ppp * threeTotal 2 .pmp -
        threePlusWeight 2 .pmp * threeTotal 2 .ppp) * 628544427 =
      1817323 * threeTotal 2 .ppp * threeTotal 2 .pmp := by
  decide

theorem wideningChangesLocalDiameter :
    16 * 58483 < 3267 * 341 := by
  decide

theorem widthThreeRetainsLargerFraction :
    1817323 * 58483 * 90037 * 16 >
      192 * 341 * 628544427 * 3267 := by
  decide

def stateOfSign (positive : Bool) : OneState := if positive then .plus else .minus

def independentTransfer (s t : ThreeState) : Nat :=
  oneTransfer (stateOfSign (firstPositive s)) (stateOfSign (firstPositive t)) *
    oneTransfer (stateOfSign (secondPositive s)) (stateOfSign (secondPositive t)) *
    oneTransfer (stateOfSign (thirdPositive s)) (stateOfSign (thirdPositive t))

def independentTotal (s : ThreeState) : Nat := threeSum (independentTransfer s)

def independentPlusWeight (s : ThreeState) : Nat :=
  threeSum (fun t => if secondPositive t then independentTransfer s t else 0)

def sameCentralProbability (s : ThreeState) : Bool := decide
  (0 < independentTotal s ∧
   independentPlusWeight s * oneTotal 1 (stateOfSign (secondPositive s)) =
     onePlusWeight 1 (stateOfSign (secondPositive s)) * independentTotal s)

theorem independentProjection :
    threeStates.all sameCentralProbability = true ∧
    (17 * 62 - 45 * 22) * 341 = 16 * 22 * 62 := by
  decide

theorem wholeCrossSectionCanChangeMore :
    independentTransfer .ppp .ppp * 22 ^ 3 = 17 ^ 3 * independentTotal .ppp ∧
    independentTransfer .mmm .ppp * 62 ^ 3 = 45 ^ 3 * independentTotal .mmm ∧
    (17 ^ 3 * 62 ^ 3 - 45 ^ 3 * 22 ^ 3) * 341 >
      16 * 22 ^ 3 * 62 ^ 3 := by
  decide

#print axioms onePlaquetteDiameters
#print axioms threePlaquetteDiameters
#print axioms wideningChangesLocalDiameter
#print axioms widthThreeRetainsLargerFraction
#print axioms independentProjection
#print axioms wholeCrossSectionCanChangeMore

end PlaquetteWidth
