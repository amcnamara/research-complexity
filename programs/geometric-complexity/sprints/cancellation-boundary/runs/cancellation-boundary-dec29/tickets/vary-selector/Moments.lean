import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Finset.Card

namespace VaryMoments
open Finset
variable {I : Type*}
abbrev Word (I : Type*) := I → Bool

/-- A nonempty signed support of nonzero coefficients, summing to zero. -/
def balanced (S : Finset (Word I)) (a : Word I → ℝ) : Prop :=
  S.Nonempty ∧ (∀ x ∈ S, a x ≠ 0) ∧ ∑ x ∈ S, a x = 0

def part (S : Finset (Word I)) (i : I) (b : Bool) := S.filter fun x => x i = b

theorem two {S : Finset (Word I)} {a : Word I → ℝ} (h : balanced S a) : 2 ≤ S.card := by
  have hp := card_pos.mpr h.1
  by_contra small
  obtain ⟨x,hx⟩ := card_eq_one.mp (show S.card = 1 by omega)
  subst S
  exact h.2.1 x (mem_singleton_self _) (by simpa using h.2.2)

theorem split {S : Finset (Word I)} {a : Word I → ℝ} (h : balanced S a)
    (m : ∀ i b, ∑ x ∈ part S i b, a x = 0) :
    ∃ i, (∀ b, balanced (part S i b) a) ∧
      (part S i true).card + (part S i false).card = S.card := by
  obtain ⟨x,hx,y,hy,hxy⟩ := one_lt_card.mp (two h)
  obtain ⟨i,diff⟩ := Function.ne_iff.mp hxy
  refine ⟨i, fun b => ⟨?_,fun z hz => h.2.1 z (mem_filter.mp hz).1,m i b⟩,?_⟩
  · have alt : x i = b ∨ y i = b := by
      cases ex : x i <;> cases ey : y i <;> cases b <;> simp_all
    rcases alt with e|e
    · exact ⟨x,mem_filter.mpr ⟨hx,e⟩⟩
    · exact ⟨y,mem_filter.mpr ⟨hy,e⟩⟩
  · simpa only [part, Bool.not_eq_true] using
      (filter_card_add_filter_neg_card_eq_card (s := S) (fun x => x i = true))

/-- The constant, singleton and pair moments annihilate no nonzero
    signed measure on fewer than eight Boolean words. Values of either
    sign of each literal are allowed by expanding complements. -/
theorem eight {S : Finset (Word I)} {a : Word I → ℝ} (h : balanced S a)
    (m : ∀ i b, ∑ x ∈ part S i b, a x = 0)
    (p : ∀ i b j c, ∑ x ∈ part (part S i b) j c, a x = 0) : 8 ≤ S.card := by
  obtain ⟨i,good,card⟩ := split h m
  have four (b) : 4 ≤ (part S i b).card := by
    obtain ⟨j,hj,hc⟩ := split (good b) (p i b)
    rw [← hc]
    exact Nat.add_le_add (two (hj true)) (two (hj false))
  rw [← card]
  exact Nat.add_le_add (four true) (four false)

#print axioms eight
end VaryMoments
