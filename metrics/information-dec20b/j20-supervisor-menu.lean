import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Defs
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace SensorMenu

/-- Flip one sensor coordinate of the signed cube. -/
theorem cancel {ι : Type} [Fintype ι] (flip : Equiv.Perm ι)
    (w f : ι → ℝ) (neg : ∀ i, w (flip i) = -w i)
    (agree : ∀ i, f (flip i) = f i) : ∑ i, w i * f i = 0 := by
  have h := Equiv.sum_comp flip (fun i => w i * f i)
  simp only [neg, agree, neg_mul, Finset.sum_neg_distrib] at h
  linarith

/-- Tangency at the double threshold leaves only the other saturated letter. -/
theorem exit (x y : ℝ) (h : x + 2*y = 1) (h' : 3*x < 1) :
    1 < 3*y ∧ y + 2*x < 1 := by
  constructor <;> linarith

/-- The two normalized binary split costs differ by a positive amount
    whenever there is a strict second cap, assuming strict convexity. -/
theorem gap (f : ℝ → ℝ) (y z : ℝ)
    (convex : 2 * f ((y+z)/2) < f y + f z) :
    0 < f y + f z - 2 * f ((y+z)/2) := by linarith

#print axioms cancel
#print axioms exit
#print axioms gap
end SensorMenu
