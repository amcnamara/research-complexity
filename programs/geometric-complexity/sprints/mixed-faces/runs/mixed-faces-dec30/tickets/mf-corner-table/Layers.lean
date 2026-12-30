import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CornerLayers

/-- The price allocation at a chosen prescribed zero. Here c counts
actual zeros in its bucket, d indicates that the chosen zero is actual.
a,b are the resulting price coefficients. -/
theorem bucket (c a b d : ℝ)
    (hd : d = 0 ∨ d = 1) (h : c = 0 ∨ 1 ≤ c) (hdc : d ≤ c)
    (ha : 0 ≤ a) (hb : 0 ≤ b) :
    0 ≤ (if 1 ≤ c then (1:ℝ) else 0) - d ∧
    c*a + b - (a+b)*d =
      max (c-1) 0 * a + max (1-c) 0 * b +
        (a+b)*((if 1 ≤ c then 1 else 0)-d) ∧
    0 ≤ c*a + b - (a+b)*d := by
  rcases h with hc | hc
  · have hz : d = 0 := by rcases hd with h1 | h1 <;> linarith
    subst c
    subst d
    simp [hb, not_le.mpr (zero_lt_one : (0 : ℝ) < 1)]
  · have hd1 : d ≤ 1 := by rcases hd with h1 | h1 <;> linarith
    have hv := mul_nonneg (sub_nonneg.mpr hc) ha
    have hw := mul_nonneg (add_nonneg ha hb) (sub_nonneg.mpr hd1)
    rw [if_pos hc, max_eq_left (sub_nonneg.mpr hc), max_eq_right (sub_nonpos.mpr hc)]
    exact ⟨sub_nonneg.mpr hd1, by ring, by linarith⟩

/-- Entrywise bounds on the complement after both interpolations. -/
theorem residual (c row col overlap : ℝ)
    (h : 1/4 ≤ c) (hr : row ≤ (9/4)*(1/32))
    (hc : col ≤ (9/4)*(1/32)) (ho : 0 ≤ overlap) :
    0 ≤ c-row ∧ 0 ≤ c-col ∧ 7/64 ≤ c-row-col+overlap := by
  constructor
  · linarith
  · constructor <;> linarith

/-- Either bank can be expanded first, with the same common term. -/
theorem bothSides (c row col overlap : ℝ) :
    let w := c-row-col+overlap
    w + row + (col-overlap) = c ∧ w + col + (row-overlap) = c := by
  dsimp
  constructor <;> ring

/-- A large prescription leaves a nonnegative affine remainder. -/
theorem large (r k cost common : ℝ) (hk : 0 ≤ k) (hr : 4*k ≤ r)
    (h : (r-k)*k ≤ cost) (hc : common ≤ 9/4 * k^2) :
    0 ≤ cost - common := by
  nlinarith [mul_le_mul_of_nonneg_right hr hk, sq_nonneg k]

/-- Specialization of the record bound to one swapped pair. -/
theorem swapped (m t d : ℝ) (hm : 0 < m) (ht : 0 ≤ t)
    (hd : d ≤ 2*(2*m)*(t/(64*m))+2*(t/32)) : d ≤ t/4 := by
  have e : 2*(2*m)*(t/(64*m)) = t/16 := by
    field_simp
    ring
  linarith

#print axioms bucket
#print axioms residual
#print axioms bothSides
#print axioms large
#print axioms swapped
end CornerLayers
