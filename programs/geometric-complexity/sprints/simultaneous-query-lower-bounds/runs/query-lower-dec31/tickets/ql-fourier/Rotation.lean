import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Module.Submodule.Basic
import Mathlib.Algebra.Module.Pi
import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Prod
import Mathlib.Tactic.Linarith

/- Conditional last step of (19). An affine function on a cube supported
   on less than half its points is zero. The row independence of the
   translated tags and the local discrepancy kernel are hypotheses. -/
namespace SignRotation
open Finset

theorem sparse_affine {P K : Type*} [Fintype P] [Fintype K]
    (χ : K → P → ℝ) (flip : K → Equiv.Perm P)
    (neg : ∀ k p, χ k (flip k p) = -χ k p)
    (nz : ∀ k p, χ k p ≠ 0)
    (other : ∀ k l, l ≠ k → ∀ p, χ l (flip k p) = χ l p)
    (T : Finset P) (small : 2 * T.card < Fintype.card P)
    (f : P → ℝ) (outside : ∀ p ∉ T, f p = 0)
    (b : ℝ) (a : K → ℝ) (rep : ∀ p, f p = b + ∑ k, a k * χ k p) :
    ∀ p, f p = 0 := by
  classical
  have edge : ∀ e : Equiv.Perm P, ∃ p, p ∉ T ∧ e p ∉ T := by
    intro e
    by_contra! h
    have sub : univ ⊆ T ∪ T.map e.symm.toEmbedding := by
      intro p _
      by_cases hx : p ∈ T
      · exact mem_union_left _ hx
      · apply mem_union_right
        rw [mem_map_equiv, Equiv.symm_symm]
        exact h p hx
    have c := card_le_card sub
    have u := card_union_le T (T.map e.symm.toEmbedding)
    rw [card_map] at u
    rw [card_univ] at c
    omega
  have zero : ∀ k, a k = 0 := by
    intro k
    obtain ⟨p, hp, he⟩ := edge (flip k)
    have h := rep p
    have g := rep (flip k p)
    have same : ∑ l ∈ univ.erase k, a l * χ l (flip k p) =
        ∑ l ∈ univ.erase k, a l * χ l p := by
      apply sum_congr rfl
      intro l hl
      rw [other k l (mem_erase.mp hl).1]
    rw [outside p hp, ← sum_erase_add univ (fun l => a l * χ l p) (mem_univ k)] at h
    rw [outside _ he, ← sum_erase_add univ (fun l => a l * χ l (flip k p)) (mem_univ k),
        same, neg, mul_neg] at g
    exact (mul_eq_zero.mp (show a k * χ k p = 0 by linarith)).resolve_right (nz k p)
  obtain ⟨p, hp, _⟩ := edge (Equiv.refl P)
  have hb := rep p
  simp [zero, outside p hp] at hb
  intro q
  simp [rep q, zero, ← hb]

/-- I indexes (translation, column) pairs, J indexes (translation, slot)
pairs. W is the sum's untagged data before merging by slot. D records
discrepancies. The private coefficient scale d is nonzero. -/
theorem vanishes {I J X Y K : Type*} [Fintype I] [Fintype J] [Fintype X]
    [Fintype Y] [Fintype K] (χ : K → X × Y → ℝ) (flip : K → Equiv.Perm (X × Y))
    (neg : ∀ k p, χ k (flip k p) = -χ k p) (nz : ∀ k p, χ k p ≠ 0)
    (other : ∀ k l, l ≠ k → ∀ p, χ l (flip k p) = χ l p)
    (aff : Submodule ℝ (Y → ℝ)) (r : X → J → Y → ℝ) (t : X → I → Y → ℝ)
    (ind : ∀ (x : X) (a : J → ℝ) (b : I → ℝ),
      (fun y => (∑ j, a j * r x j y) + ∑ i, b i * t x i y) ∈ aff →
      (∀ j, a j = 0) ∧ (∀ i, b i = 0))
    (W : I → X × Y → ℝ) (D : I → X → ℝ)
    (base : ∀ x, (fun y => ∑ i, W i (x,y)) ∈ aff)
    (T : I → Finset (X × Y)) (small : ∀ i, 2 * (T i).card < Fintype.card (X × Y))
    (outside : ∀ i p, p ∉ T i → W i p = 0)
    (ker : ∀ i, (∀ x, D i x = 0) →
      ∃ (b : ℝ) (a : K → ℝ), ∀ p, W i p = b + ∑ k, a k * χ k p)
    (A : X → J → ℝ) (d : ℝ) (hd : d ≠ 0) (F : X → Y → ℝ)
    (formula : ∀ x y, F x y - ∑ i, W i (x,y) =
      (∑ j, A x j * r x j y) + ∑ i, (d * D i x) * t x i y)
    (linear : ∀ x, F x ∈ aff) : ∀ x y, F x y = 0 := by
  have coeff (x : X) := ind x (A x) (fun i => d * D i x) (by
    simp_rw [← formula x]
    exact aff.sub_mem (linear x) (base x))
  have disc : ∀ i x, D i x = 0 := fun i x =>
    (mul_eq_zero.mp ((coeff x).2 i)).resolve_left hd
  have empty : ∀ i p, W i p = 0 := by
    intro i
    obtain ⟨b, a, ha⟩ := ker i (disc i)
    exact sparse_affine χ flip neg nz other (T i) (small i) (W i) (outside i) b a ha
  intro x y
  simpa [empty, disc, (coeff x).1] using formula x y

#print axioms sparse_affine
#print axioms vanishes
end SignRotation
