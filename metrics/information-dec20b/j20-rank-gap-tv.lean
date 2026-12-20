import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace GapTV

/-- Active tag probability after marginalizing the warmup. -/
theorem warmup (p : ℕ → ℝ) (a : ℝ) (ha : 0 ≤ a) (h : p 0 ≤ 1)
    (hs : ∀ n, p (n+1) ≤ p n / 2 + a) (n : ℕ) :
    p n ≤ (1/2:ℝ)^n+2*a := by
  induction n with
  | zero => rw [pow_zero]; linarith
  | succ n ih => rw [pow_succ]; linarith [hs n]

/-- Cumulative advance counts at the matched sites grow at least one
    at each step. When only n advances occur, every count is pinned. -/
theorem matched (f : ℕ → ℕ) (n : ℕ)
    (hs : ∀ i, i < n → f i < f (i+1)) (he : f n ≤ n)
    (i : ℕ) (hi : i ≤ n) : f i = i := by
  have h : ∀ k j, j+k ≤ n → f j+k ≤ f (j+k) := by
    intro k
    induction k with
    | zero => intro j _; simp
    | succ k ih =>
      intro j hj
      have h₁ := ih j (by omega)
      have h₂ := hs (j+k) (by omega)
      rw [← Nat.add_assoc j k 1]
      omega
  have h₁ := h i 0 (by omega)
  have h₂ := h (n-i) i (by omega)
  rw [Nat.zero_add] at h₁
  rw [Nat.add_sub_of_le hi] at h₂
  omega

/-- Every inactive site mismatches. Reweight its avoided survival
    cost by the observation ratio on the mismatches. -/
theorem mismatch (b : ℝ) (hb : 0 ≤ b) (inactive m : ℕ) (hi : inactive ≤ m) :
    (2:ℝ)^inactive*b^m ≤ (2*b)^m := by
  rw [mul_pow]
  exact mul_le_mul_of_nonneg_right (pow_le_pow_right₀ (by norm_num) hi) (pow_nonneg hb _)

/-- Upper bound the sum of geometric terms starting with two stretches
    by twice its first term, given the geometric sum identity. -/
theorem multiple (r s t : ℝ) (hs : 0 ≤ s) (hr : r ≤ 1/2)
    (ht : 0 ≤ t) (h : (1-r)*s = r^2-t) : s ≤ 2*r^2 := by
  nlinarith only [h, ht, mul_le_mul_of_nonneg_right hr hs]

#print axioms warmup
#print axioms matched
#print axioms mismatch
#print axioms multiple
end GapTV
