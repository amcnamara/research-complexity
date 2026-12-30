import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OutsideSwitches
open Finset

/-- Extend the selected forms' bound to a form with bounded basis coefficients. -/
theorem interpolate {ι : Type} [Fintype ι] (a v : ι → ℝ) (U : ℝ)
    (ha : ∀ i, |a i| ≤ 1) (hv : ∀ i, |v i| ≤ U) :
    |∑ i, a i * v i| ≤ Fintype.card ι * U := by
  refine (abs_sum_le_sum_abs _ _).trans ?_
  calc
    _ ≤ ∑ _ : ι, U := by
      apply sum_le_sum
      intro i _
      rw [abs_mul]
      exact (mul_le_of_le_one_left (abs_nonneg _) (ha i)).trans (hv i)
    _ = _ := by simp

/-- The two estimates on the interpolant suffice for every signed column.
The response vector v is taken on the common row basis. -/
theorem transfer {ι κ : Type} [Fintype ι] [Fintype κ]
    (f g z u : ι → ℝ) (x y v : κ → ℝ) (K H M : ℝ)
    (hz : ∀ i, |z i| ≤ K * f i)
    (hy : ∀ j, |x j - y j| ≤ H) (hv : ∀ j, |v j| ≤ M)
    (split : (∑ i, g i * u i) = (∑ i, z i * u i) + ∑ j, (x j - y j) * v j) :
    |∑ i, g i * u i| ≤ K * (∑ i, f i * |u i|) + Fintype.card κ * (H * M) := by
  rw [split]
  refine (abs_add_le _ _).trans (add_le_add ?_ ?_)
  · refine (abs_sum_le_sum_abs _ _).trans ?_
    rw [mul_sum]
    apply sum_le_sum
    intro i _
    rw [abs_mul, ← mul_assoc]
    exact mul_le_mul_of_nonneg_right (hz i) (abs_nonneg _)
  · refine (abs_sum_le_sum_abs _ _).trans ?_
    calc
      _ ≤ ∑ _ : κ, H * M := by
        apply sum_le_sum
        intro j _
        rw [abs_mul]
        exact mul_le_mul (hy j) (hv j) (abs_nonneg _) ((abs_nonneg _).trans (hy j))
      _ = _ := by simp

/-- A small response on the active row and transfer to two others
force the two integer pivot entries to agree. -/
theorem pivot (a b c : ℝ) (i j : ℤ)
    (hb : |b| ≤ 1 / 4) (hc : |c| ≤ 1 / 4)
    (diff : (i : ℝ) - (j : ℝ) = (b - a) - (c - a)) : i = j := by
  rw [abs_le] at hb hc
  rcases lt_trichotomy i j with h | h | h
  · have ij : (i : ℝ) + 1 ≤ (j : ℝ) := by exact_mod_cast (show i + 1 ≤ j by omega)
    linarith
  · exact h
  · have ji : (j : ℝ) + 1 ≤ (i : ℝ) := by exact_mod_cast (show j + 1 ≤ i by omega)
    linarith

/-- Two columns of equal total payment can move at most twice that amount. -/
theorem variation {ι : Type} [Fintype ι] (f s t : ι → ℝ) (loss : ℝ)
    (hf : ∀ i, 0 ≤ f i) (hs : ∀ i, 0 ≤ s i) (ht : ∀ i, 0 ≤ t i)
    (paidS : ∑ i, f i * s i = loss) (paidT : ∑ i, f i * t i = loss) :
    ∑ i, f i * |s i - t i| ≤ 2 * loss := by
  rw [two_mul, ← paidS]
  conv => rhs; rhs; rw [paidS, ← paidT]
  rw [← sum_add_distrib]
  apply sum_le_sum
  intro i _
  rw [← mul_add]
  apply mul_le_mul_of_nonneg_left _ (hf i)
  rw [abs_le]
  constructor <;> linarith [hs i, ht i]

#print axioms interpolate
#print axioms transfer
#print axioms pivot
#print axioms variation

end OutsideSwitches
