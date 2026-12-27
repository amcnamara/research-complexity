import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- A second moment check of the signed coverage estimate.
   Weights may sum to the number of partners, rather than to one. -/

open Finset
namespace Gain

-- For each outcome z counts included witnesses and miss is the
-- indicator of no mark at this endpoint. No independence of misses.
theorem square (z u miss : ℝ) (indicator : miss = 0 ∨ miss = 1) :
    2 * (1+u) * (miss*z) - z^2 ≤ (1+u)^2 * miss := by
  rcases indicator with zero|one
  · rw [zero]
    nlinarith [sq_nonneg z]
  · rw [one]
    nlinarith [sq_nonneg (1+u-z)]

theorem moment {I : Type} (s : Finset I) (w z miss : I → ℝ) (u n v : ℝ)
    (wu : ∀ i ∈ s, 0 ≤ w i) (hu : 0 ≤ u)
    (bits : ∀ i ∈ s, miss i = 0 ∨ miss i = 1)
    (first : u * (v - n/128) ≤ ∑ i ∈ s, w i * z i)
    (pos : 0 ≤ ∑ i ∈ s, w i * z i)
    (second : ∑ i ∈ s, w i * (z i)^2 ≤ (1+u) * ∑ i ∈ s, w i * z i)
    (hit : 2047 * (∑ i ∈ s, w i * z i) ≤
      2048 * ∑ i ∈ s, w i * (miss i * z i)) :
    (255/256:ℝ) * u * (v - n/128) ≤ (1+u) * ∑ i ∈ s, w i * miss i := by
  have key : 2 * (1+u) * (∑ i ∈ s, w i * (miss i * z i)) -
      (∑ i ∈ s, w i * (z i)^2) ≤ (1+u)^2 * ∑ i ∈ s, w i * miss i := by
    rw [Finset.mul_sum, Finset.mul_sum, ← sum_sub_distrib]
    apply Finset.sum_le_sum
    intro i hi
    have := mul_le_mul_of_nonneg_left (square (z i) u (miss i) (bits i hi)) (wu i hi)
    linarith only [this]
  have h : 0 < 1+u := by linarith
  apply le_of_mul_le_mul_left _ h
  linarith only [key, second, mul_le_mul_of_nonneg_left hit h.le,
    mul_le_mul_of_nonneg_left first h.le, mul_nonneg h.le pos]

-- u = ell * s / (n-2), with s the number of heavy opposite partners.
-- a and b are the sums of endpoint mark probabilities of either sign.
theorem minority (n s u a b : ℝ) (size : 128 ≤ n)
    (spread : 1280 * s ≤ u * n) (tail : b ≤ s + n/64)
    (all : (255/256:ℝ) * u * ((n-1) - n/128) ≤ (1+u) * ((n-1)-a)) :
    b ≤ n/20 ∨ a ≤ n/20 := by
  by_cases small : s ≤ n/32
  · left
    linarith
  right
  have pos : 0 < n := by linarith
  have big : 40 ≤ u := by
    apply le_of_mul_le_mul_right _ pos
    linarith
  have hu : 0 ≤ u := by linarith
  apply le_of_mul_le_mul_left _ (show 0 < 1+u by linarith)
  linarith only [all, mul_le_mul_of_nonneg_left
    (show 63*n/64 ≤ (n-1) - n/128 by linarith) hu,
    mul_le_mul_of_nonneg_right big pos.le, hu, pos]

theorem compensate (n s u v b misses tail : ℝ) (hu : 0 ≤ u)
    (spread : 1280 * s ≤ u * n)
    (large : n/4 ≤ v) (paid : b ≤ s + tail) (low : b ≤ n/20)
    (nonneg : 0 ≤ tail) (size : 0 ≤ n)
    (bound : (255/256:ℝ) * u * (v - n/128) ≤ (1+u)*misses) :
    b ≤ tail + misses := by
  apply le_of_mul_le_mul_left _ (show 0 < 1+u by linarith)
  linarith only [bound, spread, mul_le_mul_of_nonneg_left large hu, paid,
    mul_le_mul_of_nonneg_left low hu, mul_nonneg hu nonneg, mul_nonneg hu size]

-- pairs = choose(n,2), cap = floor(n^2/4), score = pairs*(R+ + R-).
-- upper is the edgewise decomposition after summing. The next two
-- assumptions are the sums of the two local conclusions above.
theorem coverage (n u v pairs cap score adds loss tail : ℝ)
    (size : 128 ≤ n) (split : u + v = n) (floor : n^2-1 ≤ 4*cap)
    (cut : u*v ≤ cap) (offs : 0 ≤ loss) (nonneg : 0 ≤ tail)
    (upper : score ≤ pairs + u*v + adds - loss)
    (small : adds ≤ n^2/20)
    (pay : n/4 ≤ u → n/4 ≤ v → adds ≤ loss + tail) :
    score ≤ pairs + cap + tail := by
  by_cases few : u*v ≤ 3*n^2/16
  · nlinarith only [sq_nonneg (n-128), size, floor, few, upper, small, offs, nonneg]
  have left : n/4 ≤ u := by
    rw [show v = n-u by linarith] at few
    by_contra! h
    nlinarith only [few, sq_nonneg (n/4-u), mul_nonneg (show 0 ≤ n by linarith)
      (show 0 ≤ n/4-u by linarith)]
  have right : n/4 ≤ v := by
    rw [show u = n-v by linarith] at few
    by_contra! h
    nlinarith only [few, sq_nonneg (n/4-v), mul_nonneg (show 0 ≤ n by linarith)
      (show 0 ≤ n/4-v by linarith)]
  linarith only [upper, cut, pay left right]

-- Correct sign coverage is bounded below by p at each pivot.
theorem predict (rp rn base err p : ℝ) (avg : (rp+rn)/2 ≤ base+err) :
    (p ≤ rp → 1/2 + (p-base-err) ≤ (1+rp-rn)/2) ∧
    (p ≤ rn → 1/2 + (p-base-err) ≤ 1-(1+rp-rn)/2) := by
  constructor <;> intro h <;> linarith

#print axioms square
#print axioms moment
#print axioms minority
#print axioms compensate
#print axioms coverage
#print axioms predict

end Gain
