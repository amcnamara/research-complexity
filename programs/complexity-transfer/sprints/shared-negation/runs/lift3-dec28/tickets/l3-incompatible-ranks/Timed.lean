import Mathlib.Data.Nat.Basic

namespace Timed

def phase (b a j0 jf : ℕ) := 4 * (2*b+a) + j0 + jf

theorem zeroCase {b a j0 jf : ℕ}
    (ha : a ≤ 1) (h0 : j0 ≤ 1) (hf : jf ≤ 1)
    (p : phase b a j0 jf = 4) :
    b = 0 ∧ a = 1 ∧ j0 = 0 ∧ jf = 0 := by
  unfold phase at p
  omega

theorem oneCase {b a j0 jf : ℕ}
    (ha : a ≤ 1) (h0 : j0 ≤ 1) (hf : jf ≤ 1)
    (p : phase b a j0 jf = 6) :
    b = 0 ∧ a = 1 ∧ j0 = 1 ∧ jf = 1 := by
  unfold phase at p
  omega

/-- Compare an integer with a digit appended, even when the
candidate digit at a wrong prefix is arbitrary. -/
theorem cut (w r q x y : ℕ) (hx : x < w) (hy : y < w) :
    w * q + y ≤ w * r + x ↔ q < r ∨ (q ≤ r ∧ y ≤ x) := by
  have step : ∀ i j, i < j → w * i + w ≤ w * j := by
    intro i j h
    rw [← Nat.mul_succ]
    exact Nat.mul_le_mul_left _ h
  rcases Nat.lt_trichotomy q r with low | same | high
  · have := step _ _ low
    omega
  · subst r
    omega
  · have := step _ _ high
    omega

theorem parity (tag p j : ℕ) : ((2*j) * p + tag) % 2 = tag % 2 := by
  rw [Nat.mul_assoc]
  omega

theorem chain {α : Type} (window : ℕ → ℕ) (v : ℕ → α)
    (inc : ∀ i, window i ≤ window (i+1))
    (flat : ∀ i, window i = window (i+1) → v i = v (i+1))
    [DecidableEq α] (t : ℕ) :
    (if v t = v (t+1) then 0 else 1 : ℕ) ≤ window (t+1) - window t := by
  split
  · omega
  · have := inc t
    have := mt (flat t) (by assumption)
    omega

#print axioms zeroCase
#print axioms oneCase
#print axioms cut
#print axioms parity
#print axioms chain
end Timed
