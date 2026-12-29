import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace LastLabels

/-- Good mass is covered. Bad mass pays only on later, opposite winners. -/
theorem step (own tail good bad load err : ℝ)
    (cover : own ≤ good) (disc : good ≤ bad + err)
    (leak : bad ≤ load * tail) :
    own + tail ≤ err + (1 + load) * tail := by
  linarith

noncomputable def factor (b : ℕ → ℝ) : ℕ → ℝ
  | 0 => 1
  | n+1 => (1+b n) * factor b n

noncomputable def total (e : ℕ → ℝ) : ℕ → ℝ
  | 0 => 0
  | n+1 => total e n + e n

theorem oneFactor (b : ℕ → ℝ) (hb : ∀ i, 0 ≤ b i) (n : ℕ) :
    1 ≤ factor b n := by
  induction n with
  | zero => simp [factor]
  | succ n ih =>
    rw [factor]
    exact one_le_mul_of_one_le_of_one_le (le_add_of_nonneg_right (hb n)) ih

/-- Number runs from highest priority down. m i is the mass already assigned. -/
theorem accumulate (b e m : ℕ → ℝ) (hb : ∀ i, 0 ≤ b i) (he : ∀ i, 0 ≤ e i)
    (h0 : m 0 = 0)
    (update : ∀ i, m (i+1) ≤ e i + (1 + b i) * m i) (n : ℕ) :
    m n ≤ factor b n * total e n := by
  induction n with
  | zero => simp [h0, total]
  | succ n ih =>
    have h1 := mul_le_mul_of_nonneg_left ih (add_nonneg zero_le_one (hb n))
    have h2 := mul_le_mul_of_nonneg_right (oneFactor b hb (n+1)) (he n)
    rw [factor] at h2
    rw [factor, total]
    linarith [update n]

/-- Unit labels, error eps times the run size, give an exact telescoping bound. -/
theorem telescope (b m : ℕ → ℝ) (eps : ℝ) (hb : ∀ i, 0 ≤ b i)
    (h0 : m 0 = 0)
    (update : ∀ i, m (i+1) ≤ b i * eps + (1 + b i) * m i) (n : ℕ) :
    m n ≤ (factor b n - 1) * eps := by
  induction n with
  | zero => simp [factor, h0]
  | succ n ih =>
    have h1 := mul_le_mul_of_nonneg_left ih (add_nonneg zero_le_one (hb n))
    rw [factor]
    linarith [update n]

#print axioms step
#print axioms oneFactor
#print axioms accumulate
#print axioms telescope
end LastLabels
