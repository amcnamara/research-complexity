import Mathlib.Data.Nat.Basic
import Mathlib.Tactic.Linarith

namespace InternalProgress

/-- Choose a reachable state of maximum dimension subject to the ratio.
If it misses the goal, every strict enlargement violates the ratio, and
so does each incremental cost from this same state. -/
theorem alternative {X : Type*} (inside outside : X → ℕ) (valid goal : X → Prop)
    (t b : ℕ) (pos : 0 < t)
    (raw : ∃ x, valid x ∧ inside x = 0 ∧ outside x = 0)
    (limit : ∀ x, valid x → inside x ≤ t) :
    (∃ x, valid x ∧ goal x ∧ inside x + outside x ≤ t+b) ∨
    (∃ x, valid x ∧ ¬goal x ∧ t * outside x ≤ b * inside x ∧
      inside x + outside x ≤ t+b ∧
      ∀ y, valid y → inside x + outside x < inside y + outside y →
        b * inside y + t * outside x < b * inside x + t * outside y) := by
  have bound : ∀ x, valid x → t * outside x ≤ b * inside x →
      inside x + outside x ≤ t+b := by
    intro x hx cheap
    have hi := limit x hx
    have he := cheap.trans (Nat.mul_le_mul_left b hi)
    rw [Nat.mul_comm b t] at he
    exact Nat.add_le_add hi (Nat.le_of_mul_le_mul_left he pos)
  suffices aux : ∀ n : ℕ, ∀ x, valid x → t * outside x ≤ b * inside x →
      t+b ≤ inside x + outside x + n →
      (∃ y, valid y ∧ goal y ∧ inside y + outside y ≤ t+b) ∨
      (∃ y, valid y ∧ ¬goal y ∧ t * outside y ≤ b * inside y ∧
        inside y + outside y ≤ t+b ∧
        ∀ z, valid z → inside y + outside y < inside z + outside z →
          b * inside z + t * outside y < b * inside y + t * outside z) by
    obtain ⟨x,hx,i,e⟩ := raw
    exact aux (t+b) x hx (by simp [e]) (by omega)
  intro n
  induction n using Nat.strong_induction_on with
  | h n ih =>
    intro x hx cheap room
    by_cases g : goal x
    · exact .inl ⟨x, hx, g, bound x hx cheap⟩
    by_cases step : ∃ y, valid y ∧ t * outside y ≤ b * inside y ∧
        inside x + outside x < inside y + outside y
    · obtain ⟨y, hy, cost, gain⟩ := step
      have budget := bound y hy cost
      exact ih (n-1) (by omega) y hy cost (by omega)
    · refine .inr ⟨x, hx, g, cheap, bound x hx cheap, ?_⟩
      intro y hy more
      have high : b * inside y < t * outside y :=
        lt_of_not_ge fun h => step ⟨y, hy, h, more⟩
      omega

#print axioms alternative
end InternalProgress
