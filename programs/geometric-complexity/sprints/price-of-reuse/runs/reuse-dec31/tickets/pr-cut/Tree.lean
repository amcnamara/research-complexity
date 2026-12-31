import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace PrescribedTree

/-- Singleton generator scores with the common data-payload shift. -/
theorem bit (a v : ℝ) (ha : a = 0 ∨ a = 1) (hv : v = 0 ∨ v = 1) :
    v*(1/2-a)+a/2 = (a-v)^2/2 ∧ v*(2-2*a) = 2*v*(1-a) := by
  rcases ha with rfl | rfl <;> rcases hv with rfl | rfl <;> norm_num

/-- Zero at one provisional node means zero on both pieces of its history. -/
theorem score (prev w curr : ℝ) (hp : 0 ≤ prev) (hw : 0 < w) (hc : 0 ≤ curr) :
    w*prev+curr = 0 ↔ prev = 0 ∧ curr = 0 := by
  constructor
  · intro h
    have ep : prev = 0 := by
      by_contra h'
      linarith [mul_pos hw (lt_of_le_of_ne hp (Ne.symm h'))]
    exact ⟨ep, by simpa [ep] using h⟩
  · rintro ⟨rfl, rfl⟩
    simp

/-- An active conical certificate gives the omitted facet everywhere
on the direct constraints, including at an unbounded intermediate lift. -/
theorem facet {ι : Type} (s : Finset ι) (α y q : ι → ℝ)
    (coef : ∀ i ∈ s, 0 ≤ α i) (ineq : ∀ i ∈ s, q i ≤ y i) :
    0 ≤ ∑ i ∈ s, α i * (y i - q i) :=
  Finset.sum_nonneg fun i hi => mul_nonneg (coef i hi) (sub_nonneg.mpr (ineq i hi))

/-- At the selected anchor all off-path positions are excluded at once. -/
theorem tight {ι : Type} (s : Finset ι) (β z : ι → ℝ)
    (b : ∀ i ∈ s, 0 ≤ β i) (h : ∀ i ∈ s, 0 ≤ z i)
    (zero : (∑ i ∈ s, β i * z i) = 0) (j : ι) (hj : j ∈ s) (strict : 0 < z j) :
    β j = 0 := by
  have h₁ := Finset.single_le_sum (s := s) (f := fun i => β i * z i)
    (fun i hi => mul_nonneg (b i hi) (h i hi)) hj
  have h₂ : β j * z j = 0 := le_antisymm (h₁.trans zero.le) (mul_nonneg (b j hj) strict.le)
  exact (mul_eq_zero.mp h₂).resolve_right strict.ne'

#print axioms bit
#print axioms score
#print axioms facet
#print axioms tight
end PrescribedTree
