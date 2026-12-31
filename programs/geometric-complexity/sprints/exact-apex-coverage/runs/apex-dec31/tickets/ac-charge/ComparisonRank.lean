import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Linarith

namespace ComparisonRank
open Module Submodule

variable {V : Type*} [AddCommGroup V] [Module ℝ V]

theorem addition (P : Submodule ℝ V) {x y a b : V}
    (hx : x-a ∈ P) (hy : y-b ∈ P) :
    (x+y)-(a+b) ∈ P := by
  rw [show (x+y)-(a+b) = (x-a)+(y-b) by abel]
  exact P.add_mem hx hy

/-- A formal reference takes the first arm. The two columns are both
    zero for an uncharged comparison. -/
theorem comparison (P : Submodule ℝ V) {x y a b f : V}
    (hx : x-a ∈ P) (hy : y-b ∈ P) (hf : f-x ∈ P) (hg : f-y ∈ P) :
    f-a ∈ P ∧ a-b ∈ P := by
  have h₁ : f-a ∈ P := by
    rw [show f-a = (f-x)+(x-a) by abel]
    exact P.add_mem hf hx
  have h₂ : f-b ∈ P := by
    rw [show f-b = (f-y)+(y-b) by abel]
    exact P.add_mem hg hy
  exact ⟨h₁, by simpa using P.sub_mem h₂ h₁⟩

/-- At a changed arm, only the reached child and one reference row
    need to be accounted for. -/
theorem reverse (P : Submodule ℝ V) {y a b : V}
    (hy : y-b ∈ P) (hab : a-b ∈ P) :
    y-a ∈ P := by
  simpa using P.sub_mem hy hab

theorem one_label {ι σ : Type*} [Fintype ι] (fee : ι → V) (base : V) (d : σ → V)
    (hd : ∀ i, d i - base ∈ span ℝ (Set.range fee)) :
    (Set.range d).finrank ℝ ≤ Fintype.card ι + 1 := by
  let ext : Option ι → V := fun j => j.elim base fee
  haveI := Module.Finite.span_of_finite ℝ (Set.finite_range ext)
  have hsub : span ℝ (Set.range fee) ≤ span ℝ (Set.range ext) := by
    refine span_mono ?_
    rintro _ ⟨j, rfl⟩
    exact ⟨some j, rfl⟩
  have hle : span ℝ (Set.range d) ≤ span ℝ (Set.range ext) := by
    apply span_le.mpr
    rintro _ ⟨j, rfl⟩
    have hb : base ∈ span ℝ (Set.range ext) := subset_span ⟨none, rfl⟩
    simpa using (span ℝ (Set.range ext)).add_mem (hsub (hd j)) hb
  exact (Submodule.finrank_mono hle).trans (by
    simpa [Set.finrank] using (finrank_range_le_card (R := ℝ) ext))

theorem probe_count {ι : Type*} [Fintype ι]
    (fee : ι × Bool → V) (rows : Set V)
    (h : ∀ r ∈ rows, r ∈ span ℝ (Set.range fee)) :
    rows.finrank ℝ ≤ 2 * Fintype.card ι := by
  haveI := Module.Finite.span_of_finite ℝ (Set.finite_range fee)
  have hle : span ℝ rows ≤ span ℝ (Set.range fee) := span_le.mpr h
  exact (Submodule.finrank_mono hle).trans (by
    simpa [Set.finrank, Fintype.card_prod, Nat.mul_comm] using
      (finrank_range_le_card (R := ℝ) fee))

/-- The missing constant evaluation at the empty group follows from
    three distinct indices and values at their nonempty subsets. -/
theorem empty_price (a b c d p q r : ℝ)
    (b₁ : a+b = 0) (b₂ : a+c = 0) (b₃ : a+d = 0)
    (h₁ : a+b+c-2*p = 0) (h₂ : a+b+d-2*q = 0) (h₃ : a+c+d-2*r = 0)
    (h : a+b+c+d-2*(p+q+r) = 0) : a = 0 := by
  linarith

#print axioms addition
#print axioms comparison
#print axioms reverse
#print axioms one_label
#print axioms probe_count
#print axioms empty_price
end ComparisonRank
