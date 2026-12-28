import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Scalar inequalities for the independent dictionary model in groups.md.
The membership implications and the entropy accounting are hypotheses
of the application, not conclusions about general protocols. -/

namespace StripGroups
open Real
noncomputable section

/-- The last inequality of (7), after fixing the other seeds. -/
theorem omission (s t r : ℝ) (hs : 0 ≤ s) (ht : 0 ≤ t) (hr : 0 ≤ r)
    (hs' : s ≤ 1) (ht' : t ≤ 1) (hr' : r ≤ 1)
    (hst : 0.548 ≤ s*t) (hsr : 0.548 ≤ s*r) (htr : 0.548 ≤ t*r) :
    0.736 + max (r-0.736) 0 * (s*t) ≤ 0.225*(s+t) + 0.55*r := by
  rcases le_total r 0.736 with h | h
  · rw [max_eq_right (sub_nonpos.mpr h), zero_mul, add_zero]
    have sq : (0.736:ℝ)^2 ≤ (0.225*(s+t)+0.55*r)^2 := by
      linarith only [hsr,htr,sq_nonneg (0.225*(s+t)-0.55*r)]
    exact le_of_sq_le_sq sq (by positivity)
  · rw [max_eq_left (sub_nonneg.mpr h)]
    let y := √(s*t)
    have eq : y^2 = s*t := sq_sqrt (mul_nonneg hs ht)
    have lo : 0.74 ≤ y := by
      apply le_of_sq_le_sq _ (sqrt_nonneg _)
      linarith only [eq,hst]
    have hi : y ≤ 1 := by
      apply le_of_sq_le_sq _ (by norm_num)
      linarith only [eq,mul_le_one₀ hs' ht ht']
    have mid : 2*y ≤ s+t := by
      apply le_of_sq_le_sq _ (by positivity)
      linarith only [eq,sq_nonneg (s-t)]
    have atOne : 0.736 + (1-0.736)*(s*t) ≤ 0.225*(s+t)+0.55 := by
      have gap := mul_nonneg (sub_nonneg.mpr hi)
        (show 0 ≤ 0.264*(1+y)-0.45 by linarith)
      linarith only [gap,eq,mid]
    rcases le_total (s*t) 0.55 with small | big
    · linarith only [mid,lo,mul_le_mul_of_nonneg_left small (sub_nonneg.mpr h)]
    · linarith only [atOne,mul_le_mul_of_nonneg_left big (sub_nonneg.mpr hr')]

/-- The strict gap in (6), using probabilities, not rounded logarithms. -/
theorem below_target (d q : ℝ) (lo : 0.551 ≤ d) (hi : d ≤ 0.552)
    (joint : q ≤ d-0.736*d*(1-d)) : q < 0.37 ∧ 0.37^3 < d^5 := by
  have sq := pow_le_pow_left₀ (by norm_num : (0:ℝ) ≤ 0.551) lo 5
  have sq' := pow_le_pow_left₀ (by linarith : 0 ≤ d) hi 2
  constructor <;> linarith only [joint,sq,sq',hi]

/-- Crossing the first offset width of a pair with a nearby one. -/
theorem bin (s t f : ℝ) (ht : 0 ≤ t) (cap : t ≤ 1) (small : s*t < 0.548)
    (close : f ≤ s+0.001) : f*t < 0.549 := by
  linarith only [small,cap,mul_le_mul_of_nonneg_right close ht]

/-- (8) in squared form given the two triple-area bounds. -/
theorem crossing (a b u v x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (g : x ≤ 2*(a*b)) (f : y ≤ 2*(u*v)) :
    x*y ≤ (a*v + b*u)^2 := by
  have h := mul_le_mul g f hy (hx.trans g)
  linarith only [h,sq_nonneg (a*v-b*u)]

/-- The final bound per bin in (9). -/
theorem charge (x e : ℝ) (he : 0 < e) :
    x - (x^2-e*x)/(1000*e) ≤ 251*e := by
  rw [sub_le_comm, le_div_iff₀ (by positivity)]
  linarith only [sq_nonneg (2*x-1001*e),sq_nonneg e]

#print axioms omission
#print axioms below_target
#print axioms bin
#print axioms crossing
#print axioms charge
end
end StripGroups
