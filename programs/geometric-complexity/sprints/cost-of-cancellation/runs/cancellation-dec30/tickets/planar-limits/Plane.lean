import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Arithmetic and finite sums used in the planar limits argument. -/
namespace PlanarLimits

/-- With a light block kept active, idle capacity covers its price variation. -/
theorem capacity (A B M δ L : ℝ) (ha : 0 < A) (hb : 5 * B ≤ A)
    (hδ : δ ≤ 1/5) (hm : M ≤ (1-δ)*A/2)
    (hl : |L| ≤ M + (1+δ)*B) : |L| ≤ (1-δ)*(A-B) := by
  have hd := mul_le_mul_of_nonneg_right hδ ha.le
  linarith

/-- Payments in (8) are feasible, and the aggregate correction is exact. -/
theorem pay (mass X δ L s : ℝ) (ha : 0 < mass) (hx : 1-δ ≤ X)
    (hL : |L| ≤ (1-δ)*mass) (hs : |s| ≤ 1) :
    0 ≤ X/2 - L/(2*mass)*s ∧ X/2 - L/(2*mass)*s ≤ X ∧
    L - L/(2*mass)*(2*mass) = 0 := by
  have hm : 0 < 2*mass := by linarith
  have h : |L/(2*mass)*s| ≤ X/2 := by
    rw [abs_mul]
    apply le_trans (mul_le_mul_of_nonneg_left hs (abs_nonneg _))
    rw [mul_one, abs_div, abs_of_pos hm]
    apply (div_le_iff₀ hm).mpr
    have he := mul_le_mul_of_nonneg_right hx ha.le
    linarith
  rcases abs_le.mp h with ⟨h₁,h₂⟩
  refine ⟨by linarith, by linarith, ?_⟩
  rw [div_mul_cancel₀ _ hm.ne', sub_self]

/-- Nonnegative pullback of slacks from a common affine image cannot
carry a positive constant remainder at an optimal product point. -/
theorem vanish {I : Type} [Fintype I] (res : I → ℝ) (c : ℝ)
    (hn : ∀ i, 0 ≤ res i) (hc : 0 ≤ c)
    (he : (∑ i, res i) + c = 0) :
    c = 0 ∧ ∀ i, res i = 0 := by
  have hs : 0 ≤ ∑ i, res i := Finset.sum_nonneg (fun i _ => hn i)
  have ht : ∑ i, res i = 0 := by linarith
  have ha := (Finset.sum_eq_zero_iff_of_nonneg (fun i _ => hn i)).mp ht
  exact ⟨by linarith, fun i => ha i (Finset.mem_univ i)⟩

/-- Parabolic readout valid at both endpoint choices of a lifted vertex. -/
theorem square (ε prev z : ℝ) (hz : z = ε*prev ∨ z = 1-ε*prev) :
    ε^2 * prev^2 + z - ε*prev = z^2 := by
  rcases hz with h | h <;> rw [h] <;> ring

/-- At an exact shadow price the same sign vertex wins strictly. -/
theorem exposed (s z : ℝ) (h : s ≠ z) :
    2*s*z - z^2 < 2*s*s - s^2 := by
  have hp : 0 < (s-z)^2 := sq_pos_of_ne_zero (sub_ne_zero.mpr h)
  linarith

/-- A separated pair of grid points retains opposite signs after perturbation.
The positive scale N is twice the number of binary thresholds. -/
theorem persists (N left right t a b : ℝ) (hn : 0 < N)
    (hl : N*(left-t) ≤ -1) (hr : 1 ≤ N*(right-t))
    (ha : |N*(a-(left-t))| < 1) (hb : |N*(b-(right-t))| < 1) :
    a < 0 ∧ 0 < b := by
  have h₁ := (abs_lt.mp ha).2
  have h₂ := (abs_lt.mp hb).1
  constructor
  · by_contra! hx
    have hp := mul_nonneg hn.le hx
    linarith
  · by_contra! hx
    have hp := mul_nonpos_of_nonneg_of_nonpos hn.le hx
    linarith

/-- A strict midpoint gap from one segment persists with any convex remainder. -/
theorem separated (a b x y mid : ℝ) (ha : a < 0) (hb : 0 < b)
    (h : 2*mid ≤ x+y) :
    2*(|(a+b)/2| + mid) < (|a| + x) + (|b| + y) := by
  rw [abs_of_neg ha, abs_of_pos hb]
  rcases le_total 0 ((a+b)/2) with hl | hr
  · rw [abs_of_nonneg hl]
    linarith
  · rw [abs_of_nonpos hr]
    linarith

/-- If both flips are free at a zero, the mixed increment is nonnegative. -/
theorem freeFlips (v l r both delta : ℝ)
    (inc : both - l - r + v = delta) (h : 0 ≤ both)
    (h0 : v = 0) (hl : l = 0) (hr : r = 0) : 0 ≤ delta := by
  linarith

/-- Pointwise moment inequality for the bilinear zero set in (22). -/
theorem moment (p a b c : ℝ)
    (hp : 0 ≤ p) (ha : 0 < a) (hb : 0 < b) (hc : 0 ≤ c)
    (h : 1 ≤ a*b*c) :
    3*p^2 ≤ p^3*a + p^3*b + c := by
  have hs : 0 < a + b := add_pos ha hb
  have hx := mul_nonneg (sq_nonneg (a-b)) hc
  have hy := mul_nonneg (sq_nonneg (p*(a+b)-2))
    (add_nonneg (mul_nonneg hp hs.le) (show (0:ℝ) ≤ 1 by exact zero_le_one))
  apply le_of_mul_le_mul_right _ (sq_pos_of_ne_zero hs.ne')
  linarith

/-- Finite weighted averaging of the pointwise inequality.
A and B include their zero-event indicator. -/
theorem atom {I : Type} [Fintype I] (μ z A B C : I → ℝ) (p : ℝ)
    (hp : 0 ≤ p) (pm : ∀ i, 0 ≤ μ i) (hz : ∑ i, μ i * z i = p)
    (ha : ∑ i, μ i * A i ≤ 1) (hb : ∑ i, μ i * B i ≤ 1)
    (pt : ∀ i, 3*p^2*z i ≤ p^3*A i + p^3*B i + C i) :
    p^3 ≤ ∑ i, μ i * C i := by
  have hs : 3*p^2 * (∑ i, μ i * z i) ≤
      p^3 * (∑ i, μ i * A i) + p^3 * (∑ i, μ i * B i) + ∑ i, μ i * C i := by
    rw [Finset.mul_sum, Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib,
      ← Finset.sum_add_distrib]
    apply Finset.sum_le_sum
    intro i _
    linarith only [mul_le_mul_of_nonneg_left (pt i) (pm i)]
  rw [hz] at hs
  have hpa := mul_le_mul_of_nonneg_left ha (pow_nonneg hp 3)
  have hpb := mul_le_mul_of_nonneg_left hb (pow_nonneg hp 3)
  linarith

#print axioms freeFlips
#print axioms moment
#print axioms atom
#print axioms capacity
#print axioms pay
#print axioms vanish
#print axioms square
#print axioms exposed
#print axioms persists
#print axioms separated

end PlanarLimits
