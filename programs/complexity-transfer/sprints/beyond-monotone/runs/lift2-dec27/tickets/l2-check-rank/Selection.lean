import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-!
The two norm comparisons for fair bits. Include the square root of the
sample mass in each row of phi. The chosen indices may depend on that row.
-/

open Finset

namespace RankSelection

variable {X S T : Type} [Fintype X] [Fintype S] [Fintype T]

def mix (pick : X → Finset T) (phi : X → S → ℝ) (a : S → T → ℝ)
    (v : S → ℝ) (x : X) : ℝ :=
  ∑ t ∈ pick x, ∑ s, phi x s * (v s * a s t)

theorem selected (pick : X → Finset T) (phi : X → S → ℝ) (a : S → T → ℝ)
    (B : ℕ) (A : ℝ) (count : ∀ x, (pick x).card ≤ B)
    (iso : ∀ c : S → ℝ, ∑ x, (∑ s, phi x s * c s)^2 = ∑ s, c s ^ 2)
    (cap : ∀ s, ∑ t, a s t ^ 2 ≤ A) (v : S → ℝ) :
    ∑ x, mix pick phi a v x ^ 2 ≤ B * A * ∑ s, v s ^ 2 := by
  classical
  let z := fun x t => ∑ s, phi x s * (v s * a s t)
  have row (x : X) : mix pick phi a v x ^ 2 ≤ (B : ℝ) * ∑ t, z x t ^ 2 := by
    have h := sum_mul_sq_le_sq_mul_sq (pick x) (fun _ => (1 : ℝ)) (z x)
    simp only [one_mul, one_pow, sum_const, nsmul_eq_mul, mul_one] at h
    refine h.trans (mul_le_mul ?_ ?_ (sum_nonneg fun _ _ => sq_nonneg _) (Nat.cast_nonneg B))
    · exact_mod_cast count x
    · exact sum_le_sum_of_subset_of_nonneg (subset_univ _) (fun _ _ _ => sq_nonneg _)
  refine (sum_le_sum fun x _ => row x).trans ?_
  rw [← mul_sum, mul_assoc, sum_comm]
  apply mul_le_mul_of_nonneg_left _ (Nat.cast_nonneg B)
  have col (t : T) : ∑ x, z x t ^ 2 = ∑ s, v s ^ 2 * a s t ^ 2 := by
    simpa only [mul_pow] using iso (fun s => v s * a s t)
  simp_rw [col]
  rw [sum_comm, mul_sum]
  apply sum_le_sum
  intro s _
  rw [← mul_sum, mul_comm A]
  exact mul_le_mul_of_nonneg_left (cap s) (sq_nonneg _)

theorem transpose (H : (S → ℝ) → X → ℝ) (K : ℝ) (hk : 0 ≤ K)
    (op : ∀ v, ∑ x, H v x ^ 2 ≤ K * ∑ s, v s ^ 2)
    (f : X → ℝ) (u : S → ℝ)
    (adj : ∑ s, u s ^ 2 = ∑ x, f x * H u x) :
    ∑ s, u s ^ 2 ≤ K * ∑ x, f x ^ 2 := by
  have h := sum_mul_sq_le_sq_mul_sq univ f (H u)
  rw [← adj] at h
  have hh := h.trans (mul_le_mul_of_nonneg_left (op u)
    (sum_nonneg fun _ _ => sq_nonneg _))
  by_cases pos : 0 < ∑ s, u s ^ 2
  · rw [sq, ← mul_assoc, mul_comm _ K] at hh
    exact le_of_mul_le_mul_right hh pos
  · exact (le_of_not_gt pos).trans (mul_nonneg hk (sum_nonneg fun _ _ => sq_nonneg _))

#print axioms selected
#print axioms transpose

end RankSelection
