import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith

/- A nonempty signed binary trade vanishing through t-site marginals
   has at least 2^(t+1) distinct words with nonzero weight. -/

open Finset
namespace MarginalSize
variable {I : Type}
abbrev Word (I : Type) := I → Bool

def balanced (w : Word I → ℤ) : Nat → Finset (Word I) → Prop
  | 0, s => ∑ x ∈ s, w x = 0
  | t+1, s => (∑ x ∈ s, w x = 0) ∧
      ∀ (j : I) (b : Bool), balanced w t (s.filter (fun x => x j = b))

lemma two (w : Word I → ℤ) (t : Nat) (s : Finset (Word I))
    (h : balanced w t s) (hn : s.Nonempty) (hw : ∀ x ∈ s, w x ≠ 0) :
    1 < s.card := by
  classical
  have hz : ∑ x ∈ s, w x = 0 := by
    cases t with
    | zero => exact h
    | succ t => exact (show (_ ∧ _) from h).1
  have h2 : 1 < s.card := by
    by_contra! small
    have one : s.card = 1 := by
      have hp := card_pos.mpr hn
      omega
    obtain ⟨x, rfl⟩ := card_eq_one.mp one
    exact hw x (by simp) (by simpa using hz)
  exact h2

theorem size (w : Word I → ℤ) (t : Nat) (s : Finset (Word I))
    (h : balanced w t s) (hn : s.Nonempty) (hw : ∀ x ∈ s, w x ≠ 0) :
    2^(t+1) ≤ s.card := by
  classical
  induction t generalizing s with
  | zero => simpa using two w 0 s h hn hw
  | succ t ih =>
    obtain ⟨x, hx, y, hy, ne⟩ := one_lt_card.mp (two w _ s h hn hw)
    obtain ⟨j, hj⟩ := Function.ne_iff.mp ne
    rw [balanced] at h
    have step (a : Word I) (ha : a ∈ s) :
        2^(t+1) ≤ (s.filter (fun z => z j = a j)).card := by
      apply ih _ (h.2 j (a j)) ⟨a, by simp [ha]⟩
      exact fun z hz' => hw z (mem_filter.mp hz').1
    have f := step x hx
    have g := step y hy
    have dis : Disjoint (s.filter (fun z => z j = x j))
        (s.filter (fun z => z j = y j)) := by
      refine disjoint_left.mpr fun _ l r => hj ?_
      exact (mem_filter.mp l).2.symm.trans (mem_filter.mp r).2
    rw [pow_succ, mul_two]
    apply le_trans (Nat.add_le_add f g)
    rw [← card_union_of_disjoint dis]
    exact card_le_card (union_subset (filter_subset _ _) (filter_subset _ _))

#print axioms size
end MarginalSize
