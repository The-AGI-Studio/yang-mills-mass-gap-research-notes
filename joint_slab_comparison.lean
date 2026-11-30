import Lean.Data.Rat

namespace JointSlabComparison

structure ShapeCase where
  width : Nat
  layers : Nat
  steps : Nat
  grid : Nat

def failingCase : ShapeCase := ⟨2, 4, 4, 100⟩
def twoLayerControl : ShapeCase := ⟨1, 2, 1, 10⟩

def cases : List ShapeCase := [
  ⟨1, 1, 0, 10⟩,
  ⟨1, 2, 1, 10⟩,
  ⟨2, 1, 0, 10⟩,
  ⟨1, 3, 2, 10⟩,
  ⟨3, 1, 0, 10⟩,
  ⟨1, 4, 2, 10⟩,
  ⟨2, 2, 2, 10⟩,
  ⟨4, 1, 0, 10⟩,
  ⟨1, 5, 2, 10⟩,
  ⟨5, 1, 0, 10⟩,
  ⟨1, 6, 2, 10⟩,
  ⟨2, 3, 4, 100⟩,
  ⟨3, 2, 2, 10⟩,
  ⟨6, 1, 0, 10⟩,
  ⟨1, 7, 2, 10⟩,
  ⟨7, 1, 0, 10⟩,
  ⟨1, 8, 2, 10⟩,
  failingCase,
  ⟨4, 2, 4, 100⟩,
  ⟨8, 1, 0, 10⟩]

def stride (width : Nat) : Nat := 2 * width + 1

def factors (width layers : Nat) : List (List Nat) :=
  ((List.range layers).map (fun layer =>
    (List.range width).map (fun column =>
      let base := layer * stride width
      let current := [base + column, base + width + column, base + width + column + 1]
      if layer = 0 then current else current ++ [base - stride width + column]))).join

def applyScaled (shape : ShapeCase) (values : List Nat) : List Nat :=
  let cubes := factors shape.width shape.layers
  (List.range (stride shape.width * shape.layers)).map (fun site =>
    let touching := cubes.filter (fun cube => cube.contains site)
    let neighbors := touching.join.filter (fun other => other != site)
    let coefficient := if touching.length = 1 then 52 else 63
    coefficient * neighbors.foldl (fun total other => total + values.getD other 0) 0)

def witness (shape : ShapeCase) : List Nat :=
  let ones := List.replicate (stride shape.width * shape.layers) 1
  let power := (List.range shape.steps).foldl (fun values _ => applyScaled shape values) ones
  let top := power.foldl max 0
  power.map (fun value => (shape.grid * value + top / 2) / top)

def anyShapeSame (left right : ShapeCase) : Bool :=
  left.width == right.width && left.layers == right.layers

def allRectangles : List (Nat × Nat) :=
  ((List.range 8).map (fun n =>
    let cubes := n + 1
    ((List.range cubes).map (fun k => k + 1)).filterMap (fun width =>
      if cubes % width = 0 then some (width, cubes / width) else none))).join

def decreases (shape : ShapeCase) : Bool :=
  let values := witness shape
  let applied := applyScaled shape values
  values.all (fun value => 0 < value) &&
    (values.zip applied).all (fun entry => entry.2 < 273 * entry.1)

def increases (shape : ShapeCase) : Bool :=
  let values := witness shape
  let applied := applyScaled shape values
  values.all (fun value => 0 < value) &&
    (values.zip applied).all (fun entry => 273 * entry.1 < entry.2)

def halfConditional (favorable adverse : Nat) : Lean.Rat :=
  let positive := 3 * 5 ^ favorable * 3 ^ adverse
  let negative := 3 ^ favorable * 5 ^ adverse
  Lean.mkRat (Int.ofNat positive) (positive + negative)

theorem rectanglesCovered :
    cases.map (fun shape => (shape.width, shape.layers)) = allRectangles := by
  decide

theorem halfStrengthCoefficients :
    halfConditional 1 0 - halfConditional 0 1 = 4 / 21 ∧
    halfConditional 1 1 - halfConditional 0 2 = 3 / 13 ∧
    halfConditional 2 0 - halfConditional 1 1 = 1 / 7 ∧
    (1 / 7 : Lean.Rat) < 3 / 13 ∧
    (273 : Lean.Rat) * (4 / 21) = 52 ∧ (273 : Lean.Rat) * (3 / 13) = 63 := by
  decide

set_option maxRecDepth 10000 in
set_option maxHeartbeats 4000000 in
theorem halfStrengthPassesOtherRectangles :
    (cases.filter (fun shape => !anyShapeSame shape failingCase)).all decreases = true := by
  decide

set_option maxRecDepth 10000 in
theorem halfStrengthFailure : increases failingCase = true := by
  decide

set_option maxRecDepth 10000 in
theorem halfStrengthFailureMargin :
    ((witness failingCase).zip (applyScaled failingCase (witness failingCase))).foldl
      (fun lo entry => min lo (entry.2 - 273 * entry.1)) 273 = 13 := by
  decide

set_option maxRecDepth 10000 in
theorem plainRowSumFailsEarlier :
    (applyScaled twoLayerControl (List.replicate 6 1)).foldl max 0 = 315 ∧
    ((witness twoLayerControl).zip (applyScaled twoLayerControl (witness twoLayerControl))).all
      (fun entry => 63 * entry.2 ≤ 52 * 273 * entry.1) = true := by
  decide

theorem weakConstants :
    let b : Lean.Rat := 1 / 4
    let beta := 6 * b * b
    beta = 3 / 8 ∧ 2 * b * b / (1 - beta) = 1 / 5 := by
  decide

#print axioms rectanglesCovered
#print axioms halfStrengthCoefficients
#print axioms halfStrengthPassesOtherRectangles
#print axioms halfStrengthFailure
#print axioms halfStrengthFailureMargin
#print axioms plainRowSumFailsEarlier
#print axioms weakConstants

end JointSlabComparison
