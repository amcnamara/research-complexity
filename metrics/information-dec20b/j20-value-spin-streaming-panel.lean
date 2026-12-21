import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace StreamingPanel
open Finset

/-- Having canceled p-2j in the successive binomial ratio. -/
theorem ratio (p j : ℝ) (hp : 2 ≤ p) (hj : 0 ≤ j) :
    p-2*j-1 ≤ (p-1)*(2*j+1) := by
  nlinarith

theorem normDrift (a x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (hl : x ≤ a) (hu : y ≤ a) : |x-y| ≤ a := by
  exact abs_le.mpr ⟨by linarith, by linarith⟩

theorem squaredBlock (a z l : ℝ) :
    (a*l-a*z)^2 ≤ 2*a^2*(l^2+z^2) := by
  have hs := sq_nonneg (a*l+a*z)
  linarith

/-- Trace-square drift is canceled by the simultaneous mixed update. -/
theorem budget (v w tr mixed d : ℝ) (h : mixed = d-tr) :
    v/2 + (2*w+2*tr)/4 + mixed/2 - (v+w)/2 = d/2 := by
  rw [h]
  ring

theorem total {ι : Type} (s : Finset ι) (d y : ι → ℝ) (a : ℝ)
    (hb : ∀ i ∈ s, |d i| ≤ a*y i) :
    (∑ i ∈ s, |d i|/2) ≤ a/2*(∑ i ∈ s, y i) := by
  rw [mul_sum]
  refine sum_le_sum fun i hi => ?_
  linarith [hb i hi]

#print axioms ratio
#print axioms normDrift
#print axioms squaredBlock
#print axioms budget
#print axioms total
end StreamingPanel
