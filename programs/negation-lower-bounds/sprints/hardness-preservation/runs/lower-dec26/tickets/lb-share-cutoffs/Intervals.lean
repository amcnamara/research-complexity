import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Rat.Cast.Order
import Mathlib.Tactic.Linarith

namespace OrderedRows

/-- Weighted increments on a chain pay for the change across any interval
where the weights are bounded below. Shift the origin to the left endpoint. -/
theorem drift (f w : ℕ → ℚ) (a : ℚ) (N : ℕ)
    (mono : Monotone f) (lower : ∀ i < N, a ≤ w i) :
    a * (f N - f 0) ≤ ∑ i ∈ Finset.range N, w i * (f (i+1) - f i) := by
  rw [← Finset.sum_range_sub f N, Finset.mul_sum]
  exact Finset.sum_le_sum fun i hi => mul_le_mul_of_nonneg_right
    (lower i (Finset.mem_range.mp hi)) (sub_nonneg.mpr (mono (Nat.le_succ i)))

/-- An ordered integer sequence that loses at most t units in (t+1)*d
steps has a constant block spanning d steps. -/
theorem block (b : ℕ → ℕ) (d t : ℕ) (down : Antitone b)
    (width : b 0 ≤ b ((t+1)*d) + t) :
    ∃ i ≤ t, ∀ j, i*d ≤ j → j ≤ (i+1)*d → b j = b (i*d) := by
  by_contra! bad
  have drops : ∀ i ≤ t, b ((i+1)*d) < b (i*d) := by
    intro i hi
    obtain ⟨j, lo, up, ne⟩ := bad i hi
    exact lt_of_le_of_lt (down up) (lt_of_le_of_ne (down lo) ne)
  have loss (i : ℕ) (hi : i ≤ t+1) : b (i*d) + i ≤ b 0 := by
    induction i with
    | zero => simp
    | succ i ih =>
      have := drops i (by omega)
      have := ih (by omega)
      omega
  have := loss (t+1) le_rfl
  omega

/-- A fixed value at comparable endpoints holds on the full order interval. -/
theorem interval {P : Type*} [Preorder P] (k : P → ℕ) (order : Antitone k)
    {x y z : P} (lo : x ≤ y) (hi : y ≤ z) (eq : k x = k z) : k y = k x := by
  have a := order lo
  have b := order hi
  omega

/-- The logarithmic derivative with respect to child loss probability,
after factoring out the probability of a losing child. -/
theorem child_factor (a b : ℚ) (pa : 0 ≤ a) (pb : 0 ≤ b)
    (small : b ≤ 1/2) :
    b * (2*a + 2*b - 4*a*b) ≤
      (2*b + a*(1-2*b)) * (b+a) := by
  have h : 0 ≤ a*a*(1-2*b) := mul_nonneg (mul_nonneg pa pa) (by linarith)
  nlinarith [mul_nonneg pa pb]

#print axioms drift
#print axioms block
#print axioms interval
#print axioms child_factor
end OrderedRows
