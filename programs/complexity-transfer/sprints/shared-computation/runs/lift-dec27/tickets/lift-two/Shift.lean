import Mathlib.Data.Finset.Card

/-! A common compression argument for (3) and (4) of balls.md. -/
namespace MaskWalk

open Finset

variable {α : Type*} [DecidableEq α]

def change (f : α → α) (p : α → Prop) [DecidablePred p] (A : Finset α) (x : α) :=
  if p x ∧ f x ∉ A then f x else x

/-- If moving one member can only lose against another eligible member, the
simultaneous operation preserves every ordered lower bound, even for scores
which depend on just one of the two masks. -/
theorem compression (f : α → α) (p : α → Prop) [DecidablePred p]
    (score : α → α → ℕ) (inv : Function.Involutive f)
    (both : ∀ x y, score (f x) (f y) = score x y)
    (left : ∀ x y, p x → score (f x) y < score x y → p y)
    (right : ∀ x y, p y → score x (f y) < score x y → p x)
    (A : Finset α) (a : ℕ) (h : ∀ x ∈ A, ∀ y ∈ A, a ≤ score x y) :
    (A.image (change f p A)).card = A.card ∧
      ∀ x ∈ A.image (change f p A), ∀ y ∈ A.image (change f p A), a ≤ score x y := by
  have exchange (x y : α) : score (f x) y = score x (f y) := by
    simpa only [inv y] using both x (f y)
  constructor
  · apply card_image_iff.mpr
    intro x hx y hy eq
    change x ∈ A at hx
    change y ∈ A at hy
    unfold change at eq
    split_ifs at eq with mx my ny
    · exact inv.injective eq
    · exact False.elim (mx.2 (eq.symm ▸ hy))
    · exact False.elim (ny.2 (eq ▸ hx))
    · exact eq
  · intro x hx y hy
    obtain ⟨u, hu, rfl⟩ := mem_image.mp hx
    obtain ⟨v, hv, rfl⟩ := mem_image.mp hy
    unfold change
    split_ifs with mu mv nv
    · rw [both]
      exact h u hu v hv
    · rcases lt_or_ge (score (f u) v) (score u v) with bad|ok
      · have pv := left u v mu.1 bad
        have mem : f v ∈ A := Classical.byContradiction fun e ↦ mv ⟨pv, e⟩
        rw [exchange]
        exact h u hu _ mem
      · exact (h u hu v hv).trans ok
    · rcases lt_or_ge (score u (f v)) (score u v) with bad|ok
      · have pu := right u v nv.1 bad
        have mem : f u ∈ A := Classical.byContradiction fun e ↦ mu ⟨pu, e⟩
        rw [← exchange]
        exact h _ mem v hv
      · exact (h u hu v hv).trans ok
    · exact h u hu v hv

-- A rank is 0,1,2,3 for masked zero, unmasked zero, masked one, unmasked one.
-- In the first step toggle the bit at a fixed mask. Losing an agreement means
-- the other bit was also zero.
def agree (x y : Bool) (masked : Bool) : ℕ := if !masked && (x == y) then 1 else 0

theorem raiseLocal : ∀ (x y m : Bool),
    agree (!x) (!y) m = agree x y m ∧
    (x = false → agree (!x) y m < agree x y m → y = false) ∧
    (y = false → agree x (!y) m < agree x y m → x = false) := by decide

def shared (x y : Fin 4) : ℕ := if x = 3 ∧ 2 ≤ y then 1 else 0

def localCount (x y z w : Fin 4) := shared x z + shared y w

set_option maxRecDepth 4096 in
set_option maxHeartbeats 1200000 in
theorem swapLocal : ∀ (x y z w : Fin 4),
    localCount y x w z = localCount x y z w ∧
    (x < y → localCount y x z w < localCount x y z w → z < w) ∧
    (z < w → localCount x y w z < localCount x y z w → x < y) := by decide

#print axioms compression
#print axioms raiseLocal
#print axioms swapLocal

end MaskWalk
