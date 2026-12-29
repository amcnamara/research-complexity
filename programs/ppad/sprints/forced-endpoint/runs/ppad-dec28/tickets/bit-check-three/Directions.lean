import Mathlib.Data.Fintype.EquivFin
import Mathlib.Data.Finite.Card

namespace Directions

variable {V : Type} (s p : V → V) (z : V)

def tail (x : V) := p (s x) = x
def head (x : V) := s (p x) = x

def endpoint (x : V) := x ≠ z ∧
  ((tail s p x ∧ ¬head s p x) ∨ (head s p x ∧ ¬tail s p x))

def full (x : V) := ¬tail s p x ∨ (x ≠ z ∧ ¬head s p x)

theorem split (x : V) :
    full s p z x ↔ (x = z ∧ ¬tail s p z) ∨ endpoint s p z x ∨
      (x ≠ z ∧ ¬tail s p x ∧ ¬head s p x) := by
  by_cases e : x = z
  · subst x; simp [full, endpoint]
  by_cases ht : tail s p x <;> by_cases hh : head s p x <;>
    simp [full, endpoint, e, ht, hh]

theorem coincide (ok : tail s p z) (covered : ∀ x, tail s p x ∨ head s p x)
    (x : V) : full s p z x ↔ endpoint s p z x := by
  rw [split]
  rcases covered x with h | h <;> simp [ok,h]

theorem mapped (x : V) (hx : tail s p x) : head s p (s x) := by
  unfold head
  rw [show p (s x) = x from hx]

-- A finite valid source gives a genuine nonzero sink, regardless of
-- any loops or isolated vertices. No uniqueness is used.
theorem sink [Fintype V] (pred : p z = z) (step : s z ≠ z) (hz : tail s p z) :
    ∃ y, y ≠ z ∧ head s p y ∧ ¬tail s p y := by
  classical
  have h0 : ¬head s p z := by unfold head; rw [pred]; exact step
  apply Classical.byContradiction
  intro none
  have closed (y : V) (hy : head s p y) : tail s p y := by
    apply Classical.byContradiction
    intro hn
    exact none ⟨y,fun e => h0 (e ▸ hy),hy,hn⟩
  let f : {x // tail s p x} → {x // tail s p x} :=
    fun x => ⟨s x.val,closed _ (mapped s p _ x.property)⟩
  have inj : Function.Injective f := by
    intro x y eq
    have he : s x.val = s y.val := congrArg Subtype.val eq
    exact Subtype.ext (x.property.symm.trans ((congrArg p he).trans y.property))
  have onto := Finite.surjective_of_injective inj
  obtain ⟨x,hx⟩ := onto ⟨z,hz⟩
  have e : s x.val = z := congrArg Subtype.val hx
  exact h0 (e ▸ mapped s p x.val x.property)

theorem fullTotal [Fintype V] (pred : p z = z) (step : s z ≠ z) :
    ∃ x, full s p z x := by
  by_cases hz : tail s p z
  · obtain ⟨x,_,_,h⟩ := sink s p z pred step hz
    exact ⟨x, .inl h⟩
  · exact ⟨z, .inl hz⟩

#print axioms split
#print axioms coincide
#print axioms sink
#print axioms fullTotal

end Directions
