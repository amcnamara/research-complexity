import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MarginalChoice

/-- Alternation on one unobserved pair gives exact cancellation. -/
theorem alternating {A : Type*} [Fintype A] (swap : Equiv.Perm A)
    (f : A → ℝ) (h : ∀ a, f (swap a) = -f a) :
    ∑ a, f a = 0 := by
  have hs := Equiv.sum_comp swap f
  simp_rw [h] at hs
  rw [Finset.sum_neg_distrib] at hs
  linarith

/-- The full mask measure can be adjusted simultaneously on all prescribed
    statistics when each signed change pairs with just its own statistic. -/
theorem readout {A I : Type*} [Fintype A] [Fintype I] (q : A → ℝ)
    (change : I → A → ℝ) (step : I → ℝ) (stat : A → ℝ)
    (j : I) (scale : ℝ) (diag : (∑ a, change j a * stat a) = scale)
    (off : ∀ i, i ≠ j → (∑ a, change i a * stat a) = 0) :
    (∑ a, (q a + ∑ i, step i * change i a) * stat a) =
      (∑ a, q a * stat a) + step j * scale := by
  classical
  simp_rw [add_mul, Finset.sum_add_distrib, Finset.sum_mul]
  rw [Finset.sum_comm (s := Finset.univ) (t := Finset.univ)
    (f := fun a i => step i * change i a * stat a)]
  simp_rw [mul_assoc, ← Finset.mul_sum]
  rw [Finset.sum_eq_single j _ (by simp), diag]
  intro i _ hij
  rw [off i hij, mul_zero]

/-- Charge each atom outside the common tight set to an actual completion. -/
theorem outside {A I : Type*} [Fintype A] [Fintype I] (q : A → ℝ)
    (g : I → A → ℝ) (bad : Finset A)
    (hq : ∀ a, 0 ≤ q a) (hg : ∀ i a, 0 ≤ g i a)
    (hw : ∀ a ∈ bad, ∃ i, 1 ≤ g i a) :
    ∑ a ∈ bad, q a ≤ ∑ i, ∑ a, q a * g i a := by
  rw [Finset.sum_comm]
  refine le_trans ?_ (Finset.sum_le_sum_of_subset_of_nonneg
    (Finset.subset_univ bad) (fun a _ _ =>
      Finset.sum_nonneg (fun i _ => mul_nonneg (hq a) (hg i a))))
  apply Finset.sum_le_sum
  intro a ha
  obtain ⟨i, hi⟩ := hw a ha
  exact le_trans (le_mul_of_one_le_right (hq a) hi)
    (Finset.single_le_sum (f := fun j => q a * g j a)
      (fun j _ => mul_nonneg (hq a) (hg j a)) (Finset.mem_univ i))

/-- Change no sign when reading the two controls on Boolean words. -/
theorem controls (s t m h z : ℝ) (hs : s*s = s) (ht : t*t = t) :
    (s+1-t-1)*(s+1-t-2)/2*m + (s+1-t-1)*h + z =
      t*(1-s)*m + (s-t)*h + z := by
  have es : (s*s-s)*m = 0 := by rw [hs, sub_self, zero_mul]
  have et : (t*t-t)*m = 0 := by rw [ht, sub_self, zero_mul]
  linarith

#print axioms alternating
#print axioms readout
#print axioms outside
#print axioms controls
end MarginalChoice
