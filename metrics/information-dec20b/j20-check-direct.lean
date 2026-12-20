import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DirectReview
open Finset

/-- Product target densities rounded downward in [0,1] after rescaling. -/
theorem roundProd {ι : Type*} (s : Finset ι) (f g : ι → ℝ) (h : ℝ)
    (cap : ∀ i, f i ≤ 1)
    (hg : ∀ i, 0 ≤ g i) (le : ∀ i, g i ≤ f i)
    (step : ∀ i, f i - g i ≤ h) :
    (∏ i ∈ s, f i) - (∏ i ∈ s, g i) ≤ s.card*h := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert i s hi ih =>
    have small : (∏ j ∈ s, g j) ≤ 1 := by
      simpa using prod_le_prod (s := s) (fun j _ => hg j) (fun j _ => (le j).trans (cap j))
    have pos : (∏ j ∈ s, g j) ≤ ∏ j ∈ s, f j :=
      prod_le_prod (fun j _ => hg j) (fun j _ => le j)
    have l := mul_le_of_le_one_left (sub_nonneg.mpr pos) (cap i)
    have r := mul_le_of_le_one_right (sub_nonneg.mpr (le i)) small
    rw [prod_insert hi, prod_insert hi, card_insert_of_not_mem hi, Nat.cast_add, Nat.cast_one]
    linarith only [l, r, ih, step i]

/-- The two price repairs use separate per-branch inequalities. -/
theorem repair (R t : ℝ) (hR : 0 ≤ R) :
    (1-t)*((1+t)*R) ≤ R ∧ (1-2*t)*((1+2*t)*R) ≤ R := by
  constructor <;> nlinarith [mul_nonneg (sq_nonneg t) hR]

#print axioms roundProd
#print axioms repair
end DirectReview
