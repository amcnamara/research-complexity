import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Finset.Max
import Mathlib.Tactic.Linarith

namespace RandomMask
open Finset
variable {α : Type} [DecidableEq α]

/-- The mass is unnormalised. A maximising core of an unusually
    frequent failure gives a spread residual law. -/
theorem extract (U : Finset α) (mass : Finset α → ℝ) (h : ℕ)
    (k q : ℝ) (hk : 0 < k) (hq : 0 ≤ q) (small : k*q ≤ 1)
    (bound : ∀ S ⊆ U, mass S ≤ q^S.card)
    (large : (k*q)^h < mass ∅) :
    ∃ I ⊆ U, I.card < h ∧ 0 < mass I ∧
      ∀ T ⊆ U \ I, k^T.card * mass (I ∪ T) ≤ mass I := by
  let f (S : Finset α) := k^S.card * mass S
  have empty : (∅ : Finset α) ∈ U.powerset := mem_powerset.mpr (empty_subset _)
  obtain ⟨I, hI, best⟩ := exists_max_image U.powerset f ⟨∅, empty⟩
  have sub := mem_powerset.mp hI
  have base : mass ∅ ≤ k^I.card * mass I := by
    simpa [f] using best ∅ empty
  have kpos := pow_pos hk I.card
  have lo := large.trans_le base
  have nn := mul_nonneg hk.le hq
  refine ⟨I, sub, ?_, ?_, ?_⟩
  · by_contra! big
    have cap := mul_le_mul_of_nonneg_left (bound I sub) kpos.le
    rw [← mul_pow] at cap
    exact (not_lt_of_ge (cap.trans (pow_le_pow_of_le_one nn small big))) lo
  · by_contra! neg
    exact (not_lt_of_ge (mul_nonpos_of_nonneg_of_nonpos kpos.le neg))
      (lt_of_le_of_lt (pow_nonneg nn h) lo)
  · intro T hT
    have ok : I ∪ T ⊆ U := union_subset sub (hT.trans sdiff_subset)
    have apart : Disjoint I T := disjoint_left.mpr fun _ hi ht => (mem_sdiff.mp (hT ht)).2 hi
    have step := best (I ∪ T) (mem_powerset.mpr ok)
    unfold f at step
    rw [card_union_of_disjoint apart, pow_add, mul_assoc] at step
    exact le_of_mul_le_mul_left step kpos

/-- Convert mean success at a challenge into a lower bound on mass
    outside the failure event. -/
theorem fromMean (δ mean good : ℝ) (lo : δ ≤ mean)
    (hi : mean ≤ good + δ/2) : δ/2 ≤ good := by
  linarith

#print axioms extract
#print axioms fromMean
end RandomMask
