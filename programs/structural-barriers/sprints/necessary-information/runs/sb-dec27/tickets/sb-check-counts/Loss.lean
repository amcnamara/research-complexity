import Tilt

/-! An alternate scalar estimate for the assigned comparison.
No uniform lower bound on a positive probability is needed.
The scores vanish together, allowing removal of the log singularity. -/
namespace Counts
open Real

/-- Control the logarithm at the full-rank conditional mean t.
Sum only on the full-rank event in the probabilistic application. -/
theorem near (x y t : ℝ) (hx : 0 ≤ x) (bound : x ≤ 16*y) (ht : 1 ≤ t) :
    t*x*log t + x*(y-t) - 16*(y-t)^2 ≤ t*x*log y := by
  rcases hx.eq_or_lt with h|h
  · rw [← h]
    nlinarith [sq_nonneg (y-t)]
  have hy : 0 < y := by linarith
  have ht' : 0 < t := by linarith
  have z := one_sub_inv_le_log_of_pos (div_pos hy ht')
  rw [log_div hy.ne' ht'.ne', inv_div] at z
  have e := mul_le_mul_of_nonneg_left z hy.le
  rw [mul_sub, mul_one, mul_div_cancel₀ _ hy.ne'] at e
  apply le_of_mul_le_mul_left _ hy
  have c := mul_le_mul_of_nonneg_left e (mul_nonneg ht'.le hx)
  have d := mul_le_mul_of_nonneg_right bound (sq_nonneg (y-t))
  nlinarith only [c, d]

/-- Take h to be the higher-rank remainder and w to be the rank-one
sum restricted to spanning arrays. We need the decomposition only for
positive weight. A fixed fraction of the covariance suffices. -/
theorem away (x y h w : ℝ) (hx : 0 ≤ x) (bound : x ≤ 4*y) (cap : y ≤ 4)
    (ident : 0 < x → y-1 = h-w) :
    x*(y-1) - (16/17)*x*(y-1)^2 - 16*h^2 - 20736*w^4 ≤ x*log y := by
  have cheap : 0 ≤ 16*h^2 + 20736*w^4 := by positivity
  rcases hx.eq_or_lt with hz|hp
  · rw [← hz]
    linarith
  have hy : 0 < y := by linarith
  have cost : y*(y-1-log y) ≤ (8/9)*(y-1)^2 := by
    have a := fourth hy.le cap
    unfold loss at a
    nlinarith only [a]
  by_cases good : 17/18 ≤ y
  · have t := mul_le_mul_of_nonneg_right good (sq_nonneg (y-1))
    have p : y-1-log y ≤ 16/17*(y-1)^2 := by
      apply le_of_mul_le_mul_left _ hy
      nlinarith only [t, cost]
    nlinarith only [mul_le_mul_of_nonneg_left p hx, cheap]
  have large := mul_le_mul_of_nonneg_right bound (sub_nonneg.mpr (log_le_sub_one_of_pos hy))
  have pay : (y-1)^2 ≤ 4*h^2 + 5184*w^4 := by
    by_cases small : (y-1)^2 ≤ 4*h^2
    · exact small.trans (le_add_of_nonneg_right (by positivity))
    have rel : (y-1)^2 ≤ 4*w^2 := by
      rw [ident hp] at small ⊢
      nlinarith [sq_nonneg (h+w)]
    have low : (1/18 : ℝ)^2 ≤ 4*w^2 := by nlinarith
    nlinarith only [rel, mul_le_mul_of_nonneg_left low (sq_nonneg w), sq_nonneg h]
  nlinarith only [pay, cost, large, sq_nonneg (y-1),
    mul_nonneg hx (sq_nonneg (y-1))]

#print axioms near
#print axioms away
end Counts
