import Mathlib.Tactic.Linarith
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset

import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace PrefixDispersion

noncomputable def leak (p q : ℝ) := if q ≤ p then q else p

/-- Overflow on one side plus underflow on the other. -/
theorem freeze {p q : ℝ} (hp : 0 ≤ p) (hq : 0 ≤ q) :
    leak p q ^ 2 ≤ p*q := by
  unfold leak
  split
  · rename_i h
    exact (sq q).le.trans (mul_le_mul_of_nonneg_right h hq)
  · rename_i h
    exact (sq p).le.trans (mul_le_mul_of_nonneg_left (le_of_not_ge h) hp)

/-- If the mean reversal mass is at most a², the mean leak is at most a.
The index is the common base. -/
theorem freezeAverage {ι : Type} (s : Finset ι) (p q mass : ι → ℝ)
    (hp : ∀ i, 0 ≤ p i) (hq : ∀ i, 0 ≤ q i) (hm : ∀ i, 0 ≤ mass i)
    (total : ∑ i ∈ s, mass i = 1) {a : ℝ} (ha : 0 < a)
    (rev : ∑ i ∈ s, mass i * (p i * q i) ≤ a^2) :
    ∑ i ∈ s, mass i * leak (p i) (q i) ≤ a := by
  have bound : ∀ i, (2*a) * (mass i * leak (p i) (q i)) ≤
      mass i * (p i * q i) + a^2 * mass i := by
    intro i
    have step : 2*a*leak (p i) (q i) ≤ p i*q i + a^2 := by
      nlinarith [freeze (hp i) (hq i), sq_nonneg (a - leak (p i) (q i))]
    linarith [mul_le_mul_of_nonneg_left step (hm i)]
  have h := Finset.sum_le_sum (s := s) (fun i _ => bound i)
  rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum, total] at h
  apply le_of_mul_le_mul_left _ (show 0 < 2*a by linarith)
  linarith

/-- A cut crossing below its band must gain enough charge. -/
theorem guardGap {x y u v k a w : ℤ}
    (weights : y = x+k) (positive : a-w ≤ x-u) (negative : y-v < a) :
    k-w+1 ≤ v-u := by
  omega

#print axioms freeze
#print axioms freezeAverage
#print axioms guardGap

end PrefixDispersion
