import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ContactRectangle

/-- The coupled outer constraint enforces a facet of the original P.
Here m is the facet evaluated at x₀, a at x₁. -/
theorem fromOuter (m a c t : ℝ) (hc : c ≤ 1) (hm : m ≤ t)
    (ho : a + c*m ≤ 1 - t + c*t) : a + m ≤ 1 := by
  linarith [mul_nonneg (sub_nonneg.mpr hc) (sub_nonneg.mpr hm)]

/-- The other facets are enforced by the small rank block. -/
theorem fromFactor (m a c t : ℝ) (hc : 0 ≤ c) (hm : m ≤ t)
    (hf : a ≤ 1 - t) : a + c*m ≤ 1 - t + c*t := by
  linarith [mul_le_mul_of_nonneg_left hm hc]

/-- Every preimage of an end output has zero weight on the inner arm.
m and a evaluate one common touching polar price. -/
theorem endMass (m a c t d : ℝ) (hc : c < 1) (ht : 0 ≤ t) (hd : 0 < d)
    (hm : m ≤ (1-d)*t) (hy : a+c*m ≤ 1-t+c*t) (he : a+m = 1) :
    t = 0 := by
  by_contra h
  have pos := mul_pos (mul_pos (sub_pos.mpr hc) hd) (lt_of_le_of_ne ht (Ne.symm h))
  linarith [mul_le_mul_of_nonneg_left hm (sub_nonneg.mpr hc.le)]

/-- At a witness decomposed into the two arms, the outer output
lies strictly inside the added cube in each affine coordinate. -/
theorem outerCube (q m c t R e : ℝ) (hc : c ≤ 1) (hc' : 0 < c)
    (ht : 0 ≤ t) (ht' : t ≤ 1) (he : 0 < e)
    (hq : -R ≤ q ∧ q ≤ R) (hm : -R ≤ m ∧ m ≤ R)
    (small : 2*R*(1-c) < e*c) :
    let s := 1-t+c*t
    0 < s ∧ s*(q-e) < q-m+c*m ∧ q-m+c*m < s*(q+e) := by
  have h : c ≤ 1-t+c*t := by
    linarith [mul_nonneg (sub_nonneg.mpr hc) (sub_nonneg.mpr ht')]
  have r : 0 ≤ R := by linarith [hm.1, hm.2]
  have uq : t*q ≤ R := (mul_le_mul_of_nonneg_left hq.2 ht).trans
    (by simpa using mul_le_mul_of_nonneg_right ht' r)
  have lq : -R ≤ t*q := by
    linarith [mul_le_mul_of_nonneg_left hq.1 ht, mul_le_mul_of_nonneg_right ht' r]
  have h₁ := mul_le_mul_of_nonneg_left
    (show t*q-m ≤ 2*R by linarith [hm.1]) (sub_nonneg.mpr hc)
  have h₂ := mul_le_mul_of_nonneg_left
    (show m-t*q ≤ 2*R by linarith [hm.2]) (sub_nonneg.mpr hc)
  have h₃ := mul_le_mul_of_nonneg_left h he.le
  exact ⟨hc'.trans_le h, by linarith, by linarith⟩

#print axioms fromOuter
#print axioms fromFactor
#print axioms endMass
#print axioms outerCube
end ContactRectangle
