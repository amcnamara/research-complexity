import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace VariableNames
open Finset

variable {K Index Raw Tuple : Type} [Field K]
    [AddCommGroup Index] [Module K Index]
    [AddCommGroup Raw] [Module K Raw]
    [AddCommGroup Tuple] [Module K Tuple]

/-- No nonzero linear combination of the observed masks vanishes
    after restriction. Thus every jointly observable tuple persists,
    even with a fixed affine translation. -/
theorem realize (pool : Index →ₗ[K] Raw) (observe : Raw →ₗ[K] Tuple)
    (lossless : ∀ φ : Module.Dual K Tuple,
      (∀ x, φ (observe (pool x)) = 0) → ∀ v, φ (observe v) = 0)
    (raw shift : Raw) : ∃ x, observe (pool x + shift) = observe raw := by
  have mem : observe (raw - shift) ∈ LinearMap.range (observe.comp pool) := by
    apply (Subspace.forall_mem_dualAnnihilator_apply_eq_zero_iff _ _).mp
    intro φ hφ
    apply lossless φ _ (raw - shift)
    exact fun x => (Submodule.mem_dualAnnihilator _).mp hφ _ ⟨x, rfl⟩
  obtain ⟨x, hx⟩ := mem
  change observe (pool x) = observe (raw - shift) at hx
  exact ⟨x, by rw [map_add, hx, map_sub, sub_add_cancel]⟩

/-- A proper current subspace has a separating functional. The density
    premise, after earlier records have been excluded, supplies a legal
    pair of triples in another record that escapes the subspace. -/
theorem extendPivots {Record : Type} (available : Record → Tuple → Prop)
    (total chosen : Subspace K Tuple) (proper : chosen < total)
    (dense : ∀ φ : Module.Dual K Tuple, (∀ v ∈ chosen, φ v = 0) →
        (∃ v ∈ total, φ v ≠ 0) → ∃ i d, available i d ∧ φ d ≠ 0) :
    ∃ i d, available i d ∧ d ∉ chosen := by
  obtain ⟨v, vt, nv⟩ := SetLike.exists_of_lt proper
  rw [← Subspace.forall_mem_dualAnnihilator_apply_eq_zero_iff] at nv
  push_neg at nv
  obtain ⟨φ, annihilate, nonzero⟩ := nv
  have zero := (Submodule.mem_dualAnnihilator _).mp annihilate
  obtain ⟨i, d, avail, nz⟩ := dense φ zero ⟨v, vt, nonzero⟩
  exact ⟨i, d, avail, fun mem => nz (zero d mem)⟩

/-- For a fixed transcript pattern the permitted field values can
    depend arbitrarily on the earlier values. A dead branch contributes zero. -/
inductive Choices (α : Type) : List ℕ → ℕ → Prop
  | leaf {n : ℕ} (h : n ≤ 1) : Choices α [] n
  | branch {budget : ℕ} {rest : List ℕ} (allowed : Finset α)
      (child : α → ℕ) (size : allowed.card ≤ budget)
      (sub : ∀ v ∈ allowed, Choices α rest (child v)) :
      Choices α (budget :: rest) (∑ v ∈ allowed, child v)

theorem countChoices {α : Type} {caps : List ℕ} {n : ℕ}
    (tree : Choices α caps n) : n ≤ caps.prod := by
  induction tree with
  | leaf h => simpa
  | @branch b rest S child size sub ih =>
    exact (sum_le_sum ih).trans (by
      simpa using Nat.mul_le_mul_right rest.prod size)

theorem rowPrice (u b p a c : ℕ) (ha : a ≤ 2*u) (hc : c ≤ 2*b) :
    (2*u-a) + (2*b-c) + 2*p = 2*(u+b+p)-(a+c) := by omega

end VariableNames
#print axioms VariableNames.realize
#print axioms VariableNames.extendPivots
#print axioms VariableNames.countChoices
#print axioms VariableNames.rowPrice
