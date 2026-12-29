import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Prod

namespace Residual

/-- At least one sixth of the terminals qualify on each side. -/
theorem triples (m a s : ℕ) (cap : s ≤ m + 2*a) (balance : 4*m ≤ 3*s) :
    m ≤ 6*a := by omega

/-- Outcomes of the two arms of the junction when its supply is pinned. -/
theorem junction (J matchOK : Prop) :
    (∃ u t : Bool, u ≠ t ∧ (u = true → J) ∧ (t = true → matchOK)) ↔
    J ∨ matchOK := by
  constructor
  · rintro ⟨u,t,h,a,b⟩
    cases u <;> cases t <;> simp_all
  · rintro (j|m)
    · exact ⟨true,false,by simp [j]⟩
    · exact ⟨false,true,by simp [m]⟩

/-- If the all-label conjunction is too small to decide the hard bit,
one common failure passes the entire bank at every label pair. -/
theorem common {Z X I : Type*} (J : Z → Prop) (pass : Z → X → X → I → Prop)
    (sound : ∀ z, J z → ∀ x y i, pass z x y i)
    (gap : ¬∀ z, J z ↔ ∀ x y i, pass z x y i) :
    ∃ z, ¬J z ∧ ∀ x y i, pass z x y i := by
  by_contra blocked
  exact gap fun z => ⟨sound z, fun h => by
    by_contra no
    exact blocked ⟨z,no,h⟩⟩

/-- Natural-number topological order. Local agreement compares a gate on
a cross to the match on that gate's side. A crossing wire with equal
records has the same matched value on its two sides. -/
theorem injective {X R : Type*}
    (value : X → X → ℕ → Bool) (owner : ℕ → Bool) (edge : ℕ → ℕ → Prop)
    (out : ℕ) (record : X → R)
    (answer : ∀ x y, value x y out = true ↔ x = y)
    (cross : ∀ x y, record x = record y →
      ∀ j i, edge j i → owner j ≠ owner i → value x x j = value y y j)
    (localGate : ∀ x y i, (∀ j, j < i → edge j i → value x y j =
        (if owner i then value x x j else value y y j)) →
      value x y i = (if owner i then value x x i else value y y i)) :
    Function.Injective record := by
  intro x y eq
  have same : ∀ i, value x y i =
      (if owner i then value x x i else value y y i) := by
    intro i
    induction i using Nat.strongRecOn with
    | ind i ih =>
      apply localGate x y i
      intro j lt wire
      rw [ih j lt]
      by_cases h : owner j = owner i
      · rw [h]
      · rw [cross x y eq j i wire h]
        simp
  apply (answer x y).mp
  rw [same out, (answer x x).mpr rfl, (answer y y).mpr rfl]
  simp

theorem budget {X A B D : Type*} [Fintype X] [Fintype A] [Fintype B] [Fintype D]
    (desc : X → A × B × D) (inj : Function.Injective desc) :
    Fintype.card X ≤ Fintype.card A * (Fintype.card B * Fintype.card D) := by
  simpa only [Fintype.card_prod] using Fintype.card_le_of_injective desc inj

#print axioms triples
#print axioms junction
#print axioms common
#print axioms injective
#print axioms budget

end Residual
