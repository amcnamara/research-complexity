import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace OrderedResiduals
open Module
variable {V : Type*} [AddCommGroup V] [Module ℝ V] [FiniteDimensional ℝ V]

/-- Inside any block the earlier internal terms cannot supply a
direction missing from both the raw and incoming subspaces. -/
theorem block (I : Finset ℕ) (a d u : ℕ → V) (b : ℕ → ℕ → ℝ)
    (R C P : Submodule ℝ V)
    (h : ∀ i ∈ I, d i = a i + u i + ∑ j ∈ I.filter (· < i), b i j • d j)
    (ha : ∀ i ∈ I, a i ∈ R) (hu : ∀ i ∈ I, u i ∈ C)
    (hp : P ≤ Submodule.span ℝ (d '' (I : Set ℕ))) (hr : Disjoint R P) :
    finrank ℝ P ≤ finrank ℝ C := by
  have hd : ∀ i ∈ I, d i ∈ R ⊔ C := by
    intro i
    induction i using Nat.strong_induction_on with
    | h i ih =>
      intro hi
      rw [h i hi]
      apply Submodule.add_mem
      · exact Submodule.add_mem _ (Submodule.mem_sup_left (ha i hi))
          (Submodule.mem_sup_right (hu i hi))
      · apply Submodule.sum_mem
        intro j hj
        obtain ⟨hjI, hji⟩ := Finset.mem_filter.mp hj
        exact Submodule.smul_mem _ _ (ih j hji hjI)
  have sub : P ≤ R ⊔ C := by
    apply hp.trans
    apply Submodule.span_le.mpr
    rintro _ ⟨i, hi, rfl⟩
    exact hd i hi
  have inclusion : R ⊔ P ≤ R ⊔ C := sup_le le_sup_left sub
  have inequality := (Submodule.finrank_mono inclusion).trans
    (Submodule.finrank_add_le_finrank_add_finrank R C)
  have eqn := Submodule.finrank_sup_add_finrank_inf_eq R P
  rw [hr.eq_bot, finrank_bot, add_zero] at eqn
  rw [eqn] at inequality
  exact Nat.le_of_add_le_add_left inequality

/-- A pivot charged to h cut positions has to be accounted for at
each, while a cut contributes at most its incoming rank. -/
theorem incidence (cuts pivots : Finset ℕ) (hit : ℕ → ℕ → ℕ)
    (width : ℕ → ℕ) (h : ℕ)
    (occurrences : ∀ i ∈ pivots, ∑ k ∈ cuts, hit k i = h)
    (capacity : ∀ k ∈ cuts, ∑ i ∈ pivots, hit k i ≤ width k) :
    pivots.card * h ≤ ∑ k ∈ cuts, width k := by
  calc
    _ = ∑ i ∈ pivots, h := by simp
    _ = ∑ i ∈ pivots, ∑ k ∈ cuts, hit k i :=
      Finset.sum_congr rfl fun i hi => (occurrences i hi).symm
    _ = ∑ k ∈ cuts, ∑ i ∈ pivots, hit k i := Finset.sum_comm
    _ ≤ _ := Finset.sum_le_sum capacity

#print axioms block
#print axioms incidence
end OrderedResiduals
