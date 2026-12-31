import Mathlib.Data.Matrix.Rank
import Mathlib.LinearAlgebra.Matrix.Gershgorin
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! A left inverse for switched payments and its robustness to small raw terms. -/
open Matrix Finset
namespace RegisterPairs

/-- Second differences remove the fixed loss and the term linear in the discrepancy. -/
theorem pair_difference (u v c constant : ℝ) :
    let g := fun t : ℝ => constant + c * (t * (t + 1) / 2)
    g (u + v) - g u - g v + g 0 = c * u * v := by
  dsimp
  ring

/-- Includes the zero-slack case, without dividing by a zero average. -/
theorem read_difference (p t u v z w : ℝ)
    (ht : 0 ≤ t) (hu : 0 ≤ u) (hv : 0 ≤ v) (hz : 0 ≤ z)
    (hw : 0 ≤ w) (hs : t + u + v + z ≤ w * p) (hp : 0 ≤ p) :
    ∃ a : ℝ, |a| ≤ w ∧ a*p = t - u - v + z := by
  rcases hp.eq_or_lt with hh | hh
  · subst p
    exact ⟨0, by simpa using hw, by linarith⟩
  refine ⟨(t - u - v + z) / p, ?_, div_mul_cancel₀ _ hh.ne'⟩
  rw [abs_div, abs_of_pos hh, div_le_iff₀ hh]
  exact abs_le.mpr ⟨by linarith, by linarith⟩

variable {I L : Type} [Fintype I] [DecidableEq I] [Fintype L]

/-- A bounded readout sends P to a diagonal with entries of modulus at
least one. Retaining entries up to uniform error eps preserves column rank. -/
theorem robust_rank (P R : Matrix L I ℝ) (U : Matrix I L ℝ)
    (c : I → ℝ) (hc : ∀ i, 1 ≤ |c i|)
    (decode : U * P = diagonal c)
    (w eps : ℝ) (hw : 0 ≤ w)
    (hu : ∀ i l, |U i l| ≤ w)
    (hp : ∀ l j, |R l j - P l j| ≤ eps)
    (small : (Fintype.card I : ℝ) * (Fintype.card L * (w * eps)) < 1) :
    R.rank = Fintype.card I := by
  let δ := (Fintype.card L : ℝ) * (w * eps)
  have err (i j : I) : ‖(U*R) i j - (diagonal c) i j‖ ≤ δ := by
    rw [← decode, ← Matrix.sub_apply, ← Matrix.mul_sub, Matrix.mul_apply]
    refine (norm_sum_le _ _).trans ?_
    have bound (l : L) (_hl : l ∈ univ) : ‖U i l * (R-P) l j‖ ≤ w * eps := by
      rw [norm_mul, Matrix.sub_apply, Real.norm_eq_abs, Real.norm_eq_abs]
      exact mul_le_mul (hu i l) (hp l j) (abs_nonneg _) hw
    simpa [δ] using sum_le_sum bound
  have det : (U*R).det ≠ 0 := by
    apply det_ne_zero_of_sum_row_lt_diag
    intro i
    have all : (∑ j : I, ‖(U * R) i j - (diagonal c) i j‖) < 1 := by
      refine lt_of_le_of_lt (sum_le_sum fun j _ => err i j) ?_
      simpa [δ] using small
    rw [← add_sum_erase _ _ (mem_univ i), Matrix.diagonal_apply_eq] at all
    have off : (∑ j ∈ univ.erase i, ‖(U * R) i j - (diagonal c) i j‖) =
        ∑ j ∈ univ.erase i, ‖(U * R) i j‖ := by
      refine sum_congr rfl fun j hj => ?_
      rw [Matrix.diagonal_apply_ne _ (Ne.symm (mem_erase.mp hj).1), sub_zero]
    rw [off] at all
    have tr := norm_sub_norm_le (c i) ((U * R) i i)
    rw [norm_sub_rev] at tr
    have hi : 1 ≤ ‖c i‖ := by simpa [Real.norm_eq_abs] using hc i
    linarith
  have hunit := (U * R).isUnit_iff_isUnit_det.mpr (isUnit_iff_ne_zero.mpr det)
  exact le_antisymm R.rank_le_card_width
    ((rank_of_isUnit _ hunit).symm.le.trans (rank_mul_le_right U R))

#print axioms pair_difference
#print axioms read_difference
#print axioms robust_rank
end RegisterPairs
