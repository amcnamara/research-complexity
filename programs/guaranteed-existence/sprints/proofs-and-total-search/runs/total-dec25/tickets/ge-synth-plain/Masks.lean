import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! Estimates used for projected literals and for moving through an adaptive mask tree. -/
noncomputable section
namespace Masks
open Finset Real
variable {I : Type} [Fintype I]

/-- The interpolation equation after discounting by the probability of missing b draws. -/
theorem branch (w d c : I → ℝ) (C : ℝ)
    (hw : ∀ i, 0 ≤ w i) (hC : 0 ≤ C)
    (hc : ∑ i, w i * c i ≤ C) (hm : 1 ≤ ∑ i, w i * d i) :
    ∃ i, 0 < w i ∧ c i ≤ C * d i := by
  by_contra bad
  have one : ∃ i, 0 < w i := by
    by_contra none
    have zero : ∀ i, w i = 0 := by
      intro i
      exact le_antisymm (le_of_not_gt fun h => none ⟨i,h⟩) (hw i)
    simp [zero] at hm
    exact (not_le_of_gt zero_lt_one) hm
  obtain ⟨j,hj⟩ := one
  have less (i : I) (hi : 0 < w i) : C * (w i * d i) < w i * c i := by
    have a : C * d i < c i := lt_of_not_ge fun h => bad ⟨i,hi,h⟩
    calc
      _ = w i * (C*d i) := by ring
      _ < _ := mul_lt_mul_of_pos_left a hi
  have contra : ∑ i, C * (w i * d i) < ∑ i, w i * c i := by
    apply sum_lt_sum
    · intro i _
      rcases (hw i).eq_or_lt with h | h
      · simp [← h]
      · exact (less i h).le
    · exact ⟨j,mem_univ _,less j hj⟩
  rw [← mul_sum] at contra
  exact (not_lt_of_ge hc) (lt_of_le_of_lt (le_mul_of_one_le_right hC hm) contra)

/-- On a single row use the values at the empty row and at a uniform singleton. -/
theorem projected (empty single : ℝ)
    (h : (empty = 0 ∧ 0 ≤ single ∧ single ≤ 1/2) ∨
         (empty = 1 ∧ 0 ≤ single ∧ single ≤ 1)) :
    |single| + |empty-single| ≤ 1 := by
  rcases h with ⟨rfl,h1,h2⟩ | ⟨rfl,h1,h2⟩
  · rw [zero_sub, abs_neg, abs_of_nonneg h1]
    linarith
  · rw [abs_of_nonneg h1, abs_of_nonneg (sub_nonneg.mpr h2)]
    linarith

/-- Tangent bound for a weighted path of log row losses u_i. -/
theorem telescope (b u : I → ℝ) (a : ℝ) (hb : ∀ i, 0 ≤ b i)
    (h : ∑ i, b i * u i ≤ (∑ i, b i) * a) :
    (∑ i, b i) * exp (-a) ≤ ∑ i, b i * exp (-u i) := by
  have lb (i : I) : b i * ((a - u i + 1) * exp (-a)) ≤ b i * exp (-u i) := by
    have hi := mul_le_mul_of_nonneg_right (Real.add_one_le_exp (a - u i)) (exp_pos (-a)).le
    rw [← Real.exp_add, show a - u i + -a = -u i by ring] at hi
    exact mul_le_mul_of_nonneg_left hi (hb i)
  refine le_trans ?_ (sum_le_sum fun i _ => lb i)
  simp_rw [← mul_assoc, ← sum_mul]
  apply mul_le_mul_of_nonneg_right _ (exp_pos _).le
  simp_rw [mul_add, mul_sub, mul_one, sum_add_distrib, sum_sub_distrib, ← sum_mul]
  linarith

#print axioms branch
#print axioms projected
#print axioms telescope
end Masks
