import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
The finite pair calculation of rank.md (9). J indexes ordered off-diagonal
blocks, Q the uniformly weighted queries, K the eigenvalues. The norm,
whitening, spectral theorem and projector trace inputs are explicit.
-/

open Finset
namespace SLQRigidity

variable {Q J K : Type*} [Fintype Q] [Fintype J] [Fintype K]

theorem pairEnergy (events : J → Finset Q) (f : J → Q → ℝ)
    (d z : J → ℝ) (R u : ℝ) (hR : 0 ≤ R)
    (hq : 0 < (Fintype.card Q : ℝ)) (hd : ∀ j, 0 < d j)
    (hits : ∀ j, ((events j).card : ℝ) ≤ R * Fintype.card Q * d j)
    (norm : ∀ j, z j ^ 2 * ((Fintype.card Q : ℝ) ^ 2 * d j) ≤
      (∑ a ∈ events j, f j a) ^ 2)
    (budget : ∀ a, ∑ j, f j a ^ 2 ≤ u) :
    ∑ j, z j ^ 2 ≤ R * u := by
  have h (j : J) : z j ^ 2 * (Fintype.card Q : ℝ) ≤ R * ∑ a, f j a ^ 2 := by
    have cs : (∑ a ∈ events j, f j a) ^ 2 ≤
        ((events j).card : ℝ) * ∑ a ∈ events j, f j a ^ 2 := by
      simpa using sum_mul_sq_le_sq_mul_sq (events j) (fun _ => (1 : ℝ)) (f j)
    have sub : ∑ a ∈ events j, f j a ^ 2 ≤ ∑ a, f j a ^ 2 :=
      sum_le_sum_of_subset_of_nonneg (subset_univ _) (fun _ _ _ => sq_nonneg _)
    apply le_of_mul_le_mul_right _ (mul_pos hq (hd j))
    calc
      _ = z j ^ 2 * ((Fintype.card Q : ℝ) ^ 2 * d j) := by ring
      _ ≤ _ := (norm j).trans cs
      _ ≤ (R * Fintype.card Q * d j) * ∑ a, f j a ^ 2 :=
        mul_le_mul (hits j) sub (sum_nonneg fun _ _ => sq_nonneg _)
          (mul_nonneg (mul_nonneg hR hq.le) (hd j).le)
      _ = _ := by ring
  apply le_of_mul_le_mul_right _ hq
  rw [sum_mul]
  calc
    _ ≤ ∑ j, R * ∑ a, f j a ^ 2 := sum_le_sum fun j _ => h j
    _ = R * ∑ a, ∑ j, f j a ^ 2 := by rw [← mul_sum, sum_comm]
    _ ≤ R * ∑ _a : Q, u := mul_le_mul_of_nonneg_left (sum_le_sum fun a _ => budget a) hR
    _ = _ := by rw [sum_const, card_univ, nsmul_eq_mul]; ring

theorem countSmall (e : K → ℝ) (z : J → ℝ) (bound : ℝ)
    (spectral : ∑ k, (1 - e k) ^ 2 = ∑ j, z j ^ 2)
    (energy : ∑ j, z j ^ 2 ≤ bound) :
    ((univ.filter fun k => e k < 1/2).card : ℝ) ≤ 4 * bound := by
  let S := univ.filter fun k => e k < 1/2
  calc
    _ = ∑ _k ∈ S, (1 : ℝ) := by simp [S]
    _ ≤ ∑ k ∈ S, 4 * (1 - e k) ^ 2 := by
      refine sum_le_sum fun k hk => ?_
      have he : e k < 1/2 := (mem_filter.mp hk).2
      nlinarith [sq_nonneg (1/2 - e k)]
    _ ≤ ∑ k, 4 * (1 - e k) ^ 2 :=
      sum_le_sum_of_subset_of_nonneg (subset_univ _)
        (fun _ _ _ => mul_nonneg (by norm_num) (sq_nonneg _))
    _ ≤ 4 * bound := by
      rw [← mul_sum, spectral]
      exact mul_le_mul_of_nonneg_left energy (by norm_num)

#print axioms pairEnergy
#print axioms countSmall
end SLQRigidity
