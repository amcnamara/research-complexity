import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Algebra of a single exceptional factor in the product construction. -/
namespace ProductLift
open Finset

def norm4 (x y z w : ℝ) := x^2+y^2+z^2+w^2

theorem carry (a b c d e f g h : ℝ) :
    norm4 (a*e-b*f-c*g-d*h) (a*f+b*e+c*h-d*g)
      (a*g-b*h+c*e+d*f) (a*h+b*g-c*f+d*e)
    = norm4 a b c d * norm4 e f g h := by
  unfold norm4
  ring

theorem coefficient (t d r h : ℝ) (ht : 0 ≤ t) (hh : 0 ≤ h) (hd : -h*r ≤ d) :
    0 ≤ h*(r+t)+d := by
  linarith [mul_nonneg hh ht]

variable {ι : Type} [Fintype ι] [DecidableEq ι]

/-- All ordinary factors use A + t B. Only one factor ever needs A - r B. -/
theorem node (a b : ι → ℝ) (t d r h : ℝ) :
    (∑ j, (h * (a j - r * b j) + (h*(r+t)+d) * b j) *
      ∏ l ∈ univ.erase j, (a l + t * b l)) =
    (Fintype.card ι : ℝ) * h * (∏ l, (a l + t * b l)) +
      d * ∑ j, b j * ∏ l ∈ univ.erase j, (a l + t * b l) := by
  rw [show (Fintype.card ι : ℝ) * h * (∏ l, (a l + t * b l)) =
      ∑ _j : ι, h * (∏ l, (a l + t * b l)) by simp [mul_assoc]]
  rw [Finset.mul_sum, ← sum_add_distrib]
  refine sum_congr rfl ?_
  intro j hj
  rw [← mul_prod_erase _ (fun l => a l + t * b l) hj]
  ring

#print axioms carry
#print axioms coefficient
#print axioms node
end ProductLift
