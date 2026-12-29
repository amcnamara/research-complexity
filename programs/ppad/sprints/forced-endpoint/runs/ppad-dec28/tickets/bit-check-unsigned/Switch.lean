import Mathlib.Data.Finset.Card

/-! One comparison. The representation of descriptions can be arbitrary.
Only membership in a set of size three triggers any restriction on replies. -/

namespace UnsignedReview

abbrev Bits (m : ℕ) := Fin m → Bool

variable {Code W : Type} {m : ℕ}

/-- Two reference descriptions and one actual printed code per coordinate.
The fixed part is the common visible portion. Every certified hidden word
yields the target, and the required hidden words are all certified. -/
structure Switch (den : Code → Finset W) (base : Bool → Code)
    (query : Fin m → Code) (target : Bits m)
    (fixed : W → Prop) (read : W → Option (Bits m)) : Prop where
  common : ∀ b w, fixed w → w ∈ den (base b)
  sound : ∀ w z, ¬fixed w → read w = some z → z = target
  complete : ∀ b w, ¬fixed w → w ∈ den (base b) → read w = some target
  gates : ∀ i w, w ∈ den (query i) ↔ fixed w ∨
    (¬fixed w ∧ ∃ z, read w = some z ∧ w ∈ den (base (z i)))

variable {den : Code → Finset W} {base : Bool → Code} {query : Fin m → Code}
  {target : Bits m} {fixed : W → Prop} {read : W → Option (Bits m)}

theorem exactCode (s : Switch den base query target fixed read) (i : Fin m) :
    den (query i) = den (base (target i)) := by
  ext w
  rw [s.gates]
  constructor
  · rintro (hf | ⟨hn, z, hz, hw⟩)
    · exact s.common _ _ hf
    · rwa [s.sound w z hn hz] at hw
  · intro hw
    by_cases hf : fixed w
    · exact Or.inl hf
    · exact Or.inr ⟨hf, target, s.complete _ _ hf hw, hw⟩

private theorem polarity (f : Bool → Bool) (h : f false ≠ f true) (b : Bool) :
    (if f false then !(f b) else f b) = b := by
  cases b <;> cases a : f false <;> cases c : f true <;> simp_all

/-- G can be any verification predicate accepting the target. A miss entails
equality of the two reference bits at the proposed visible member. -/
theorem forcedEquality (s : Switch den base query target fixed read)
    (triple : ∀ b, (den (base b)).card = 3)
    (reply : Code → W → Bool)
    (agree : ∀ c d, (den c).card = 3 → den c = den d →
      ∀ w ∈ den c, reply c w = reply d w)
    (u : W) (hu : fixed u) (G : Bits m → Prop) (hg : G target)
    (miss : ∀ flip : Bool, ¬G (fun i =>
      if flip then !(reply (query i) u) else reply (query i) u)) :
    reply (base false) u = reply (base true) u := by
  by_contra diff
  let f := fun b => reply (base b) u
  have same (i : Fin m) : f (target i) = reply (query i) u :=
    agree _ _ (triple _) (exactCode s i).symm u (s.common _ u hu)
  apply miss (f false)
  have recovered : (fun i =>
      if f false then !(reply (query i) u) else reply (query i) u) = target := by
    funext i
    rw [← same i]
    exact polarity f diff (target i)
  rwa [recovered]

#print axioms exactCode
#print axioms forcedEquality
end UnsignedReview
