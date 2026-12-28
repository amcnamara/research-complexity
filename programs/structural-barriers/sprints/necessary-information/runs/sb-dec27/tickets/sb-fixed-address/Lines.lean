import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Finite parts of the cheap-row alternative, line removal and offset
estimate in proof.md. All laws, incidence hypotheses and information
inequalities enter from the written argument. -/

namespace IntervalLines
open Finset Real
noncomputable section

/-- Cubing the two terms of the arithmetic mean comparison in (14). -/
theorem cubic_gap (t c : ℝ) (ht : 0 ≤ t) (hc : 0 ≤ c) :
    |t-c|^3 ≤ (2*t+c)^3 - 27*t^2*c := by
  have h : |t-c| ≤ 8*t+c := abs_le.mpr ⟨by linarith, by linarith⟩
  rw [pow_succ, sq_abs]
  linarith only [mul_le_mul_of_nonneg_left h (sq_nonneg (t-c))]

/-- The missing slope sees a small mean gap in (15).
Here a is d to the power two thirds, and x is c_k. -/
theorem missing_gap (a t c p x : ℝ) (ha : 0 ≤ a) (ha' : a ≤ 1)
    (hx : 0 ≤ x) (hx' : x ≤ 1) :
    c * max (a-x) 0 ≤ max (a*(2*t+c)/3-p) 0 + max (p-t*x) 0 + |t-c| := by
  rcases le_total a x with h | h
  · rw [max_eq_right (sub_nonpos.mpr h), mul_zero]
    exact add_nonneg (add_nonneg (le_max_right _ _) (le_max_right _ _)) (abs_nonneg _)
  rw [max_eq_left (sub_nonneg.mpr h)]
  have b : |x - 2*a/3| ≤ 1 := abs_le.mpr ⟨by linarith, by linarith⟩
  have r := (le_abs_self ((t-c)*(x-2*a/3))).trans
    ((abs_mul _ _).le.trans (mul_le_of_le_one_right (abs_nonneg _) b))
  linarith only [r, le_max_left (a*(2*t+c)/3-p) 0, le_max_left (p-t*x) 0]

/-- A pointwise majorant of the complement of the event in (13).
This is applied to (15) when k=s, with threshold z. -/
theorem away_from_zero (a z c : ℝ) (ha : 0 < a) (hz : 0 < z) (hc : z < c) :
    1 ≤ c / (49/50*a) + 50*(c*max (a-c) 0)/(z*a) := by
  have pos : 0 < c := hz.trans hc
  rcases le_total (49/50*a) c with h | h
  · exact le_add_of_le_of_nonneg ((one_le_div (by positivity)).mpr h)
      (div_nonneg (mul_nonneg (by norm_num) (mul_nonneg pos.le (le_max_right _ _)))
        (by positivity))
  · have lo : a/50 ≤ max (a-c) 0 := le_trans (by linarith : a/50 ≤ a-c) (le_max_left _ _)
    have r : 1 ≤ 50*(c*max (a-c) 0)/(z*a) := by
      apply (one_le_div (by positivity)).mpr
      linarith only [mul_le_mul hc.le lo (by positivity) pos.le]
    exact le_add_of_nonneg_of_le (by positivity) r

/-- The upper tail contributes strictly less than nine tenths. -/
theorem tail (r : ℝ) (cap : r^3 ≤ 3/5) :
    (50/49)*r < 9/10 := by
  by_contra! h
  have lo : (22:ℝ)/25 ≤ r := by linarith
  linarith only [cap, pow_le_pow_left₀ (by norm_num : (0:ℝ) ≤ 22/25) lo 3]

/-- Charging disjoint removals once in (18), in normalized units. -/
theorem removal (cost count budget width : ℝ)
    (charge : cost * count ≤ budget + 2*width)
    (threshold : 4*width ≤ cost * count) :
    cost * count ≤ 2*budget := by
  linarith

/-- Averaging within one vertical before applying the offset incidence bound. -/
theorem vertical (η x b F : ℝ) (hη : 0 < η) (small : η < 1)
    (hb : 0 ≤ b) (cheap : x ≤ η/32) (cap : F ≤ 4)
    (rows : F ≤ 4*(x+b) - (1-x-b)*η/2) : F ≤ 8*b := by
  rcases le_total (1/2) b with h | h
  · linarith
  · have r : 1/4 ≤ 1-x-b := by linarith
    linarith only [rows,cheap,mul_le_mul_of_nonneg_right r hη.le,hb]

/-- (21), summed over labels. left g is the actual restricted mean
of the square root of one energy. cap is the common upper bound on
the second moments after dropping the label restriction. -/
theorem diffuse {G : Type*} [Fintype G] (m left : G → ℝ) (cap : ℝ)
    (mass : ∑ g, m g ≤ 1) (hc : 0 ≤ cap)
    (moment : ∀ g, (left g)^2 ≤ m g * cap) :
    (∑ g, left g)^2 ≤ (Fintype.card G : ℝ) * cap := by
  have h := sum_mul_sq_le_sq_mul_sq univ (fun _ : G => (1:ℝ)) left
  simp only [one_mul,one_pow,sum_const,card_univ,nsmul_eq_mul,mul_one] at h
  have b : ∑ g, (left g)^2 ≤ cap := by
    refine (sum_le_sum (s := univ) (fun i _ => moment i)).trans ?_
    rw [← sum_mul]
    exact mul_le_of_le_one_left hc mass
  exact h.trans (mul_le_mul_of_nonneg_left b (by positivity))

#print axioms cubic_gap
#print axioms missing_gap
#print axioms away_from_zero
#print axioms tail
#print axioms removal
#print axioms vertical
#print axioms diffuse

end
end IntervalLines
