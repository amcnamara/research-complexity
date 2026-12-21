import Mathlib.MeasureTheory.Measure.Haar.NormedSpace

open Finset
namespace SpinRBM

theorem point (p q cap r u : ℝ) (hu : 0 ≤ u) :
    min p q ≤ min p (r + u) + max (p - cap) 0 + |min q cap - r| := by
  have h := le_abs_self (min q cap - r)
  have h1 := le_max_left (p-cap) 0
  have h2 := le_max_right (p-cap) 0
  have h3 := abs_nonneg (min q cap - r)
  rcases le_total p (r+u) with hp|hp
  · rw [min_eq_left hp]
    linarith [min_le_left p q]
  · rw [min_eq_right hp]
    rcases le_total q cap with hq|hq
    · rw [min_eq_left hq] at h ⊢
      linarith [min_le_right p q]
    · rw [min_eq_right hq] at h ⊢
      linarith [min_le_left p q]

theorem overlap {ι : Type} [Fintype ι] (p q cap r u : ι → ℝ)
    (hu : ∀ i, 0 ≤ u i)
    (hq : 1-(1/8+1/64) ≤ ∑ i, min (p i) (q i))
    (hc : ∑ i, max (p i - cap i) 0 ≤ 1/64)
    (hr : ∑ i, |min (q i) (cap i) - r i| ≤ 1/32) :
    1-3/16 ≤ ∑ i, min (p i) (r i + u i) := by
  have h := Finset.sum_le_sum (s := univ)
    (fun i _ => point (p i) (q i) (cap i) (r i) (u i) (hu i))
  simp only [Finset.sum_add_distrib] at h
  linarith

theorem excess (p cap : ℝ) (hc : 0 < cap) :
    max (p-cap) 0 ≤ p^2 / cap := by
  rw [le_div_iff₀ hc]
  rcases le_total (p-cap) 0 with h|h
  · rw [max_eq_right h, zero_mul]
    positivity
  · rw [max_eq_left h]
    nlinarith [sq_nonneg (p-cap)]

theorem success (a b t : ℝ) (ha : a ≤ 3/16+t)
    (hb : b ≤ 3*(3/16)) (ht : t ≤ 1/20) :
    1/5 ≤ 1-a-b := by linarith

#print axioms point
#print axioms overlap
#print axioms excess
#print axioms success
end SpinRBM
