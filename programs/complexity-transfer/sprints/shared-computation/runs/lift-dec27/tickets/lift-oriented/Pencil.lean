import Mathlib.Data.Matrix.Rank
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

/-! Rank comparisons and the count of available constant strands. -/
namespace Pencil
open Matrix Finset

variable {K m n : Type} [Field K] [Fintype m] [Fintype n]

omit [Fintype m] in
theorem perturb (X Y : Matrix m n K) :
    (X + Y).rank ≤ X.rank + Y.rank ∧ X.rank ≤ (X + Y).rank + Y.rank := by
  classical
  unfold Matrix.rank
  rw [Matrix.mulVecLin_add]
  constructor
  · refine le_trans (Submodule.finrank_mono ?_)
      (Submodule.finrank_add_le_finrank_add_finrank _ _)
    rintro _ ⟨x, rfl⟩
    exact Submodule.mem_sup.mpr ⟨_, ⟨x, rfl⟩, _, ⟨x, rfl⟩, rfl⟩
  · refine le_trans (Submodule.finrank_mono ?_)
      (Submodule.finrank_add_le_finrank_add_finrank _ _)
    rintro _ ⟨x, rfl⟩
    refine Submodule.mem_sup.mpr ⟨_, ⟨x, rfl⟩, _, ⟨-x, rfl⟩, ?_⟩
    simp only [LinearMap.add_apply, map_neg, add_neg_cancel_right]

/-- P projects onto the zero rows of the active matrix and Q onto its
    zero columns. There is no erased weight on their common complement. -/
theorem corner (E : Matrix m n K) (P : Matrix m m K) (Q : Matrix n n K)
    (h : E = P * E + (E - P * E) * Q) :
    E.rank ≤ (P * E).rank + (E * Q).rank := by
  classical
  refine le_trans (b := (P * E + (E - P * E) * Q).rank) (le_of_eq (congrArg Matrix.rank h)) ?_
  refine (perturb _ _).1.trans (Nat.add_le_add_left ?_ _)
  have eq : (E - P * E) * Q = (1 - P) * (E * Q) := by
    rw [← Matrix.mul_assoc, Matrix.sub_mul 1 P, Matrix.one_mul]
  rw [eq]
  exact rank_mul_le_right _ _

/-- For each direct summand, k and l are the two kernel image dimensions.
    Their excess over rank pays for the paired regular dimension. -/
theorem pairs {ι : Type} [Fintype ι] (t k l reg pure : ι → ℕ)
    (blocks : ∀ i, k i + l i + reg i ≤ t i + pure i)
    (global : ∑ i, t i ≤ (∑ i, k i) + ∑ i, l i) :
    ∑ i, reg i ≤ ∑ i, pure i := by
  have h := sum_le_sum (s := univ) (fun i _ => blocks i)
  simp only [sum_add_distrib] at h
  omega

#print axioms perturb
#print axioms corner
#print axioms pairs
end Pencil
