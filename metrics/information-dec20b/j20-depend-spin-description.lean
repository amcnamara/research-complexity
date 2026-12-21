import Mathlib.MeasureTheory.Measure.Haar.NormedSpace

open Finset
namespace SpinDescription

-- A fixed center Q may vanish on part of the cube.
theorem ratio {ι : Type} [Fintype ι] (p q : ι → ℝ)
    (bad : ι → Prop) [DecidablePred bad]
    (cert : ∀ i, bad i → 2 * p i < q i ∨ p i > 2 * q i)
    (eps : ℝ) (hp : ∑ i, max (p i-q i) 0 ≤ eps)
    (hq : ∑ i, max (q i-p i) 0 ≤ eps) :
    (∑ i, if bad i then q i else 0) ≤ 3*eps := by
  have h : (∑ i, if bad i then q i else 0) ≤
      (∑ i, max (p i-q i) 0) + 2*(∑ i, max (q i-p i) 0) := by
    rw [mul_sum, ← sum_add_distrib]
    apply sum_le_sum
    intro i _
    have h1 := le_max_right (p i-q i) 0
    have h2 := le_max_right (q i-p i) 0
    have h3 := le_max_left (p i-q i) 0
    have h4 := le_max_left (q i-p i) 0
    split
    · rename_i hb
      rcases cert i hb with h|h <;> linarith
    · linarith
  linarith

-- Distance between a high projection and a low projection.
theorem far (u w r d k n : ℝ) (hu : 0 ≤ u)
    (hh : r/2 ≤ u^2) (hl : w^2 < r/4)
    (h : (u-w)^2*n ≤ 12*k*d) (hn : 0 < n) :
    n*r ≤ 300*k*d := by
  have hu' : w ≤ 71/100*u := by
    by_contra! hx
    nlinarith [mul_pos (sub_pos.mpr hx)
      (show 0 < w + 71/100*u by linarith)]
  have he : r/25 ≤ (u-w)^2 := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hu') hu, sq_nonneg (71/100*u-w)]
  nlinarith [mul_le_mul_of_nonneg_right he hn.le]

theorem rounding (a v : ℝ) (ha : a^2*v = 1/16) :
    v*a^2/8 = 1/128 := by linarith

#print axioms ratio
#print axioms far
#print axioms rounding
end SpinDescription
