import Mathlib.Tactic

namespace BlockImages

variable {I D J : Type}

abbrev MatrixBits (I J : Type) := I → J → Prop

def hit (x : MatrixBits I D) (y : MatrixBits D J) (i : I) (j : J) : Prop :=
  ∃ k, x i k ∧ y k j

def pin (i : I) (k : D) : MatrixBits I D := fun a b => a=i ∧ b=k

def left (i : I) (s : D → Prop) : MatrixBits I D := fun a k => a ≠ i ∨ s k

def right (j : J) (s : D → Prop) : MatrixBits D J := fun k a => a ≠ j ∨ ¬ s k

/-- Signed observations are first specialized to zero and singleton patterns.
    Positives on matched singletons and one zero per disjoint saturated pair
    determine every output of the monotone product on arbitrary arrays. -/
theorem force (C : MatrixBits I D → MatrixBits D J → MatrixBits I J)
    (mono : ∀ x y x' y', x ≤ x' → y ≤ y' → C x y ≤ C x' y')
    (singleton : ∀ i k j, C (pin i k) (pin k j) i j)
    (sat : ∀ i j s, ¬ C (left i s) (right j s) i j) :
    ∀ x y i j, C x y i j ↔ hit x y i j := by
  intro x y i j
  constructor
  · intro h
    by_contra bad
    apply sat i j (x i)
    apply mono x y _ _ _ _ i j h
    · intro a k ha
      by_cases e : a = i
      · subst a
        exact Or.inr ha
      · exact Or.inl e
    · intro k a ha
      by_cases e : a = j
      · subst a
        exact Or.inr (fun hx => bad ⟨k, hx, ha⟩)
      · exact Or.inl e
  · rintro ⟨k, hx, hy⟩
    apply mono (pin i k) (pin k j) x y _ _ i j (singleton i k j)
    · rintro a b ⟨rfl,rfl⟩
      exact hx
    · rintro a b ⟨rfl,rfl⟩
      exact hy

/-- A joint pattern of distinct colors can be set to zero or to a single
    available pulse by enabling one channel. -/
theorem singletonColor {A H : Type} (T : Set A) (key : A → H)
    (one : Set.InjOn key T) (high : A → Prop) (a : A)
    (ha : a ∈ T) (present : high a) :
    ∀ t ∈ T, (high t ∧ key t = key a) ↔ t = a := by
  intro t ht
  exact ⟨fun h => one ht ha h.2, fun e => by subst t; exact ⟨present,rfl⟩⟩

/-- The extra inner entry controlled by this row class adjusts the parity. -/
theorem parity (p want : ZMod 2) : p + (want-p) = want := by abel

/-- A gated relay with input u, off coefficient e and output sum x. -/
theorem relay (u e x : ZMod 2) (row : x + e = u) (clean : e = 0) : x = u := by
  simpa [clean] using row

/-- All uncertainty fits in the last f rows of the true projection,
    even when there are both switch permissions and one unused direction. -/
theorem defect (p c k f g : ℕ) (a : c ≤ k) (b : k+1 ≤ f) (d : k < g) :
    p+c ≤ p+g-1 ∧ p+c+1-f ≤ p ∧ c+1 ≤ f := by
  omega

#print axioms force
#print axioms singletonColor
#print axioms parity
#print axioms relay
#print axioms defect
end BlockImages
