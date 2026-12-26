import Mathlib.Data.Matrix.Rank
import Mathlib.LinearAlgebra.Matrix.Gershgorin
import Mathlib.Tactic.NormNum

/-! The selected component has low congestion even when the other
    components use unrelated trees. All matrix ranks are over the reals. -/

open Finset Matrix

namespace AlignedCuts

variable {X Y A : Type} [Fintype X] [Fintype Y] [Fintype A]

/-- The good aligned completions index a square matrix of the chosen
component. Only its diagonal must satisfy the lower comparison. -/
theorem good_count [DecidableEq A] (H : Matrix X Y ℝ) (x : A → X) (y : A → Y)
    (d u : ℝ) (hu : 0 ≤ u) (budget : Fintype.card A * u < d)
    (diag : ∀ i, d ≤ ‖H (x i) (y i)‖)
    (other : ∀ i j, j ≠ i → ‖H (x i) (y j)‖ ≤ u) :
    Fintype.card A ≤ H.rank := by
  classical
  have hd : (H.submatrix x y).det ≠ 0 := by
    apply det_ne_zero_of_sum_row_lt_diag
    intro i
    calc
      _ ≤ ∑ _j ∈ univ.erase i, u :=
        sum_le_sum fun j hj => other i j (mem_erase.mp hj).1
      _ = ((univ.erase i).card : ℝ) * u := by rw [sum_const, nsmul_eq_mul]
      _ ≤ (Fintype.card A : ℝ) * u := by
        exact mul_le_mul_of_nonneg_right (Nat.cast_le.mpr (card_le_univ _)) hu
      _ < d := budget
      _ ≤ _ := diag i
  have hm := (H.submatrix x y).rank_of_isUnit
    ((H.submatrix x y).isUnit_iff_isUnit_det.mpr (isUnit_iff_ne_zero.mpr hd))
  rw [← hm]
  have le1 := rank_mul_le_right ((1 : Matrix X X ℝ).submatrix x (Equiv.refl X)) H
  have le2 := rank_mul_le_left (H.submatrix x id)
    ((1 : Matrix Y Y ℝ).submatrix (Equiv.refl Y) y)
  rw [one_submatrix_mul] at le1
  rw [mul_submatrix_one, submatrix_submatrix] at le2
  exact le2.trans le1

/-- Average the rank bound over the uniformly chosen set of split blocks
in alignment mode. p is the conditional success probability. -/
theorem alignment_bound {ι : Type} (s : Finset ι) (p : Finset ι → ℝ) (r : ℝ)
    (bound : ∀ a ∈ s.powerset, p a ≤ r * (1/2 : ℝ) ^ a.card) :
    (∑ a ∈ s.powerset, p a) / 2 ^ s.card ≤ r * (3/4 : ℝ) ^ s.card := by
  have he := sum_pow_mul_eq_add_pow (1/2 : ℝ) 1 s
  simp only [one_pow, mul_one] at he
  calc
    _ ≤ (∑ a ∈ s.powerset, r * (1/2 : ℝ) ^ a.card) / 2 ^ s.card :=
      div_le_div_of_nonneg_right (sum_le_sum bound) (by positivity)
    _ = _ := by
      rw [← mul_sum, he, mul_div_assoc, ← div_pow]
      norm_num

#print axioms good_count
#print axioms alignment_bound

end AlignedCuts
