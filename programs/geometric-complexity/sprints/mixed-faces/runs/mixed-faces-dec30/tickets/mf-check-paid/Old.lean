import Mathlib.Analysis.InnerProductSpace.Orthonormal
import Mathlib.Tactic.Positivity

/-! What a retained row can contribute. -/
namespace Paid
open Finset
open scoped RealInnerProductSpace

/-- A unit table with bit marginals prescribed by a word x is unique.
    No independence of the bits in a table is assumed. -/
theorem table {J : Type} [Fintype J] [DecidableEq J]
    (w : (J → Bool) → ℝ) (x : J → Bool)
    (nn : ∀ y, 0 ≤ w y) (total : ∑ y, w y = 1)
    (marg : ∀ j b, (∑ y, if y j = b then w y else 0) = if x j = b then 1 else 0) :
    ∀ y, w y = if y = x then 1 else 0 := by
  have vanish (y : J → Bool) (diff : y ≠ x) : w y = 0 := by
    obtain ⟨j, hj⟩ := Function.ne_iff.mp diff
    have ub : (if y j = y j then w y else 0) ≤
        ∑ a, if a j = y j then w a else 0 := by
      apply single_le_sum (f := fun a : J → Bool => if a j = y j then w a else 0)
        _ (mem_univ y)
      intro a _
      exact ite_nonneg (nn a) le_rfl
    rw [if_pos rfl, marg, if_neg (Ne.symm hj)] at ub
    exact le_antisymm ub (nn y)
  intro y
  split
  · next eq =>
    rw [eq, ← total]
    exact (sum_eq_single_of_mem x (mem_univ _) (fun a _ ha => vanish a ha)).symm
  · next h => exact vanish y h

/-- Suppose the restricted mixed characters, up to signs, are a common
    scale times members of an orthonormal family. Each member occurs at
    most k^2 times. For a block pair the scale is 2^(-k). -/
theorem repeated_characters {E D C : Type} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    [Fintype D] [Fintype C] [DecidableEq C]
    (f : E) (χ : C → E) (orth : Orthonormal ℝ χ) (name : D → C)
    (k : ℕ) (count : ∀ c, (univ.filter fun i => name i = c).card ≤ k^2)
    (a : ℝ) (v : D → ℝ) (scaled : ∀ i, v i ^ 2 = a^2 * ‖⟪χ (name i), f⟫‖^2) :
    ∑ i, v i ^ 2 ≤ (k*a)^2 * ‖f‖^2 := by
  rw [← sum_fiberwise univ name]
  calc
    _ ≤ ∑ c, (k*a)^2 * ‖⟪χ c, f⟫‖^2 := by
      refine sum_le_sum fun c _ => ?_
      let t := univ.filter fun i => name i = c
      calc
        _ = ∑ _i ∈ t, a^2 * ‖⟪χ c, f⟫‖^2 := by
          refine sum_congr rfl fun i hi => ?_
          rw [scaled, (mem_filter.mp hi).2]
        _ ≤ _ := by
          rw [sum_const, nsmul_eq_mul, mul_pow, mul_assoc]
          have h : (t.card : ℝ) ≤ (k : ℝ)^2 := by exact_mod_cast count c
          exact mul_le_mul_of_nonneg_right h (by positivity)
    _ ≤ _ := by
      rw [← mul_sum]
      exact mul_le_mul_of_nonneg_left (orth.sum_inner_products_le f) (sq_nonneg _)

#print axioms table
#print axioms repeated_characters
end Paid
