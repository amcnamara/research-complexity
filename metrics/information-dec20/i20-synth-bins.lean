import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace BinChain

/-- First supply a bits. Each subsequent block uses min(a,b) of the b
recovered bits and replenishes a-b (natural subtraction). -/
theorem bootstrap (a b j : ℕ) :
    a + j*(a-b) = (j+1)*(a-b) + min a b := by
  rw [Nat.add_mul, Nat.one_mul]
  omega

/-- For a,b normalized by block length, h is the ideal incoming rate
and g the available conditional entropy. -/
theorem topup (a b h g d : ℝ) (ha : a ≤ h) (hb : g-d ≤ b) (hd : 0 ≤ d) :
    max (a-b) 0 ≤ max (h-g) 0 + d := by
  exact max_le (by linarith [le_max_left (h-g) (0:ℝ)])
    (by linarith [le_max_right (h-g) (0:ℝ)])

/-- Exact tradeoff between a shortfall of fresh seed and spare wire. -/
theorem wire (f r s F R C : ℝ) (hf : F ≤ f) (hr : R ≤ r) (hs : 0 ≤ s) :
    max (C-R) 0 ≤ s+(f-F)+(r-R) ↔ F+C ≤ f+r+s := by
  rw [max_le_iff]
  constructor
  · intro h
    linarith [h.1]
  · intro h
    constructor <;> linarith

/-- Total variation error when each step forgets private data and
only the scored outputs and next seed pair persist. -/
theorem accumulate (E : ℕ → ℝ) (d : ℝ) (start : E 0 = 0)
    (step : ∀ k, E (k+1) ≤ E k+d) (n : ℕ) : E n ≤ n*d := by
  induction n with
  | zero => simp [start]
  | succ k ih =>
    rw [Nat.cast_succ, add_mul, one_mul]
    exact (step k).trans (add_le_add_right ih d)

#print axioms bootstrap
#print axioms topup
#print axioms wire
#print axioms accumulate
end BinChain
