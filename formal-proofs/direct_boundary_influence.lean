import Lean

namespace DirectSlabInfluence

def bitCount (width bits : Nat) : Nat :=
  ((List.range width).filter fun i => Nat.testBit bits i).length

-- At b = 1/2 the face weights are proportional to 3 and 1.
-- After summing each pair of private signs, its cube factor has weights 5 and 3.
def sideKernel (width difference : Nat) : Nat :=
  (List.range (2 ^ (width + 1))).foldl (fun total sides =>
    let sideFlips := Nat.xor sides (Nat.shiftRight sides 1)
    let odd := bitCount width (Nat.xor difference sideFlips)
    total + 3 ^ (width + 1 - bitCount (width + 1) sides) * 5 ^ (width - odd) * 3 ^ odd) 0

def transfer (width : Nat) (half : Bool) : Array (Array Nat) :=
  let size := 2 ^ width
  if half then
    let states := List.range size
    let kernel := (states.map (sideKernel width)).toArray
    (states.map (fun start =>
      (states.map (fun next =>
        kernel[Nat.xor start next]! * 3 ^ (width - bitCount width next))).toArray)).toArray
  else
    -- At b = 0 all entries are the same positive integer, which cancels.
    (List.replicate size (List.replicate size 1).toArray).toArray

def apply (matrix : Array (Array Nat)) (weights : Array Nat) : Array Nat :=
  matrix.map fun row =>
    (List.range row.size).foldl (fun total i => total + row[i]! * weights[i]!) 0

def propagate (matrix : Array (Array Nat)) (weights : Array Nat) (steps : Nat) : Array Nat :=
  (List.range steps).foldl (fun state _ => apply matrix state) weights

def flipDifference (numerators totals : Array Nat) (start other : Nat) : Lean.Rat :=
  let left := numerators[start]! * totals[other]!
  let right := numerators[other]! * totals[start]!
  let absolute := (Int.ofNat left - Int.ofNat right).natAbs
  Lean.mkRat (Int.ofNat absolute) (totals[start]! * totals[other]!)

def ratMax (a b : Lean.Rat) : Lean.Rat :=
  if a < b then b else a

def influence (width : Nat) (numerators totals : Array Nat) : Lean.Rat :=
  (List.range width).foldl (fun sum source =>
    let largest := (List.range totals.size).foldl (fun best start =>
      let other := Nat.xor start (2 ^ source)
      ratMax best (flipDifference numerators totals start other)) 0
    sum + largest) 0

def targetRows (width : Nat) (half : Bool) : List (List Lean.Rat) :=
  let matrix := transfer width half
  let states := List.range matrix.size
  let free := (List.replicate matrix.size 1).toArray
  let totals := propagate matrix free 4
  [1, 2, 3, 4].map fun depth =>
    let future := propagate matrix free (4 - depth)
    (List.range width).map fun target =>
      let restricted := (states.map fun state =>
        if Nat.testBit state target then 0 else future[state]!).toArray
      influence width (propagate matrix restricted depth) totals

def layerMaxima (width : Nat) (half : Bool) : List Lean.Rat :=
  (targetRows width half).map (fun row => row.foldl ratMax 0)

def widths : List Nat := [1, 2, 3, 4, 5]

def reported : List (List Lean.Rat) := [
  [285708828 /
    6296418373,
   12965328 /
    6296418373,
   589248 /
    6296418373,
   27648 /
    6296418373],
  [815774632870947505173 /
    15035805524447885342035,
   593921684889 /
    216332929065145,
   6012967347 /
    43266585813029,
   1562446764 /
    216332929065145],
  [43786321169142540594015946823 /
    679207442961507201653939813783,
   23310558338841007173340393959 /
    6521930664319364304377055749537,
   1285422076284299076781035009 /
    6521930664319364304377055749537,
   72175750201873805414163057 /
    6521930664319364304377055749537],
  [6893024930637973798746282775125788843205284619568551398590493 /
    104446945177408573939231140712937699387786866121645293719263004,
   116868136408387091215730011307964657 /
    31477531210281165611083354810086213044,
   13109518807896359538656197472840481 /
    62955062420562331222166709620172426088,
   748528645040205578120737424117763 /
    62955062420562331222166709620172426088],
  [1874856074004653247007766214517295456562238397136486408998799728 /
    27756609845816886442732306913099485895614430907095552043408110379,
   78077977358775015363350207859384193901080128361794352859811267 /
    20261199362154678720196427763054701624362350506710001510531059877,
   4449143786265991053236888600101886517066112293976323020081310 /
    20261199362154678720196427763054701624362350506710001510531059877,
   257937752959277895834582916666414119571032708253640738829474 /
    20261199362154678720196427763054701624362350506710001510531059877]]

def ratiosBelowSixPercent (row : List Lean.Rat) : Bool :=
  (row.zip (row.drop 1)).all (fun pair =>
    decide (0 < pair.2 ∧ pair.2 < (3 / 50) * pair.1))

theorem reportedMaxima : widths.map (fun width => layerMaxima width true) = reported := by
  native_decide

theorem sixPercentBound : (widths.map (fun width => layerMaxima width true)).all
    ratiosBelowSixPercent = true := by
  native_decide

theorem zeroParameter : widths.all (fun width =>
    (targetRows width false).all (fun row => row.all (fun value => decide (value = 0)))) = true := by
  native_decide

theorem terminalBelowFloor : (layerMaxima 5 true).getD 3 0 < (1 / 1000 : Lean.Rat) := by
  native_decide

theorem rejectsTerminalFloor : ¬ ((1 / 1000 : Lean.Rat) ≤ (layerMaxima 5 true).getD 3 0) := by
  native_decide

#print axioms reportedMaxima
#print axioms sixPercentBound
#print axioms zeroParameter
#print axioms terminalBelowFloor
#print axioms rejectsTerminalFloor

end DirectSlabInfluence
