import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ReadingThreshold

open Finset

/-- Two normalized distinct sign patterns agree in their first entry and
    disagree somewhere. A sign target has squared entry one in both places. -/
theorem two (a b : ℝ) (agree : (a + b)^2 = 1) (differ : (a - b)^2 = 1) :
    a = 0 ∨ b = 0 := by
  apply mul_eq_zero.mp
  nlinarith

/-- The extra ranks lost to output dimension saturation are accounted for
    by the number of vertices in a large event. -/
theorem saturated (t u D v h d e l : ℝ)
    (hu : 0 ≤ u) (hD : 0 ≤ D) (he : 0 ≤ e) (hl : 0 ≤ l)
    (hm : e * t ≤ 2 * D * v) (hd : e * u ≤ d) (hh : e * v * l ≤ 2 * h)
    (hv : 0 ≤ v) :
    e^3 * (u * l) * t ≤ 4 * D * (d * h) := by
  have hpos : 0 ≤ h := by
    have p := mul_nonneg (mul_nonneg he hv) hl
    linarith
  calc
    _ = (e * u) * ((e * t) * (e * l)) := by ring
    _ ≤ (e * u) * ((2 * D * v) * (e * l)) :=
      mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right hm (mul_nonneg he hl))
        (mul_nonneg he hu)
    _ = (2 * D * (e * u)) * (e * v * l) := by ring
    _ ≤ (2 * D * (e * u)) * (2 * h) :=
      mul_le_mul_of_nonneg_left hh (mul_nonneg (by linarith) (mul_nonneg he hu))
    _ = (4 * D * h) * (e * u) := by ring
    _ ≤ (4 * D * h) * d :=
      mul_le_mul_of_nonneg_left hd (mul_nonneg (by linarith) hpos)
    _ = _ := by ring

/-- Trimming without a lower bound on the retained degree. -/
theorem plurality {I : Type*} [Fintype I] (w : I → ℝ) (m a x : ℝ)
    (hw : ∀ i, 0 ≤ w i) (cap : ∀ i, w i ≤ a) (ha : 0 ≤ a) (ham : a ≤ m)
    (total : ∑ i, w i = m) (count : 2*x = m^2 - ∑ i, (w i)^2) :
    (m-a)^2 ≤ 2*x := by
  have h : ∑ i, (w i)^2 ≤ m*a := by
    calc
      _ ≤ ∑ i, w i * a := sum_le_sum fun i _ => by
        rw [pow_two]
        exact mul_le_mul_of_nonneg_left (cap i) (hw i)
      _ = _ := by rw [← sum_mul, total]
  nlinarith [mul_nonneg ha (sub_nonneg.mpr ham)]

/-- At most the indicated average number of forced single readings
    allows at least this much expected excess. -/
theorem budget {I : Type*} [Fintype I] (p z c : I → ℝ) (m : ℝ)
    (hp : ∀ i, 0 ≤ p i) (one : ∑ i, p i = 1)
    (localPrice : ∀ i, 2*(m-z i) ≤ c i) :
    2*(m-∑ i, p i*z i) ≤ ∑ i, p i*c i := by
  calc
    _ = ∑ i, p i * (2*(m-z i)) := by
      simp_rw [show ∀ i, p i * (2*(m-z i)) = 2*(p i*m-p i*z i) from
        fun i => by ring, ← mul_sum, sum_sub_distrib, ← sum_mul, one, one_mul]
    _ ≤ _ := sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (localPrice i) (hp i)

/-- Inclusion and exclusion on two disjoint coordinate flips. -/
theorem repair (x b i j : ℝ) :
    ((x-i)+b) + ((x-j)+b) - ((x-i-j)+b) = x+b := by ring

#print axioms two
#print axioms saturated
#print axioms plurality
#print axioms budget
#print axioms repair

end ReadingThreshold
