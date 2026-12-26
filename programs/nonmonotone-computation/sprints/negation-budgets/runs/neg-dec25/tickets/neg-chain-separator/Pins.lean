import Std

/-! Rigidity of the address on the two wires for each bit.
A pin acts on a raw rail. In complemented mode an unpinned rail flips.
Only the first construction needs these pairwise XOR tests. -/

namespace PinnedAddress

abbrev Pins := Bool → Option Bool

def pair (d : Bool) (p : Pins) (x y : Bool) :=
  ∀ b, (p b).getD ((x == b) ^^ d) = (y == b)

theorem consistency {d : Bool} {p : Pins} {x y x' y' : Bool}
    (h : pair d p x y) (k : pair d p x' y') :
    y = y' ∨ (y = (x ^^ d) ∧ y' = (x' ^^ d)) := by
  have a := h true
  have b := k true
  cases e : p true with
  | some v =>
    left
    simp [e] at a b
    exact a.symm.trans b
  | none =>
    right
    simp [e] at a b
    exact ⟨a.symm, b.symm⟩

theorem changedCheck (d x y u v : Bool) (change : y ≠ x)
    (same : v = (u ^^ d)) : (y ^^ v) ≠ ((x ^^ u) ^^ d) := by
  revert change same
  decide +revert

theorem cancel (x y z : Bool) (e : (x ^^ y) = (x ^^ z)) : y = z := by
  revert e
  decide +revert

variable {I : Type}

structure Valid (d : Bool) (p : I → Pins) (q : I → I → Pins) (x y : I → Bool) : Prop where
  field : ∀ i, pair d (p i) (x i) (y i)
  check : ∀ i j, i ≠ j → pair d (q i j) (x i ^^ x j) (y i ^^ y j)

/-- For a fixed changed position and its new value, at most one address
can result. It suffices to assume a change in the first computation. -/
theorem fixedAt {d : Bool} {p : I → Pins} {q : I → I → Pins}
    {x y x' y' : I → Bool} (h : Valid d p q x y) (k : Valid d p q x' y')
    (i : I) (change : y i ≠ x i) (hi : y i = y' i) : y = y' := by
  funext j
  by_cases eq : i = j
  · exact eq ▸ hi
  rcases consistency (h.field j) (k.field j) with hh | ⟨hj, _⟩
  · exact hh
  have diff := changedCheck d _ _ _ _ change hj
  rcases consistency (h.check i j eq) (k.check i j eq) with cc | ⟨he, _⟩
  · rw [hi] at cc
    exact cancel _ _ _ cc
  · exact False.elim (diff he)

/-- In complemented mode, the possible valid addresses are covered by
at most two values. If no two differ the first alternative applies. -/
theorem twoChoices (p : I → Pins) (q : I → I → Pins) :
    (∀ x y x' y', Valid true p q x y → Valid true p q x' y' → y = y') ∨
    ∃ i : I, ∀ x y x' y', Valid true p q x y → Valid true p q x' y' →
        y i = y' i → y = y' := by
  classical
  by_cases h : ∀ i, (p i true).isSome
  · left
    intro x y x' y' a b
    funext i
    have ha := a.field i true
    have hb := b.field i true
    have hc := h i
    cases e : p i true
    · simp [e] at hc
    · simp [e] at ha hb
      exact ha.symm.trans hb
  · right
    obtain ⟨i, hi⟩ := Classical.not_forall.mp h
    refine ⟨i, ?_⟩
    intro x y x' y' a b same
    apply fixedAt a b i _ same
    have ha := a.field i true
    cases e : p i true
    · simp [e] at ha
      cases f : x i <;> cases g : y i <;> simp_all
    · simp [e] at hi

#print axioms fixedAt
#print axioms twoChoices
end PinnedAddress
