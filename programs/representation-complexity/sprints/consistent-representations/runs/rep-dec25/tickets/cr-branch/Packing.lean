import Mathlib.Data.Matrix.Rank
import Mathlib.LinearAlgebra.Matrix.Gershgorin
import Mathlib.Analysis.Normed.Field.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-! A packing argument for normalized threshold monomials.
The hypothesis supplies a small factor for each pair of distinct centers. -/

open Matrix
namespace DirectionPacking

variable {ι J κ : Type} [Fintype ι] [Fintype J] [Fintype κ] [DecidableEq ι]

theorem separation (f : J → ℝ) (hn : ∀ j, 0 ≤ f j)
    (hu : ∀ j, f j ≤ 1) (ε : ℝ) (h : ∃ j, f j ≤ ε) :
    ‖∏ j, f j‖ ≤ ε := by
  classical
  obtain ⟨j, hj⟩ := h
  rw [Real.norm_of_nonneg (Finset.prod_nonneg (fun i _ => hn i))]
  rw [← Finset.mul_prod_erase Finset.univ f (Finset.mem_univ j)]
  refine le_trans (mul_le_of_le_one_right (hn j) ?_) hj
  exact Finset.prod_le_one (fun i _ => hn i) (fun i _ => hu i)

/-- Columns are products of normalized threshold factors. If they factor
through a basis with index κ, that basis has at least as many elements as
there are centers. The argument is insensitive to the common row scaling. -/
theorem packing (f : ι → ι → J → ℝ) (ε : ℝ)
    (hε : 0 ≤ ε) (budget : (Fintype.card ι : ℝ) * ε < 1)
    (hn : ∀ i k j, 0 ≤ f i k j) (hu : ∀ i k j, f i k j ≤ 1)
    (hd : ∀ i j, f i i j = 1)
    (hs : ∀ i k, i ≠ k → ∃ j, f i k j ≤ ε)
    (A : Matrix ι κ ℝ) (B : Matrix κ ι ℝ)
    (fac : ∀ i k, (A * B) i k = ∏ j, f i k j) :
    Fintype.card ι ≤ Fintype.card κ := by
  have hdet : (A * B).det ≠ 0 := by
    apply det_ne_zero_of_sum_row_lt_diag
    intro i
    have e : (A * B) i i = 1 := by simp [fac, hd]
    rw [e, norm_one]
    calc
      _ ≤ ∑ _j ∈ Finset.univ.erase i, ε := by
        apply Finset.sum_le_sum
        intro j hj
        rw [fac]
        exact separation _ (hn i j) (hu i j) _ (hs i j (Finset.mem_erase.mp hj).1.symm)
      _ ≤ ∑ _j : ι, ε := Finset.sum_le_sum_of_subset_of_nonneg
        (Finset.erase_subset _ _) (fun _ _ _ => hε)
      _ < 1 := by simpa [nsmul_eq_mul] using budget
  have unit : IsUnit (A*B) := (Matrix.isUnit_iff_isUnit_det _).mpr (isUnit_iff_ne_zero.mpr hdet)
  calc
    _ = (A * B).rank := (rank_of_isUnit _ unit).symm
    _ ≤ A.rank := rank_mul_le_left _ _
    _ ≤ _ := rank_le_card_width _

/-- Scaling the chosen direction, with zeros handled separately by the caller. -/
theorem enclosure (s u a δ : ℝ) (hs : 0 ≤ s) (hl : 1 ≤ a)
    (lo : s ≤ a*u) (hi : u ≤ a*s) (precision : a^2 ≤ 1+δ) :
    s ≤ a*u ∧ a*u ≤ (1+δ)*s := by
  refine ⟨lo, ?_⟩
  calc
    _ ≤ a*(a*s) := mul_le_mul_of_nonneg_left hi (by linarith)
    _ = a^2*s := by rw [sq, mul_assoc]
    _ ≤ _ := mul_le_mul_of_nonneg_right precision hs

#print axioms separation
#print axioms packing
#print axioms enclosure
end DirectionPacking
