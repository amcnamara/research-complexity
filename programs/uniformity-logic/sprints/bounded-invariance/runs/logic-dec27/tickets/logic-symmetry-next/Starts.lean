import Std

namespace TextStarts

/- Index by auxiliary traversal rank. D i means that the step out
   of rank i in this traversal is also a length-K edge walk. -/
def marked (D : Nat → Prop) (i : Nat) : Prop :=
  i = 0 ∨ (i = 1 ∧ D 0) ∨ (D i ∧ D (i+1)) ∨
  (∃ j, i = j+1 ∧ D j ∧ D (j+1)) ∨ (∃ j, i = j+2 ∧ D j ∧ D (j+1))

variable {n m : Nat} {D : Nat → Prop}

/-- In a properly encoded suffix matches cross group boundaries.
    Two consecutive steps cannot both cross boundaries. -/
theorem isolated (hm : 2 ≤ m)
    (boundary : ∀ i, n ≤ i → D i → ∃ p, i+1 = n+p*m) :
    ∀ i, n ≤ i → D i → ¬ D (i+1) := by
  intro i hi h j
  obtain ⟨p, hp⟩ := boundary i hi h
  obtain ⟨q, hq⟩ := boundary (i+1) (by omega) j
  by_cases le : q ≤ p
  · have := Nat.mul_le_mul_right m le
    omega
  · have e := Nat.mul_le_mul_right m (show p+1 ≤ q by omega)
    rw [Nat.add_mul, Nat.one_mul] at e
    omega

theorem exact_starts (hn : 0 < n)
    (front : ∀ i, i < n → (D i ↔ i+1 < n))
    (tail : ∀ i, n ≤ i → D i → ¬ D (i+1)) (i : Nat) :
    marked D i ↔ i < n := by
  have two (j : Nat) (h : D j) (g : D (j+1)) : j+2 < n := by
    have hj : j < n := by
      by_cases e : j < n
      · exact e
      · exact False.elim (tail j (by omega) h g)
    exact (front _ ((front _ hj).mp h)).mp g
  constructor
  · rintro (h | ⟨h, d⟩ | ⟨d,e⟩ | ⟨j,h,d,e⟩ | ⟨j,h,d,e⟩)
    · omega
    · have := (front _ hn).mp d
      omega
    · have := two _ d e
      omega
    · have := two _ d e
      omega
    · have := two _ d e
      omega
  · intro h
    by_cases a : i = 0
    · exact .inl a
    by_cases b : i = 1
    · exact .inr (.inl ⟨b, (front 0 hn).mpr (by omega)⟩)
    have w (j : Nat) (e : j+1 < n) : D j := (front j (by omega)).mpr e
    exact .inr (.inr (.inr (.inr ⟨i-2, by omega, w _ (by omega), w _ (by omega)⟩)))

/-- The local predecessor condition enforces an initial segment. -/
theorem initial (A : Nat → Prop) (step : ∀ i, A (i+1) → A i)
    (i j : Nat) (h : i ≤ j) (hj : A j) : A i := by
  induction j with
  | zero => simpa [show i = 0 by omega] using hj
  | succ j ih =>
    by_cases he : i = j+1
    · exact he.symm ▸ hj
    · exact ih (by omega) (step j hj)

#print axioms isolated
#print axioms exact_starts
#print axioms initial
end TextStarts
