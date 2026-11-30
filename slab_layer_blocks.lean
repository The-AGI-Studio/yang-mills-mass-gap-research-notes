import Lean.Data.Rat

namespace SlabLayerBlocks

def signs (mask index : Nat) : Nat :=
  (mask / 2 ^ index) % 2

def face (parity plus minus : Nat) : Nat :=
  if parity % 2 = 0 then plus else minus

def weight (p q left : Nat) (right : Option Nat) (state : Nat) : Nat :=
  let localWeight := (List.range 5).foldl
    (fun v index => v * face (signs state index) (q + p) (q - p)) 1
  (List.range 2).foldl (fun value column =>
    let sectionBit := signs state column
    let parity := signs left column + sectionBit + signs state (column + 2) + signs state (column + 3)
    let incoming := face parity (q*q + p*p) (q*q - p*p)
    let outgoing := match right with
      | none => 1
      | some mask => face (signs mask column + sectionBit) (q*q + p*p) (q*q - p*p)
    value * incoming * outgoing) localWeight

def weights (p q left : Nat) (right : Option Nat) : List Nat :=
  (List.range 32).map (weight p q left right)

def totalVariation (a b : List Nat) : Lean.Rat :=
  let za := a.foldl Nat.add 0
  let zb := b.foldl Nat.add 0
  let numerator := (a.zip b).foldl (fun acc w =>
    let x := w.1 * zb
    let y := w.2 * za
    acc + (x - y) + (y - x)) 0
  Lean.mkRat (Int.ofNat numerator) (2 * za * zb)

def boundaryPairs : List (Nat × Nat) :=
  ((List.range 4).map (fun i =>
    ((List.range 4).filter (fun j => i < j)).map (fun j => (i, j)))).join

def withNeighbor (p q : Nat) (varyLeft : Bool) : List Lean.Rat :=
  let boundary := List.range 4
  let row := fun i => (boundary.map (fun j => weights p q i (some j))).toArray
  let laws := (boundary.map row).toArray
  let law := fun i j => (laws.getD i #[]).getD j []
  (boundaryPairs.map (fun (a,b) =>
    boundary.map (fun fixed =>
      if varyLeft then totalVariation (law a fixed) (law b fixed)
      else totalVariation (law fixed a) (law fixed b)))).join

def atEnd (p q : Nat) : List Lean.Rat :=
  let laws := ((List.range 4).map (fun left => weights p q left none)).toArray
  boundaryPairs.map (fun (a,b) => totalVariation (laws.getD a []) (laws.getD b []))

def largest (values : List Lean.Rat) : Lean.Rat :=
  values.foldl (fun best value => if best < value then value else best) 0

def maxLeft : Lean.Rat := largest (withNeighbor 1 2 true)
def maxRight : Lean.Rat := largest (withNeighbor 1 2 false)
def maxEnd : Lean.Rat := largest (atEnd 1 2)

theorem comparisonCounts :
    boundaryPairs.length = 6 ∧ (withNeighbor 1 2 true).length = 24 ∧
    (withNeighbor 1 2 false).length = 24 ∧ (atEnd 1 2).length = 6 := by
  decide

set_option maxRecDepth 10000 in
set_option maxHeartbeats 4000000 in
theorem leftMaximum : maxLeft = 6214 / 20881 := by
  decide

set_option maxRecDepth 10000 in
set_option maxHeartbeats 4000000 in
theorem rightMaximum : maxRight = 3057 / 10598 := by
  decide

set_option maxRecDepth 10000 in
set_option maxHeartbeats 4000000 in
theorem endMaximum : maxEnd = 892 / 3133 := by
  decide

theorem rowContraction :
    maxLeft + maxRight = 18527027 / 31613834 ∧
    maxRight ≤ 18527027 / 31613834 ∧ maxEnd ≤ 18527027 / 31613834 ∧
    (18527027 / 31613834 : Lean.Rat) < 1 := by
  rw [leftMaximum, rightMaximum, endMaximum]
  decide

set_option maxRecDepth 10000 in
set_option maxHeartbeats 4000000 in
theorem zeroControl :
    largest (withNeighbor 0 1 true) = 0 ∧ largest (withNeighbor 0 1 false) = 0 ∧
    largest (atEnd 0 1) = 0 := by
  decide

#print axioms comparisonCounts
#print axioms leftMaximum
#print axioms rightMaximum
#print axioms endMaximum
#print axioms rowContraction
#print axioms zeroControl

end SlabLayerBlocks
