import Std

namespace Region.Projection

variable {X I R : Type}

/-- Index i fixes a region and an allowed partial assignment outside it.
    The empty region is allowed for the raw observations. -/
def localTest (C : X → Prop) (inside : I → X → R) (matchesAt : I → X → Prop)
    (i : I) (x : X) : Prop :=
  ∃ y, C y ∧ matchesAt i y ∧ inside i y = inside i x

/-- The regional test is an alternative to a disagreement outside. -/
def passes (C : X → Prop) (inside : I → X → R) (matchesAt : I → X → Prop)
    (x : X) : Prop :=
  ∀ i, localTest C inside matchesAt i x ∨ ¬matchesAt i x

theorem accepts (C : X → Prop) (inside : I → X → R) (matchesAt : I → X → Prop)
    {x : X} (hx : C x) : passes C inside matchesAt x := by
  intro i
  by_cases h : matchesAt i x
  · exact Or.inl ⟨x, hx, h, rfl⟩
  · exact Or.inr h

/-- Each observation can use a different member of C. -/
theorem noCertificate (C : X → Prop) (inside : I → X → R)
    (matchesAt : I → X → Prop) {x : X} (hx : passes C inside matchesAt x)
    (clause : X → Prop) (holds : ∀ y, C y → clause y)
    (i : I) (h : matchesAt i x) :
    ¬ (∀ y, matchesAt i y → inside i y = inside i x → ¬clause y) := by
  obtain ⟨y, hy, hm, he⟩ := (hx i).resolve_right (fun e => e h)
  intro fail
  exact fail y hm he (holds y hy)

/-- Rejection on [a,b] with accepted neighbors whenever they exist.
    The observation fixes i of the t ones and j of the s-t zeros. -/
theorem interval (reject : Nat → Prop) (s t a b i j : Nat)
    (left : a ≤ t) (right : t ≤ b) (last : b ≤ s)
    (ones : i ≤ t) (zeros : j + t ≤ s)
    (gap : ∀ z, a ≤ z → z ≤ b → reject z)
    (lo : 0 < a → ¬reject (a - 1)) (hi : b < s → ¬reject (b + 1)) :
    (∀ z, i ≤ z → z + j ≤ s → reject z) ↔ a ≤ i ∧ s - b ≤ j := by
  constructor
  · intro cert
    constructor
    · by_cases h : a ≤ i
      · exact h
      · exact False.elim (lo (by omega) (cert (a - 1) (by omega) (by omega)))
    · by_cases h : s - b ≤ j
      · exact h
      · exact False.elim (hi (by omega) (cert (b + 1) (by omega) (by omega)))
  · rintro ⟨_, _⟩ z _ _
    exact gap z (by omega) (by omega)

#print axioms accepts
#print axioms noCertificate
#print axioms interval

end Region.Projection
