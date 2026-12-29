import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! Positive threshold controls and the total price of the trial. -/
namespace Joint
theorem opposite (x w Q h k : ℕ) (bit : h = 0 ∨ h = 1) (present : h ≤ Q)
    (lo : x + w*Q < k) (hi : k ≤ x + w*Q + w) :
    k ≤ x + w*(1 + (Q-h)) ↔ h = 0 := by
  rcases bit with h0 | h1
  · simp only [h0, Nat.sub_zero, add_comm 1 Q, mul_add, mul_one]
    exact iff_of_true (by simpa only [add_assoc] using hi) trivial
  · have hq : 1 + (Q-h) = Q := by omega
    rw [hq]
    exact iff_of_false (not_le.mpr lo) (by omega)

theorem interior (outside localRank w Q k : ℕ)
    (lo : outside + localRank + w*Q < k)
    (hi : k ≤ outside + localRank + w*Q + w) :
    localRank < k - outside - w*Q ∧ k - outside - w*Q ≤ localRank + w := by
  omega

theorem price {D P t w q a b d : ℝ}
    (cuts : w * (a-b) ≤ D + w*d + (P+w*(q+1))*t) :
    w * (a-b-(d+q*t)) ≤ D+P*t+w*t := by
  linarith

theorem margin {D v w g t : ℝ}
    (pv : 0 < v) (pw : 0 ≤ w) (stars : v*t ≤ D) (gap : w*g ≤ D+w*t) :
    w*g/(1+w/v) ≤ D := by
  have pos : 0 < 1+w/v := add_pos_of_pos_of_nonneg one_pos (div_nonneg pw pv.le)
  apply (div_le_iff₀ pos).mpr
  rw [mul_add, mul_one, ← mul_div_assoc]
  have h : w*t ≤ D*w/v := by
    apply (le_div_iff₀ pv).mpr
    linarith [mul_le_mul_of_nonneg_right stars pw]
  linarith

theorem sampled {u x V b a p q : ℝ}
    (start : u ≤ x) (stop : x < u+b) (gap : b < V)
    (yes : a+x+V-(V-b)/4 ≤ p) (no : q ≤ a+x+(V-b)/4) :
    q < a+u+(b+V)/2 ∧ a+u+(b+V)/2 ≤ p := by
  constructor <;> linarith

#print axioms opposite
#print axioms interior
#print axioms price
#print axioms margin
#print axioms sampled
end Joint
