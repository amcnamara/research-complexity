import Mathlib.Data.Set.Basic
import Mathlib.Data.Nat.Basic

namespace Tour
variable {X A B : Type}

/-- Each entry is required to handle only one pair of colour classes. -/
theorem assemble (f : X → A) (g : X → B)
    (U V : Set X) (gate : A → B → X → Prop)
    (onRows : ∀ x ∈ U, ∀ b, gate (f x) b x)
    (onCols : ∀ x ∈ V, ∀ a, ¬gate a (g x) x) :
    (∀ x ∈ U, ∃ a, ∀ b, gate a b x) ∧
    (∀ x ∈ V, ¬∃ a, ∀ b, gate a b x) := by
  refine ⟨fun x hx => ⟨f x, onRows x hx⟩, ?_⟩
  rintro x hx ⟨a,h⟩
  exact onCols x hx a (h (g x))

/-- Drop the positive cases with a cheap certificate, or equality
with an old vector, and the negatives rejected by a cheap flag. -/
theorem localise (guard claim keep old test : Prop) :
    ((guard ∧ keep ∧ (¬claim → ¬old → test)) →
       (guard ∧ keep ∧ (claim ∨ old ∨ test))) ∧
    ((guard → keep → ¬claim ∧ ¬old ∧ ¬test) →
       ¬(guard ∧ keep ∧ (claim ∨ old ∨ test))) := by
  constructor
  · intro row
    exact ⟨row.1, row.2.1, by
      by_cases h : claim
      · exact Or.inl h
      by_cases k : old
      · exact Or.inr (Or.inl k)
      exact Or.inr (Or.inr (row.2.2 h k))⟩
  · rintro col ⟨g, h, (a|b|t)⟩
    · exact (col g h).1 a
    · exact (col g h).2.1 b
    · exact (col g h).2.2 t

theorem gates (m c : ℕ) (positive : 1 ≤ c) (size : m ≤ c*c) :
    m*(c+1) ≤ 2*(c*c*c) := by
  calc
    _ ≤ (c*c)*(c+c) := Nat.mul_le_mul size (by omega)
    _ = _ := by
      rw [Nat.mul_add]
      omega

theorem passage (x a b y d e : ℕ)
    (order : x ≤ a) (hard : a < b) (under : b ≤ y)
    (next : d < e) (fit : e ≤ x) :
    d < x ∧ x < y ∧ ∀ i, d < i ∧ i ≤ e → ¬(a < i ∧ i ≤ b) := by
  refine ⟨by omega,by omega,?_⟩
  · intro i hi
    omega

/-- A word that is constant on each colour forces strict order by
every affordable tie test, even for a different permutation of the bits. -/
theorem colours (read : A → ℕ) (u v : A)
    (guard : read v ≤ read u → False) : read u < read v := Nat.lt_of_not_ge guard

#print axioms assemble
#print axioms localise
#print axioms gates
#print axioms passage
#print axioms colours
end Tour
