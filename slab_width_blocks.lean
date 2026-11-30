import Lean.Data.Rat

namespace SlabWidthBlocks

def bit (mask index : Nat) : Nat := (mask / 2 ^ index) % 2

def xorMask (left right : Nat) : Nat :=
  (List.range 4).foldl (fun out i => out + (bit left i + bit right i) % 2 * 2 ^ i) 0

def overlapParity (state flags : Nat) : Nat :=
  (List.range 4).foldl (fun sum i => sum + bit state i * bit flags i) 0 % 2

-- The four factors meeting the left block of the second layer.
def localMasks : List Nat := [13, 10, 1, 2]

def localWeights (boundary : Nat) : List Nat :=
  (List.range 16).map (fun state =>
    let faceWeight := 3 ^ (4 - (List.range 4).foldl (fun n i => n + bit state i) 0)
    ((List.range 4).zip localMasks).foldl
      (fun w item => w * (if (overlapParity state item.2 + bit boundary item.1) % 2 = 0
                         then 5 else 3)) faceWeight)

def totalVariation (a b : List Nat) : Lean.Rat :=
  let za := a.foldl Nat.add 0
  let zb := b.foldl Nat.add 0
  let numerator := (a.zip b).foldl (fun sum w =>
    let x := w.1 * zb
    let y := w.2 * za
    sum + (x - y) + (y - x)) 0
  Lean.mkRat (Int.ofNat numerator) (2 * za * zb)

def largest (values : List Lean.Rat) : Lean.Rat :=
  values.foldl (fun best value => if best < value then value else best) 0

def maxDistance (variations contexts : List Nat) : Lean.Rat :=
  let laws := ((List.range 16).map localWeights).toArray
  let law := fun mask => laws.getD mask []
  let pairs := (variations.map (fun a =>
    (variations.filter (fun b => a < b)).map (fun b => (a,b)))).join
  let distances := (pairs.map (fun (a,b) => contexts.map (fun k =>
    totalVariation (law (xorMask a k)) (law (xorMask b k))))).join
  largest distances

def sharedRow : List Lean.Rat := [
  maxDistance [0,1,2,3] [0,2,4,6,8,10,12,14],
  maxDistance [0,2] (List.range 16),
  maxDistance [0,4,8,12] [0,1,2,3,8,9,10,11],
  maxDistance [0,8] (List.range 16)
]

set_option maxRecDepth 10000 in
set_option maxHeartbeats 4000000 in
theorem fourInfluences :
    sharedRow = [13361 / 41984, 8507 / 34528, 9261 / 31744, 817 / 3808] := by
  decide

theorem sharedRowFails :
    sharedRow.foldl (· + ·) 0 = 44741062841 / 41778603776 ∧
    (1 : Lean.Rat) < 44741062841 / 41778603776 := by
  rw [fourInfluences]
  decide

-- The exhaustive Python enumeration supplies the two fixed-block tables.
def fixed3 : List (List Lean.Rat) := [
  [0, 8507 / 34528, 9261 / 31744, 817 / 3808, 0, 0, 0, 0],
  [143 / 697, 0, 0, 143 / 697, 0, 0, 0, 0],
  [13361 / 41984, 0, 0, 8507 / 34528, 9261 / 31744, 817 / 3808, 0, 0],
  [143 / 697, 799 / 3201, 143 / 697, 0, 0, 143 / 697, 0, 0],
  [0, 0, 13361 / 41984, 0, 0, 8507 / 34528, 9261 / 31744, 817 / 3808],
  [0, 0, 143 / 697, 799 / 3201, 143 / 697, 0, 0, 143 / 697],
  [0, 0, 0, 0, 184 / 611, 0, 0, 1216 / 5109],
  [0, 0, 0, 0, 51 / 253, 52 / 209, 51 / 253, 0]
]

def fixed4 : List (List Lean.Rat) := [
  [0, 8507 / 34528, 9261 / 31744, 817 / 3808, 0, 0, 0, 0],
  [22304 / 107821, 0, 0, 64407 / 222413, 0, 0, 0, 0],
  [13361 / 41984, 0, 0, 8507 / 34528, 9261 / 31744, 817 / 3808, 0, 0],
  [22304 / 107821, 115121 / 376664, 22304 / 107821, 0, 0, 64407 / 222413, 0, 0],
  [0, 0, 13361 / 41984, 0, 0, 8507 / 34528, 9261 / 31744, 817 / 3808],
  [0, 0, 22304 / 107821, 115121 / 376664, 22304 / 107821, 0, 0, 64407 / 222413],
  [0, 0, 0, 0, 184 / 611, 0, 0, 1216 / 5109],
  [0, 0, 0, 0, 1927 / 9513, 7183 / 24702, 1927 / 9513, 0]
]

def weights : List Nat := [32,21,50,41,46,47,24,31]

def ofNat (n : Nat) : Lean.Rat := Lean.mkRat (Int.ofNat n) 1

def bound (matrix : List (List Lean.Rat)) (v : List Nat) : Lean.Rat :=
  largest ((matrix.zip v).map (fun (row, self) =>
    (row.zip v).foldl (fun sum (entry, other) => sum + entry * ofNat other) 0 / ofNat self))

theorem weightsPositive :
    weights.length = 8 ∧ weights.all (fun w => 0 < w) = true := by
  decide

theorem fixedPlain :
    bound fixed3 (List.replicate 8 1) = 44741062841 / 41778603776 ∧
    bound fixed4 (List.replicate 8 1) = 44741062841 / 41778603776 := by
  decide

theorem fixedWeighted :
    bound fixed3 weights = 3437929916611 / 3843631547392 ∧
    bound fixed4 weights = 1696099365632545 / 1879902252186616 ∧
    (3437929916611 / 3843631547392 : Lean.Rat) < 91 / 100 ∧
    (1696099365632545 / 1879902252186616 : Lean.Rat) < 91 / 100 := by
  decide

theorem fullLayerRows :
    let w2 : Lean.Rat := 6214 / 20881 + 3057 / 10598
    let w3 : Lean.Rat := 169889 / 457736 + 7506299 / 23551326
    let w4 : Lean.Rat := 1493311223 / 3523809152 + 15130143789 / 40689545536
    w2 = 18527027 / 31613834 ∧ w3 = 3718507250939 / 5390144878968 ∧
    w4 = 1782467096288007929 / 2240346764851211648 ∧ w2 < w3 ∧ w3 < w4 ∧ w4 < 1 := by
  decide

#print axioms fourInfluences
#print axioms sharedRowFails
#print axioms weightsPositive
#print axioms fixedPlain
#print axioms fixedWeighted
#print axioms fullLayerRows

end SlabWidthBlocks
