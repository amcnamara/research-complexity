import Std

namespace UnaryClock

/-- An inner timer returns with its scanners restored. Each iteration
    adds a step. Rewinding adds one more step per position visited. -/
def ticks (c k : Nat) : Nat → Nat
  | 0 => c
  | a+1 => (ticks c k a + 2) * (k+1)

theorem long_enough (c k a : Nat) :
    c * (k+1)^a ≤ ticks c k a := by
  induction a with
  | zero => simp [ticks]
  | succ a ih =>
    rw [Nat.pow_succ, ← Nat.mul_assoc, ticks]
    exact Nat.mul_le_mul_right _ (by omega)

def total (c a k : Nat) := 2*k + 4 + ticks c k a

theorem threshold (c a k n : Nat) :
    total c a k ≤ total c a n ↔ k ≤ n := by
  have mono (i j : Nat) (h : i ≤ j) : ticks c i a ≤ ticks c j a := by
    induction a with
    | zero => exact Nat.le_refl _
    | succ a ih =>
      simp only [ticks]
      exact Nat.mul_le_mul (Nat.add_le_add_right ih _) (Nat.succ_le_succ h)
  unfold total
  constructor
  · intro h
    by_cases hn : n ≤ k
    · have := mono n k hn
      omega
    · omega
  · intro h
    have := mono k n h
    omega

#print axioms long_enough
#print axioms threshold
end UnaryClock
