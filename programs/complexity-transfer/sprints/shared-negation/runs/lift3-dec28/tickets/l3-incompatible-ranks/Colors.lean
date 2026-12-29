import Mathlib.Data.Nat.Basic

namespace Colors

/-- Each remaining single option in its designated order has
a private coordinate at its turn. An arbitrary number of slots
may be grouped in a physical block. -/
theorem eliminates {G : Type} (n : ℕ) (kept : ℕ → G → Prop)
    (bit : ℕ → G → Prop)
    (down : ∀ t x, kept (t+1) x → kept t x)
    (next : ∀ t, t < n →
      (∀ i, i < t → ∀ x, kept t x → ¬ bit i x) →
      ∀ x, kept (t+1) x → ¬ bit t x) :
    ∀ t, t ≤ n → ∀ i, i < t → ∀ x, kept t x → ¬ bit i x := by
  intro t
  induction t with
  | zero => intro ht i hi; omega
  | succ t ih =>
    intro ht i hi x h
    have old := ih (by omega)
    by_cases hlt : i < t
    · exact old i hlt x (down t x h)
    · have eq : i = t := by omega
      exact eq.symm ▸ next t ht old x h

/-- A last surviving coefficient cannot occur in a nonzero
single-option vector annihilated by all the projected bits. -/
theorem finalStep {G : Type} (z : G) (n : ℕ)
    (bit : ℕ → G → Prop) (option : G → Prop)
    (detect : ∀ x, option x → x ≠ z → ∃ j, j < n ∧ bit j x)
    (x : G) (mem : option x) (off : ∀ i, i < n → ¬bit i x) : x = z := by
  by_contra bad
  obtain ⟨i,hi,one⟩ := detect x mem bad
  exact off i hi one

#print axioms eliminates
#print axioms finalStep
end Colors
