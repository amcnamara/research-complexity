import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The boundary is the last word of the lower half of the still valid
prefix interval. Once a pair forces the comparison, nothing is assumed
about the rest of the circuit. -/
namespace PairCredit

structure Step where
  boundary : Nat
  incoming : Bool
  supply : Bool

def valid (p q t : Nat) (last : Bool) : List Step → Prop
  | [] => (last = true ↔ t ≤ p + q)
  | a :: l =>
    (a.incoming = true ↔ a.boundary < p) ∧
    (a.supply = true ↔ t ≤ a.boundary + q) ∧
    (a.incoming ≠ a.supply → valid p q t last l)

def fold (last : Bool) : List Step → Bool
  | [] => last
  | a :: l => (a.incoming && a.supply) ||
    ((a.incoming || a.supply) && fold last l)

theorem compare {p q t : Nat} {last : Bool} {l : List Step}
    (ok : valid p q t last l) :
    (fold last l = true ↔ t ≤ p + q) ∧
    (t = p + q → ∀ a ∈ l, a.supply = !a.incoming) := by
  induction l with
  | nil => exact ⟨ok, by simp⟩
  | cons a l ih =>
    obtain ⟨hi, hs, ht⟩ := ok
    by_cases he : a.incoming = a.supply
    · cases e : a.incoming <;> simp [fold, ← he, e] at hi hs ⊢ <;>
        constructor <;> omega
    · obtain ⟨tail, replay⟩ := ih (ht he)
      constructor
      · have h : fold last (a :: l) = fold last l := by
          cases h₁ : a.incoming <;> cases h₂ : a.supply <;>
            simp_all [fold]
        rw [h, tail]
      · intro eq b hb
        rcases List.mem_cons.mp hb with rfl | hb
        · cases h₁ : b.incoming <;> cases h₂ : b.supply <;> simp_all
        · exact replay eq b hb

def price (a b k : Nat) : Nat :=
  (k + 2) * (a + (k + 1) * b + 4 * k + (k + 1) * (34 * k + 32)) + k + 1

theorem budget {a b s P k : Nat} (ha : a ≤ s) (hb : b ≤ s) (hp : k + 1 ≤ P) :
    price a b k ≤ 80 * (s + P) * (k + 1)^2 := by
  have h1 := Nat.mul_le_mul_left (k + 2) ha
  have h2 := Nat.mul_le_mul_left ((k + 2) * (k + 1)) hb
  have h3 := Nat.mul_le_mul_left (80 * (k + 1)^2) hp
  unfold price
  have h4 : 0 ≤ s * k ^ 2 := Nat.zero_le _
  have h5 : 0 ≤ s * k := Nat.zero_le _
  have h6 : 0 ≤ k ^ 3 := Nat.zero_le _
  have h7 : 0 ≤ k ^ 2 := Nat.zero_le _
  linarith [Nat.zero_le s, Nat.zero_le k]

#print axioms compare
#print axioms budget
end PairCredit
