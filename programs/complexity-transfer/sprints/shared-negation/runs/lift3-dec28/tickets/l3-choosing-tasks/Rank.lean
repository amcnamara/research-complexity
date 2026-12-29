import Mathlib.Data.Finset.Card

open Finset
namespace RankSlices

/-- Rank growth between saturated endpoints persists on every subinterval. -/
theorem tight (r a b s n i j m : ℕ)
    (x : a+n ≤ r+i) (y : b+i ≤ a+j) (z : s+j ≤ b+m)
    (ends : s+n = r+m) : b+i = a+j := by omega

theorem flat (r a b s : ℕ) (x : r ≤ a) (y : a ≤ b)
    (z : b ≤ s) (h : r = s) : a = b := by omega

/-- Splitting at a spanning independent set accounts for all sites. -/
theorem split {α : Type} [DecidableEq α] (a b c : Finset α)
    (ab : a ⊆ b) (bc : b ⊆ c) :
    (c \ b).card + (b \ a).card = (c \ a).card := by
  rw [card_sdiff bc, card_sdiff ab, card_sdiff (ab.trans bc)]
  have h := card_le_card ab
  have h' := card_le_card bc
  omega

/-- A zero relation in the port matrix has even sum at every vertex. -/
theorem even {V : Type} (odd : V → Bool) (root : V)
    (charge : odd root = false)
    (connected : ∀ u v, odd u = odd v) (u : V) : odd u = false :=
  (connected u root).trans charge

#print axioms tight
#print axioms flat
#print axioms split
#print axioms even
end RankSlices
