import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

/-! Scaled support tests with unit absolute error. All quantities here
are in the original scale of the probe box. No derivative is used. -/

namespace RoundProbe

/-- A winner at the center is feasible at zero and twice the center.
This controls its affine intercept independently of dimension. -/
theorem intercept (c z h : ℝ) (zero : c ≤ 1)
    (hit : h-1 ≤ c+z) (twice : c+2*z ≤ 2*h+1) :
    -3 ≤ c ∧ c ≤ 1 := by
  exact ⟨by linarith,zero⟩

/-- h is the target at the center, and p its change along one row.
The same target vertex wins at both perturbed centers. -/
theorem row (c z h p l v w : ℝ) (hlo : -3 ≤ c) (hhi : c ≤ 1)
    (hit : h-1 ≤ c+z)
    (plus : c+z+l ≤ h+p+1) (minus : c+z-l ≤ h-p+1)
    (approx : |v-w| ≤ 1) :
    |(v-c-l)-(w-p)| ≤ 6 := by
  obtain ⟨a,b⟩ := abs_le.mp approx
  apply abs_le.mpr
  constructor <;> linarith

/-- Use the sum of the slacks at opposite singleton probes for the
empty row. Their slopes cancel on every feasible column. -/
theorem empty (c x y t l : ℝ) (hlo : -3 ≤ c) (hhi : c ≤ 1)
    (pos : |x-t| ≤ 1) (neg : |y| ≤ 1) :
    |(x-c-l + (y-c+l))-t| ≤ 8 := by
  obtain ⟨a,b⟩ := abs_le.mp pos
  obtain ⟨d,e⟩ := abs_le.mp neg
  apply abs_le.mpr
  constructor <;> linarith

/-- A nonnegative sum that vanishes at an attained point forces the
constant in its affine Farkas representation to vanish. -/
theorem tight (constant rest : ℝ) (a : 0 ≤ constant) (b : 0 ≤ rest)
    (atOpt : constant+rest=0) : constant=0 := by linarith

/-- A disjoint entry with a bounded error has a large contribution. -/
theorem choose {ι : Type} [Fintype ι] (v : ι → ℝ) (t : ℝ) (ht : 16 < t)
    (pay : t - 8 ≤ ∑ i, v i) :
    ∃ i, t < 2*(Fintype.card ι:ℝ)*v i := by
  by_contra! small
  have h := Finset.sum_le_sum (s := Finset.univ) fun i _ => small i
  rw [← Finset.mul_sum, Finset.sum_const, Finset.card_univ, nsmul_eq_mul] at h
  have pos : (0:ℝ) < Fintype.card ι := by
    by_contra! bad
    have nil : Fintype.card ι = 0 := by exact_mod_cast le_antisymm bad (Nat.cast_nonneg _)
    haveI := Fintype.card_eq_zero_iff.mp nil
    simp at pay
    linarith
  nlinarith [mul_le_mul_of_nonneg_left pay pos.le, mul_lt_mul_of_pos_left ht pos]

/-- If two disjoint entries choose the same rank-one term, that term
cannot have a small cross entry. H bounds normalized matrix entries. -/
theorem cross (r H T a b x y : ℝ) (ht : 0 < T)
    (cost : 32*r^2*H < T) (ax : T < 2*r*a) (by' : T < 2*r*b)
    (rankOne : a*b = x*y) (ny : 0 ≤ y) (cap : y ≤ T*H) :
    8 < x := by
  by_contra! small
  have ub := mul_le_mul small cap ny (show (0:ℝ) ≤ 8 by norm_num)
  have low := mul_lt_mul_of_pos_left by' (ht.trans ax)
  have sq := mul_lt_mul_of_pos_right ax ht
  have big : T*T < 4*r^2*(a*b) := by nlinarith
  rw [rankOne] at big
  linarith [mul_le_mul_of_nonneg_left ub (sq_nonneg r), mul_lt_mul_of_pos_left cost ht]

#print axioms intercept
#print axioms row
#print axioms empty
#print axioms tight
#print axioms choose
#print axioms cross

end RoundProbe
