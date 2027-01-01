import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DirectContacts

/-- A nonbinary reading of denominator at most D differs from each bit by
    at least 1/D. The total mass with this property is charged to square error. -/
theorem pay {I : Type*} [Fintype I] (a e w : I → ℝ)
    (D : ℝ) (hw : ∀ i, 0 ≤ w i) (ha : ∀ i, a i ≤ (D * e i)^2) :
    (∑ i, w i * a i) ≤ D^2 * (∑ i, w i * (e i)^2) := by
  rw [Finset.mul_sum]
  refine Finset.sum_le_sum fun i _ => ?_
  apply (mul_le_mul_of_nonneg_left (ha i) (hw i)).trans
  exact le_of_eq (by ring)

/-- Trace and total pair mass force fixed weight on every positive column. -/
theorem fixedWeight {I : Type*} [Fintype I] (w n : I → ℝ) (r m : ℝ)
    (hw : ∀ i, 0 ≤ w i) (h0 : ∑ i, w i = m)
    (h1 : ∑ i, w i*n i = r*m) (h2 : ∑ i, w i*(n i)^2 = r^2*m)
    (j : I) (hj : 0 < w j) : n j = r := by
  have hh : ∑ i, w i * (n i-r)^2 = 0 := by
    calc
      _ = ∑ i, (w i*(n i)^2 - w i*n i*(2*r) + w i*r^2) := by
        exact Finset.sum_congr rfl fun i _ => by ring
      _ = 0 := by
        simp only [Finset.sum_add_distrib, Finset.sum_sub_distrib,
          ← Finset.sum_mul, h0, h1, h2]
        ring
  have h := (Finset.sum_eq_zero_iff_of_nonneg
    (fun i _ => mul_nonneg (hw i) (sq_nonneg (n i-r)))).mp hh j (Finset.mem_univ _)
  have he := (mul_eq_zero.mp h).resolve_left hj.ne'
  nlinarith

theorem residual {I : Type*} [Fintype I] (g t : I → ℝ) (m : ℝ)
    (hg : ∀ i, m ≤ g i) (ht : ∀ i, 0 ≤ t i) (hs : ∑ i, t i = 1) :
    (∑ i, (1-t i)*g i) ≤ (∑ i, g i)-m := by
  have h : (∑ i, t i * m) ≤ (∑ i, t i * g i) :=
    Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (hg i) (ht i)
  rw [← Finset.sum_mul, hs, one_mul] at h
  simp only [sub_mul, one_mul, Finset.sum_sub_distrib]
  linarith

theorem terminal {I : Type*} [Fintype I] (g : I → ℝ) (j : I) [DecidableEq I] :
    (∑ i, (1-(if i=j then (1:ℝ) else 0))*g i) = (∑ i, g i)-g j := by
  simp [sub_mul, Finset.sum_sub_distrib, ite_mul]

theorem opened (p q cp cq t η : ℝ) (h : cp-cq=η) :
    max (p-cp*t) (q-cq*t) - (q-cq*t) = max 0 (p-q-η*t) := by
  have coeff : cp*t - cq*t = η*t := by rw [← sub_mul, h]
  rcases le_total (p-cp*t) (q-cq*t) with hp | hp
  · rw [max_eq_right hp, max_eq_left (by nlinarith : p-q-η*t ≤ 0)]
    ring
  · rw [max_eq_left hp, max_eq_right (by nlinarith : 0 ≤ p-q-η*t)]
    nlinarith

#print axioms pay
#print axioms fixedWeight
#print axioms residual
#print axioms terminal
#print axioms opened
end DirectContacts
