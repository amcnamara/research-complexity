import Mathlib.Tactic

namespace LiftThree.Guard.Prices

/-- Thinning within a dyadic class restores its intended mean. -/
theorem mean (n t A p f : ℝ) (hn : n ≠ 0) (ht : t ≠ 0) :
    n * (A * p / (t^2*n)) * (t*f) = A*p*(f/t) := by
  field_simp
  ring

/-- Exact error of the two positive group readouts, with either
    choice made before evaluating the circuit. -/
theorem compaction (n : ℕ) :
    n/2 + (n+1)/2 = n ∧ 2*(n/2) ≤ n ∧ n ≤ 2*((n+1)/2) ∧
    n ≤ 2*(n/2) + 1 ∧ 2*((n+1)/2) ≤ n+1 := by
  omega

/-- Deterministic number of incoming signals at a later level. -/
theorem wires (m n : ℕ → ℕ) (init : m 0 = n 0)
    (step : ∀ i, m (i+1) = n (i+1) + (m i + 1)/2) (j : ℕ) :
    2^j * m j ≤ (∑ i ∈ Finset.range (j+1), 2^i * n i) + 2^j := by
  induction j with
  | zero => simp [init]
  | succ j ih =>
    rw [Finset.sum_range_succ, step j, pow_succ]
    have r : 2 * ((m j + 1) / 2) ≤ m j + 1 := by omega
    have h := Nat.mul_le_mul_left (2^j) r
    nlinarith

/-- Physical variance budget for a group count at one level. -/
theorem squares (p m a : ℝ) (hp : 0 < p) (groups : a ≤ m/(2*p)+1) :
    p*a ≤ m/2+p := by
  calc
    _ ≤ p*(m/(2*p)+1) := mul_le_mul_of_nonneg_left groups hp.le
    _ = _ := by field_simp; ring

/-- Only the paid part changes under sampling and compaction. -/
theorem remainingGap (x y u v a b h : ℝ) (gap : 4*h ≤ (x+a)-(y+b))
    (low : |u-x| ≤ h) (high : |v-y| ≤ h) : 2*h ≤ (u+a)-(v+b) := by
  have p := abs_le.mp low
  have q := abs_le.mp high
  linarith

/-- The unary carry test, with no complemented bit. -/
theorem carry (raw prev : ℕ) : (raw + prev/2)/2 = (2*raw + prev)/4 := by
  omega

#print axioms mean
#print axioms compaction
#print axioms wires
#print axioms squares
#print axioms remainingGap
#print axioms carry

end LiftThree.Guard.Prices
