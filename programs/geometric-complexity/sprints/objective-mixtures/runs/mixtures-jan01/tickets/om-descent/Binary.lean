import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Tactic.Ring

namespace MixtureBinary
open Module

/-- Unmarked and marked blocks each give tight hits at both free values. -/
theorem hit (s a x : ℕ) (hs : s ≤ 1) (ha : a ≤ 1) (hx : x ≤ 1) :
    let j := a + (1-s) + (if a = s then x else s)
    j = 1 ∨ j = 2 := by
  dsimp
  split_ifs <;> omega

noncomputable def loss (u : ℝ) := (u-1)*(u-2)/2

/-- The common selector, spare and all shared hits cancel. The item
    indicator y is a bit on the actual masks. -/
theorem item (base gap others y : ℝ) :
    (loss (base+gap+y)-loss (base+gap)) -
      (loss (base+others+y)-loss (base+others)) = y*(gap-others) := by
  unfold loss
  ring

section

variable {ι V : Type} [Fintype ι] [AddCommGroup V] [Module ℝ V] [FiniteDimensional ℝ V]

/-- Equation (6). One orientation of the mismatches contributes at most
    the two local deficits plus the global deficit. All three spaces may
    be different, and no coordinate sparsity of the errors is assumed. -/
theorem moved (e : ℕ) (C v w : ι → V) (R : Finset ι)
    (K L : Submodule ℝ V)
    (hk : finrank ℝ K ≤ e) (hl : finrank ℝ L ≤ e)
    (hv : ∀ i ∈ R, v i ∈ K) (hw : ∀ i ∈ R, w i ∈ L)
    (hc : ∀ i ∈ R, C i = v i - w i)
    (full : Fintype.card ι ≤ finrank ℝ (Submodule.span ℝ (Set.range C)) + e) :
    R.card ≤ 3*e := by
  classical
  let S : Submodule ℝ V := Submodule.span ℝ (↑(Rᶜ.image C) : Set V)
  have hS : finrank ℝ S ≤ Fintype.card ι - R.card := by
    have h : finrank ℝ S ≤ (Rᶜ.image C).card :=
      finrank_span_finset_le_card _
    exact h.trans (Finset.card_image_le.trans (le_of_eq (Finset.card_compl R)))
  have sub : Submodule.span ℝ (Set.range C) ≤ (K ⊔ L) ⊔ S := by
    apply Submodule.span_le.mpr
    rintro _ ⟨i, rfl⟩
    by_cases hi : i ∈ R
    · apply Submodule.mem_sup_left
      rw [hc i hi]
      exact Submodule.sub_mem _ (Submodule.mem_sup_left (hv i hi))
        (Submodule.mem_sup_right (hw i hi))
    · apply Submodule.mem_sup_right
      exact Submodule.subset_span (Finset.mem_image.mpr ⟨i, Finset.mem_compl.mpr hi, rfl⟩)
  have bound := (Submodule.finrank_mono sub).trans
    (Submodule.finrank_add_le_finrank_add_finrank (K ⊔ L) S)
  have middle := Submodule.finrank_add_le_finrank_add_finrank K L
  have card := R.card_le_univ
  omega

end

variable {ι V : Type} [Fintype ι]

/-- A signed linear combination annihilating the hidden space is
    unchanged by the common subtraction, even outside that space. -/
theorem correction {H A : Type} [AddCommGroup A] [Module ℝ A]
    (row : ι → V → ℝ) (coef : ι → ℝ) (hidden : H → V)
    (basis : V → A →ₗ[ℝ] ℝ) (choice : ι → A)
    (sep : ∀ w : A, (∀ y, basis (hidden y) w = 0) → w = 0)
    (agree : ∀ i y, basis (hidden y) (choice i) = row i (hidden y))
    (kills : ∀ y, ∑ i, coef i * row i (hidden y) = 0) (x : V) :
    (∑ i, coef i * (row i x - basis x (choice i))) = ∑ i, coef i * row i x := by
  have h : ∑ i, coef i • choice i = 0 := by
    apply sep
    intro y
    simpa only [map_sum, map_smul, smul_eq_mul, agree] using kills y
  have z : ∑ i, coef i * basis x (choice i) = 0 := by
    simpa only [map_sum, map_smul, smul_eq_mul, map_zero] using congrArg (basis x) h
  simp only [mul_sub, Finset.sum_sub_distrib, z, sub_zero]

#print axioms hit
#print axioms item
#print axioms moved
#print axioms correction
end MixtureBinary
