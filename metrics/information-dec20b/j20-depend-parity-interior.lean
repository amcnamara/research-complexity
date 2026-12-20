import Mathlib.MeasureTheory.Measure.Haar.NormedSpace

namespace InteriorTriples

/-- Every opposite-parity indicator pair is quadratic in the bits. -/
theorem tilt (a b c d e f x y z : ℝ) (h : a*b*c + d*e*f = 0) :
    (1+a*x)*(1+b*y)*(1+c*z) + (1+d*x)*(1+e*y)*(1+f*z) =
    2+(a+d)*x+(b+e)*y+(c+f)*z+(a*b+d*e)*x*y+(a*c+d*f)*x*z+
    (b*c+e*f)*y*z := by
  linear_combination x*y*z*h

/-- The two supporting tangents restrict the admissible cone. -/
theorem pinCone (dm db α β γ : ℝ)
    (hl : 0 < α/3 - β/4) (hr : 0 < β)
    (hα : α/3 < 5*(α/3-β/4)) (hγ : 4*γ < 32*β)
    (ha : 0 ≤ α/3*(db+dm)-β/4*db)
    (hb : 0 ≤ γ*dm-β/4*db)
    (hγ0 : 0 < γ) (hα0 : 0 < α) :
    0 ≤ dm ∧ -5*dm ≤ db ∧ db ≤ 32*dm := by
  have hm : 0 ≤ dm := by
    by_contra! hh
    have hd : db ≤ 0 := by
      by_contra! he
      nlinarith [mul_neg_of_pos_of_neg hγ0 hh, mul_pos hr he]
    nlinarith [mul_nonpos_of_nonneg_of_nonpos hl.le hd, mul_neg_of_pos_of_neg hα0 hh]
  refine ⟨hm, ?_, ?_⟩
  · apply le_of_mul_le_mul_left _ hl
    nlinarith [mul_le_mul_of_nonneg_right hα.le hm]
  · apply le_of_mul_le_mul_left _ hr
    nlinarith [mul_le_mul_of_nonneg_right hγ.le hm]

/-- A lower bound from either one of the two identity charges. -/
theorem identityCharge (x y s c de do' cost : ℝ)
    (hy : 0 < y) (hde : 0 ≤ de)
    (hc : 0 ≤ c) (hc' : c ≤ y)
    (he : c * (y+s) ≤ (x+s)*y)
    (h1 : s*de ≤ cost) (h2 : y*do' ≤ cost) :
    c*(de+do') ≤ x*de + cost := by
  apply le_of_mul_le_mul_left _ hy
  nlinarith [mul_le_mul_of_nonneg_right he hde,
    mul_le_mul_of_nonneg_left h1 (sub_nonneg.mpr hc'),
    mul_le_mul_of_nonneg_left h2 hc]

/-- Linear interpolation of the parity estimate at any two adjacent endpoints. -/
theorem parityChord (c t d d₁ d₂ l l₁ l₂ : ℝ)
    (hc : 0 ≤ c) (ht : 0 ≤ t) (ht' : t ≤ 1)
    (hd : d ≤ (1-t)*d₁+t*d₂)
    (hl : (1-t)*l₁+t*l₂ ≤ l)
    (h1 : c*d₁ ≤ l₁) (h2 : c*d₂ ≤ l₂) :
    c*d ≤ l := by
  apply le_trans (mul_le_mul_of_nonneg_left hd hc)
  apply le_trans _ hl
  have H := add_le_add (mul_le_mul_of_nonneg_left h1 (sub_nonneg.mpr ht'))
    (mul_le_mul_of_nonneg_left h2 ht)
  linear_combination H

/-- Summation by parts for ascending prices and nonnegative prefix gains. -/
theorem prefixSum (D c : ℕ → ℝ) (mon : Monotone c)
    (hs : ∀ k : ℕ, 0 ≤ ∑ i ∈ Finset.range k, D i) (n : ℕ) :
    ∑ i ∈ Finset.range n, c i * D i ≤ c n * ∑ i ∈ Finset.range n, D i := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, Finset.sum_range_succ]
    apply le_trans (add_le_add_right ih _)
    rw [← mul_add]
    exact mul_le_mul_of_nonneg_right (mon (Nat.le_succ _))
      (by simpa [Finset.sum_range_succ] using hs (n+1))

/-- Formal closure of the aggregated estimate. Extend D by zero, c constantly. -/
theorem obstruction (D c : ℕ → ℝ) (mon : Monotone c)
    (hs : ∀ k : ℕ, 0 ≤ ∑ i ∈ Finset.range k, D i) (n : ℕ) (hc : c n < 2)
    (h : 2 * (∑ i ∈ Finset.range n, D i) ≤
      ∑ i ∈ Finset.range n, c i * D i) :
    ∑ i ∈ Finset.range n, D i = 0 := by
  refine le_antisymm ?_ (hs n)
  by_contra! hh
  exact (not_lt.mpr (h.trans (prefixSum D c mon hs n))) (mul_lt_mul_of_pos_right hc hh)

#print axioms tilt
#print axioms pinCone
#print axioms identityCharge
#print axioms parityChord
#print axioms prefixSum
#print axioms obstruction

end InteriorTriples
