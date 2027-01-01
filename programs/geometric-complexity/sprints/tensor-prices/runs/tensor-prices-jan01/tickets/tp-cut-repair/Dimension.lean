import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Finset.Powerset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Dimension
open Finset

-- If both clean labels agree the two priming comparisons make each z
-- nonnegative. A selected guard would contradict the legal price.
theorem diagonal {I : Type} [Fintype I] (p : ℝ) (hp : 0 ≤ p) (z t : I → ℝ)
    (left : ∀ i, t i ≤ z i) (right : ∀ i, -t i ≤ z i) :
    -p - 1 - (∑ i, z i) < 0 := by
  have nonneg : 0 ≤ ∑ i, z i := sum_nonneg fun i _ => by linarith [left i, right i]
  linarith

-- Difference between the chord over consecutive labels and any one
-- tangent at a label x. Equality forces an integral endpoint.
theorem contact (j u x : ℝ) (low : j ≤ u) (high : u ≤ j+1) :
    let gap := (2*j+1)*u-j*(j+1) - (2*x*u-x^2)
    0 ≤ gap ∧ (gap = 0 → (u = j ∨ u = j+1) ∧ x = u) := by
  dsimp only
  have eq : (2*j+1)*u-j*(j+1) - (2*x*u-x^2) =
      (u-j)*(j+1-u)+(x-u)^2 := by ring
  rw [eq]
  have a := mul_nonneg (sub_nonneg.mpr low) (sub_nonneg.mpr high)
  have b := sq_nonneg (x-u)
  refine ⟨add_nonneg a b, fun h => ?_⟩
  have e : (u-j)*(j+1-u) = 0 := by linarith
  have f : (x-u)^2 = 0 := by linarith
  constructor
  · rcases mul_eq_zero.mp e with he | he
    · exact Or.inl (sub_eq_zero.mp he)
    · exact Or.inr (sub_eq_zero.mp he).symm
  · exact sub_eq_zero.mp (sq_eq_zero_iff.mp f)

-- One inequality per relative facet. Scores of the fixed affine
-- inequality on d_{ij} have the additive form c + a_i + b_j.
theorem injection {I J : Type} (a b : J → I → ℝ) (c : J → ℝ)
    (forced : ∀ j i k, i ≠ k → 0 ≤ c j + a j i + b j k)
    (f : I → J) (missed : ∀ i, c (f i) + a (f i) i + b (f i) i < 0) :
    Function.Injective f := by
  intro i k h
  by_contra ne
  have hi := missed i
  rw [h] at hi
  linarith [missed k, forced (f k) i k ne, forced (f k) k i (Ne.symm ne)]

-- Given projected-facet preimages coded injectively by sets of at most
-- h+1 inequalities, count those codes. Including the empty set is harmless.
theorem count {I : Type} [Fintype I] (m h : ℕ) (f : I → Finset (Fin m))
    (small : ∀ i, (f i).card ≤ h+1) (inj : Function.Injective f) :
    Fintype.card I ≤ ∑ j ∈ range (h+2), m.choose j := by
  classical
  let S : Finset (Finset (Fin m)) :=
    (range (h+2)).biUnion (fun j => powersetCard j (univ : Finset (Fin m)))
  have sub : univ.image f ⊆ S := by
    intro x hx
    obtain ⟨i, _, rfl⟩ := mem_image.mp hx
    exact mem_biUnion.mpr ⟨(f i).card, mem_range.mpr (Nat.lt_succ_of_le (small i)),
      mem_powersetCard.mpr ⟨subset_univ _, rfl⟩⟩
  have bnd := card_le_card sub
  rw [card_image_of_injective _ inj, card_univ] at bnd
  refine bnd.trans ?_
  unfold S
  apply le_trans card_biUnion_le
  simp only [card_powersetCard, card_univ, Fintype.card_fin, le_refl]

#print axioms diagonal
#print axioms contact
#print axioms injection
#print axioms count
end Dimension
