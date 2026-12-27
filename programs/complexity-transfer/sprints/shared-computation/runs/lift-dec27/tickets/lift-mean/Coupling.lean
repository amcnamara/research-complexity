import Mathlib.Algebra.BigOperators.Field
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Replacing the interior of a finite coupling by a product.
The inputs s and t are the full marginals, D is the retained part.
The strict entropy gap giving small exceptional norm is separate. -/
namespace LiftMean
open Finset
noncomputable section

variable {I J : Type} [Fintype I] [Fintype J]

def row (D : I → J → ℝ) (i : I) : ℝ := ∑ j, D i j
def col (D : I → J → ℝ) (j : J) : ℝ := ∑ i, D i j

def pair (D : I → J → ℝ) (u : I → ℝ) (v : J → ℝ) : ℝ :=
  ∑ i, ∑ j, D i j * u i * v j

variable (s : I → ℝ) (t : J → ℝ) (D : I → J → ℝ) (r : ℝ)

def replaceCore (i : I) (j : J) : ℝ :=
  D i j + (s i - row D i) * (t j - col D j) / r

theorem marginals (hr : r ≠ 0) (hs : ∑ i, (s i - row D i) = r)
    (ht : ∑ j, (t j - col D j) = r)
    (hD : ∀ i j, 0 ≤ D i j) (hs' : ∀ i, row D i ≤ s i)
    (ht' : ∀ j, col D j ≤ t j) (hr' : 0 ≤ r) :
    row (replaceCore s t D r) = s ∧ col (replaceCore s t D r) = t ∧
    (∀ i j, 0 ≤ replaceCore s t D r i j) := by
  refine ⟨?_, ?_, ?_⟩
  · funext i
    change (∑ j, replaceCore s t D r i j) = _
    simp only [replaceCore, sum_add_distrib, ← sum_div, ← mul_sum, ht,
      mul_div_cancel_right₀ _ hr]
    change row D i + (s i - row D i) = _
    ring
  · funext j
    change (∑ i, replaceCore s t D r i j) = _
    simp only [replaceCore, sum_add_distrib, ← sum_div, ← sum_mul, hs,
      mul_div_cancel_left₀ _ hr]
    change col D j + (t j - col D j) = _
    ring
  · exact fun i j => add_nonneg (hD i j)
      (div_nonneg (mul_nonneg (sub_nonneg.mpr (hs' i)) (sub_nonneg.mpr (ht' j))) hr')

theorem compatible (i : I) (j : J) (hd : D i j = 0)
    (h : s i = row D i ∨ t j = col D j) :
    replaceCore s t D r i j = 0 := by
  rcases h with h | h <;> simp [replaceCore, hd, h]

theorem centered_identity (u : I → ℝ) (v : J → ℝ)
    (hu : ∑ i, s i * u i = 0) (hv : ∑ j, t j * v j = 0) :
    pair (replaceCore s t D r) u v = pair D u v +
      (∑ i, row D i * u i) * (∑ j, col D j * v j) / r := by
  have a : ∑ i, (s i - row D i) * u i = -(∑ i, row D i * u i) := by
    simp only [sub_mul, sum_sub_distrib, hu, zero_sub]
  have b : ∑ j, (t j - col D j) * v j = -(∑ j, col D j * v j) := by
    simp only [sub_mul, sum_sub_distrib, hv, zero_sub]
  have h (i : I) (j : J) : replaceCore s t D r i j * u i * v j =
      D i j * u i * v j + (s i - row D i) * u i * ((t j - col D j) * v j) / r := by
    unfold replaceCore
    ring
  simp only [pair, h, sum_add_distrib, ← sum_div, ← mul_sum, ← sum_mul, a, b, neg_mul_neg]

theorem centered_bound (u : I → ℝ) (v : J → ℝ)
    (hu : ∑ i, s i * u i = 0) (hv : ∑ j, t j * v j = 0)
    {e : ℝ} (he : 0 ≤ e) (hr : 0 ≤ r)
    (h : |pair D u v| ≤ e)
    (ha : |∑ i, row D i * u i| ≤ e)
    (hb : |∑ j, col D j * v j| ≤ e) :
    |pair (replaceCore s t D r) u v| ≤ e + e ^ 2 / r := by
  rw [centered_identity s t D r u v hu hv]
  refine (abs_add_le _ _).trans (add_le_add h ?_)
  rw [abs_div, abs_of_nonneg hr, abs_mul, pow_two]
  exact div_le_div_of_nonneg_right (mul_le_mul ha hb (abs_nonneg _) he) hr

end
end LiftMean
#print axioms LiftMean.marginals
#print axioms LiftMean.compatible
#print axioms LiftMean.centered_bound
