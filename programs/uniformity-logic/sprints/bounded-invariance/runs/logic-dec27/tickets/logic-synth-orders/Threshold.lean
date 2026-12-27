import Std

namespace OrderedThreshold

-- A unary colour on a line, read strictly before the anchor i.
def chain (p : Nat → Prop) : Nat → Nat → Prop
  | 0, _ => True
  | k+1, i => ∃ j, j < i ∧ p j ∧ chain p k j

def amount (p : Nat → Prop) [DecidablePred p] : Nat → Nat
  | 0 => 0
  | i+1 => amount p i + if p i then 1 else 0

theorem earlier (p : Nat → Prop) [DecidablePred p] (k i : Nat) :
    chain p k i ↔ k ≤ amount p i := by
  induction i generalizing k with
  | zero => cases k <;> simp [chain, amount]
  | succ i ih =>
    cases k with
    | zero => simp [chain]
    | succ k =>
      have step : chain p (k+1) (i+1) ↔
          chain p (k+1) i ∨ (p i ∧ chain p k i) := by
        simp only [chain]
        constructor
        · rintro ⟨j, hj, a, b⟩
          rcases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ hj) with h | h
          · exact Or.inl ⟨j, h, a, b⟩
          · subst j
            exact Or.inr ⟨a, b⟩
        · rintro (⟨j, hj, a, b⟩ | ⟨a, b⟩)
          · exact ⟨j, by omega, a, b⟩
          · exact ⟨i, by omega, a, b⟩
      rw [step, ih, ih, amount]
      by_cases h : p i <;> simp [h] <;> omega

theorem capped (k m d b : Nat) (hd : d ≤ b) :
    min k (min (k + b) m - d) = min k (m - d) := by omega

theorem combine (k x y : Nat) :
    min k (min k x + min k y) = min k (x + y) := by omega

#print axioms earlier
#print axioms capped
#print axioms combine
end OrderedThreshold
