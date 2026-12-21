import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SpinLearning
open Finset

/-- On a uniform finite space the restricted numerator squared is bounded
by event size times the second moment numerator. -/
theorem densityLift {ι : Type} (s : Finset ι) (f : ι → ℝ)
    (event : ι → Prop) [DecidablePred event] :
    (∑ i ∈ s, if event i then f i else 0)^2 ≤
    (∑ i ∈ s, f i^2)*(∑ i ∈ s, if event i then (1:ℝ) else 0) := by
  have h := sum_mul_sq_le_sq_mul_sq s f (fun i => if event i then (1:ℝ) else 0)
  simpa [mul_ite, ite_pow] using h

theorem highMass (p : ℝ) (h : 19/20 ≤ p + (1-p)*(9/10)^2) :
    1/2 ≤ p := by linarith

theorem distance (u w m : ℝ) (hi : 9/10 ≤ u) (lo : w ≤ 1/10)
    (bound : (u-w)^2 ≤ 12*m) :
    1/20 ≤ m := by
  have h : (8/10 : ℝ) ≤ u-w := by linarith
  nlinarith

theorem densityExponent :
    (1:ℝ)/1000 - (1/20 - 1/100)^2 = -6/10000 := by ring

theorem jointPass (a b e : ℝ) (small : e ≤ 1/6)
    (geometry : a ≤ 1/8+e) (ratios : b ≤ 3/8) :
    1/3 ≤ 1-a-b := by linarith

theorem referenceBound (p logCap cost logTwo : ℝ)
    (costBound : p*logCap-logTwo ≤ cost) (pos : 0 < logCap) :
    p ≤ (cost+logTwo)/logCap := by
  exact (le_div_iff₀ pos).mpr (by linarith)

#print axioms densityLift
#print axioms highMass
#print axioms distance
#print axioms densityExponent
#print axioms jointPass
#print axioms referenceBound

end SpinLearning
