import Lean.Data.Rat

namespace CouplingUnits

def matrixSize : Lean.Rat := 2
def dimension : Lean.Rat := 4

def wilsonTraceFactor : Lean.Rat := 1 / matrixSize
def latticeTraceFactor : Lean.Rat := matrixSize
def conversionFactor : Lean.Rat := 1 / (matrixSize * matrixSize)
def convert (wilsonBeta : Lean.Rat) : Lean.Rat := conversionFactor * wilsonBeta

def latticeThreshold : Lean.Rat := 1 / (16 * (dimension - 1))
def wilsonThreshold : Lean.Rat := latticeThreshold / conversionFactor

-- This is the margin on the nonnegative branch of the lattice coupling.
def margin (latticeBeta : Lean.Rat) : Lean.Rat :=
  matrixSize / 2 - 8 * matrixSize * (dimension - 1) * latticeBeta

theorem traceFactors :
    wilsonTraceFactor = 1 / 2 ∧
    latticeTraceFactor = 2 ∧
    conversionFactor = 1 / 4 := ⟨rfl, rfl, rfl⟩

theorem convertedTrace (wilsonBeta : Lean.Rat) :
    wilsonTraceFactor * wilsonBeta =
      (latticeTraceFactor * conversionFactor) * wilsonBeta := rfl

theorem convertedThreshold :
    latticeThreshold = 1 / 48 ∧
    wilsonThreshold = 1 / 12 ∧
    convert wilsonThreshold = latticeThreshold := ⟨rfl, rfl, rfl⟩

theorem strictBoundaryFails :
    margin (convert wilsonThreshold) = 0 ∧
    ¬ (convert wilsonThreshold < latticeThreshold) ∧
    convert (1 / 24) < latticeThreshold ∧
    latticeThreshold < convert (1 / 6) := by decide

def goodMargin : Lean.Rat := margin (convert (1 / 16))
def badMargin : Lean.Rat := margin ((1 / 16) / matrixSize)

theorem missingFactorFlipsSign :
    goodMargin = 1 / 4 ∧ badMargin = -(1 / 2) ∧
    0 < goodMargin ∧ badMargin < 0 :=
  ⟨rfl, rfl, rfl, rfl⟩

#print axioms traceFactors
#print axioms convertedTrace
#print axioms convertedThreshold
#print axioms strictBoundaryFails
#print axioms missingFactorFlipsSign

end CouplingUnits
