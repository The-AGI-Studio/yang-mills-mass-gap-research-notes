import Lean.Data.Rat

namespace PlaquetteInfluence

def signedSum (base delta : Nat) (agree : Bool) : Nat :=
  if agree then base + delta else base - delta

def bondWeight (p q : Nat) (fixedPlus agree : Bool) : Nat :=
  if fixedPlus then (q + p) * signedSum (q ^ 2) (p ^ 2) agree
  else 2 * signedSum (q ^ 3) (p ^ 3) agree

def sideWeight (p q width start : Nat) (fixedPlus : Option Nat) : Nat :=
  let (plus, minus) := (List.range width).foldl (fun (weights : Nat × Nat) site =>
    let same := !start.testBit site
    let agree := bondWeight p q (fixedPlus == some site) same
    let disagree := bondWeight p q (fixedPlus == some site) (!same)
    ((q + p) * (agree * weights.1 + disagree * weights.2),
     (q - p) * (disagree * weights.1 + agree * weights.2))) (q + p, q - p)
  plus + minus

def marginal (p q width target start : Nat) : Lean.Rat :=
  Lean.mkRat (Int.ofNat (sideWeight p q width start (some target)))
    (sideWeight p q width start none)

def absoluteDifference (left right : Lean.Rat) : Lean.Rat :=
  if left < right then right - left else left - right

def influence (p q width target source : Nat) : Lean.Rat :=
  let differences := (List.range (2 ^ width)).map (fun start =>
    absoluteDifference (marginal p q width target start)
      (marginal p q width target (start ^^^ (2 ^ source))))
  differences.foldl (fun best next => if best < next then next else best) 0

def weakRow : List Lean.Rat := (List.range 3).map (influence 1 2 3 1)
def strongRow : List Lean.Rat := (List.range 5).map (influence 31 32 5 2)

def rowSum (row : List Lean.Rat) : Lean.Rat := row.foldl (· + ·) 0

theorem weakDenominatorsPositive :
    (List.range 8).all (fun start => decide (0 < sideWeight 1 2 3 start none)) = true := by
  decide

theorem strongDenominatorsPositive :
    (List.range 32).all (fun start => decide (0 < sideWeight 31 32 5 start none)) = true := by
  decide

theorem weakExactInfluences :
    weakRow = [792 / 154013, 3267 / 58483, 792 / 154013] ∧
      rowSum weakRow = 2557071 / 38657263 := by
  decide

theorem weakBelowAnalyticBound :
    rowSum weakRow < 20 / 63 ∧ (20 / 63 : Lean.Rat) < 1 := by
  rw [weakExactInfluences.2]
  decide

set_option maxRecDepth 2048 in
set_option maxHeartbeats 1000000 in
theorem strongViolatesContraction : (11 / 10 : Lean.Rat) < rowSum strongRow := by
  decide

theorem independentDiagonal :
    influence 31 32 1 0 0 = 968381956096 / 4861454283521 ∧
      influence 31 32 1 0 0 < 1 := by
  decide

#print axioms weakDenominatorsPositive
#print axioms strongDenominatorsPositive
#print axioms weakExactInfluences
#print axioms weakBelowAnalyticBound
#print axioms strongViolatesContraction
#print axioms independentDiagonal

end PlaquetteInfluence
