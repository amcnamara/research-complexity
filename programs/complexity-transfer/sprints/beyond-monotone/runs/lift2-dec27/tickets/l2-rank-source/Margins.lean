import Mathlib.Data.Rat.Cast.Order
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace RankSource

/-- Weighted product in a basis merge for two tested coordinates.
    a and c are the weights of the two bases. -/
theorem swapStep (a c x y other : ℚ) (ha : 0 ≤ a) (hc : 0 ≤ c) (ho : 0 ≤ other) :
    other * (c * ((x-a) * (y+a)) + a * ((x+c) * (y-c))) ≤
    other * ((a+c) * (x*y)) := by
  apply mul_le_mul_of_nonneg_left _ ho
  have id : (a+c) * (x*y) - (c * ((x-a) * (y+a)) + a * ((x+c) * (y-c))) =
      a*c*(a+c) := by ring
  rw [← sub_nonneg, id]
  exact mul_nonneg (mul_nonneg ha hc) (add_nonneg ha hc)

/-- B = 2^w, m gates. The full-rank probability on the zero law is bounded
    here by B^(-2), and even a term of width w would have mass B^(-1). -/
theorem margins (w m : ℕ) (hw : 2 ≤ w) (hm : m ≤ 2^w) :
    let B : ℚ := 2^w
    (m : ℚ) * (2 / B^15) < 1/2 ∧ 1/B^2 + (m : ℚ) * (2*w / B^90) < 1/B := by
  let B : ℚ := 2^w
  have hb : 4 ≤ B := by
    calc
      (4 : ℚ) = 2^2 := by norm_num
      _ ≤ B := pow_le_pow_right₀ (by norm_num) hw
  have hp : 0 < B := by linarith
  have h₁ : 1 ≤ B := by linarith
  have mB : (m : ℚ) ≤ B := by
    unfold B
    exact_mod_cast hm
  have wB : (w : ℚ) ≤ B := by
    unfold B
    exact_mod_cast (Nat.lt_two_pow_self (n := w)).le
  have pos : (m : ℚ) * (2 / B^15) < 1/2 := by
    rw [← mul_div_assoc, div_lt_div_iff₀ (by positivity) (by norm_num)]
    have h₃ : B^3 ≤ B^15 := pow_le_pow_right₀ h₁ (by decide)
    have g : 0 < B * ((B-2)*(B+2)) := by
      exact mul_pos hp (mul_pos (by linarith) (by linarith))
    linarith only [mB, g, h₃]
  refine ⟨pos, ?_⟩
  have gain : (m : ℚ) * (2*w / B^90) ≤ 2 / B^2 := by
    rw [← mul_div_assoc, div_le_div_iff₀ (by positivity) (by positivity)]
    have h₄ : B^4 ≤ B^90 := pow_le_pow_right₀ h₁ (by decide)
    have both : (m : ℚ) * w ≤ B * B := mul_le_mul mB wB (by positivity) hp.le
    have prod := mul_le_mul_of_nonneg_right both (sq_nonneg B)
    linarith only [h₄, prod]
  apply lt_of_le_of_lt (add_le_add le_rfl gain)
  rw [← add_div, div_lt_div_iff₀ (by positivity) hp]
  have g : 0 < B * (B-3) := mul_pos hp (by linarith)
  linarith only [g]

/-- The transfer price with its final AND gates. -/
theorem transfer (w r D s P : ℕ) (hard : 2^w < D) (price : D + 1 ≤ r*s + r)
    (small : s ≤ P^8) (room : r * (P^8+1) ≤ 2^w) : False := by
  have h : r*s+r ≤ r * (P^8+1) := by
    rw [Nat.mul_add, Nat.mul_one]
    exact Nat.add_le_add_right (Nat.mul_le_mul_left r small) r
  omega

#print axioms swapStep
#print axioms margins
#print axioms transfer

end RankSource
