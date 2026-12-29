import Mathlib.Data.Nat.Basic

namespace Hidden

/-- Positive lower cuts of both children at a known exact parent cut. -/
theorem splitSum (a b i j : ℕ) (tight : a + b = i + j)
    (ha : i ≤ a) (hb : j ≤ b) : i = a ∧ j = b := by omega

/-- On a non-default rank the cut omitting this flag is its complement.
    Here n counts the other unary flags, cap is the maximum raw count. -/
theorem omission (cap k r n bit : ℕ)
    (fits : n + bit ≤ cap) (rank : r = k + 1 - (cap - (n + bit)))
    (active : r > 0) :
    (n ≥ cap - (k + 1 - r) ↔ bit = 0) := by omega

/-- A retained coordinate pair with a fixed XOR containing both
    activations cannot be the projection of a Cartesian product. -/
theorem tied (pair : Bool → Bool → Prop) (off : Bool)
    (legal : ∀ a b, pair a b → (a ^^ b) = off)
    (left : ∃ b, pair false b) (right : ∃ b, pair true b) :
    ¬ (∀ a b c d, pair a b → pair c d → pair a d) := by
  obtain ⟨b,hb⟩ := left
  obtain ⟨d,hd⟩ := right
  intro prod
  have h := (legal _ _ (prod _ _ _ _ hb hd)).trans (legal _ _ hd).symm
  cases d <;> contradiction

variable {V : Type}

/-- Bounded paths include zero steps. -/
def path (adj : V → V → Prop) : ℕ → V → V → Prop
  | 0, u, v => u = v
  | n+1, u, v => path adj n u v ∨ ∃ w, adj u w ∧ path adj n w v

/-- For starts in a closed good region the local recurrence in (3)
    computes the complement at all targets. Nothing is assumed about
    the values of the circuit outside the region. -/
theorem avoids (good : V → Prop) (adj : V → V → Prop) (neg : ℕ → V → V → Prop)
    (closed : ∀ u w, good u → adj u w → good w)
    (init : ∀ u v, good u → (neg 0 u v ↔ u ≠ v))
    (step : ∀ n u v, good u →
      (neg (n+1) u v ↔ neg n u v ∧ ∀ w, adj u w → neg n w v))
    (n : ℕ) : ∀ u v, good u → (neg n u v ↔ ¬path adj n u v) := by
  induction n with
  | zero => exact init
  | succ n ih =>
    intro u v hu
    rw [step n u v hu, path, ih u v hu]
    constructor
    · rintro ⟨old,all⟩ (short | ⟨w,hw,p⟩)
      · exact old short
      · exact (ih w v (closed u w hu hw)).mp (all w hw) p
    · intro h
      exact ⟨fun t => h (.inl t), fun w hw =>
        (ih w v (closed u w hu hw)).mpr fun t => h (.inr ⟨w,hw,t⟩)⟩

#print axioms splitSum
#print axioms omission
#print axioms tied
#print axioms avoids
end Hidden
