import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DenseCover.Trees

/-- Direct common-zero loss, with the corrected second factor. -/
theorem binary_price (s t j : ℝ) (hs : s^2 = s) (ht : t^2 = t) :
    t*(1-s)+(s-t)*j+j*(j-1)/2 = (s-t+j)*(s-t+j-1)/2 := by
  linarith

theorem singleton : (1-0+(0:ℝ)) * (1-0+0-1) / 2 = 0 := by ring

theorem fractional (x y a b c : ℝ) (ha : a ≤ x) (hb : b ≤ y)
    (hc : c ≤ 1-x-y) : a+b+c ≤ 1 := by linarith

theorem root (d : ℝ) (h : 4 ≤ d) :
    d*(d-1)*(d-2)*(d-3) ≤ 16*(d/2*(d/2-1))^2 := by
  have : 0 ≤ d*(d-2)*(2*d-3) :=
    mul_nonneg (mul_nonneg (by linarith) (by linarith)) (by linarith)
  linarith

theorem choose_two (p : ℝ) (hp : 1/8 ≤ p) (hq : p ≤ 1/2) :
    7/32 ≤ p+(1-p)*p-p^2 := by
  nlinarith

theorem outside (a b c : ℝ) (ha : 7/32-1/64 ≤ a)
    (hb : |b| ≤ 1/64) (hc : |c| ≤ 1/64) : 3/32 ≤ a+b+c := by
  rw [abs_le] at hb hc
  linarith

/-- A vanishingly small pattern mass still yields the full comparison. -/
theorem positive (p t a b c : ℝ) (hp : 0 < p) (ht : t ≤ 1)
    (h1 : 0 ≤ 1-p) (comp : 3/32 ≤ b)
    (upper : (1-p)*1+p*b ≤ (1-p)*t+p*a) (edge : a ≤ 3*c) :
    1/32 ≤ c := by
  have hb : b ≤ a := by
    apply le_of_mul_le_mul_left _ hp
    linarith [mul_le_mul_of_nonneg_left ht h1]
  linarith

theorem budget {I : Type} (s : Finset I) (q : I → ℝ) (N : ℝ)
    (good : ∀ i ∈ s, 1/32 ≤ q i) (cost : ∑ i ∈ s, (q i - 1/64) ≤ 2*N) :
    (s.card : ℝ) ≤ 128*N := by
  have h := Finset.sum_le_sum (s := s)
    (f := fun _ => (1:ℝ)/64) (g := fun i => q i - 1/64)
    (fun i hi => by linarith [good i hi])
  rw [Finset.sum_const, nsmul_eq_mul] at h
  linarith

theorem transfer (u v a b δ : ℝ) (h : u < v) (hd : 0 < δ) :
    u*a+v*b < u*(a-δ)+v*(b+δ) := by
  linarith [mul_pos (sub_pos.mpr h) hd]

theorem scalar (a b c g : ℝ) (ha : a+g/2 = 0)
    (hb : b+g/2 = 0) (hc : c+g/2 = 0) :
    a+b+c = -3*g/2 := by linarith

theorem contraction (d p r : ℝ) (hp : 0 < p) (hd : d^3 < p^2)
    (h : r ≤ d*(d/p)*(d/p)) : r < 1 := by
  apply lt_of_le_of_lt h
  rw [show d*(d/p)*(d/p) = d^3/p^2 by ring]
  exact (div_lt_one (pow_pos hp 2)).mpr hd

#print axioms binary_price
#print axioms singleton
#print axioms fractional
#print axioms root
#print axioms choose_two
#print axioms outside
#print axioms positive
#print axioms budget
#print axioms transfer
#print axioms scalar
#print axioms contraction

end DenseCover.Trees
