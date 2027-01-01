import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace RadialTilt

theorem inactive (p m q x y : ℝ)
    (p0 : 0 < p) (pt : p ≤ 1/16) (hm : 2 ≤ m)
    (edge : 9/10*p^2 ≤ q) (hx : x ≤ 11/10*p) (hy : y ≤ 11/10*p) :
    0 ≤ q - (x+y)/(m-1) + 2/(m*(m-1)) := by
  have hp : 0 < m := by linarith
  have hd : 0 < m-1 := by linarith
  have hmp := mul_pos hp p0
  have h1 := mul_le_mul_of_nonneg_right edge (mul_pos hp hd).le
  have h2 := mul_le_mul_of_nonneg_right (add_le_add hx hy) hp.le
  have h3 := mul_le_mul_of_nonneg_left pt hmp.le
  have gap : 0 < 9/10*(m*p)^2-23/10*(m*p)+2 := by
    nlinarith [sq_nonneg (18*(m*p)-23)]
  apply le_of_mul_le_mul_right _ (mul_pos hp hd)
  rw [zero_mul, add_mul, sub_mul, div_mul_cancel₀ _ (mul_pos hp hd).ne']
  have simpM : (x+y)/(m-1)*(m*(m-1)) = (x+y)*m := by
    rw [mul_comm m (m-1), ← mul_assoc, div_mul_cancel₀ _ hd.ne']
  rw [simpM]
  nlinarith

theorem active (p m q x y f : ℝ)
    (hm : 2 ≤ m) (edge : 9/10*p^2 ≤ q) (hf : 0 ≤ f)
    (hx : x ≤ p^2/25) (hy : y ≤ p^2/25) :
    0 ≤ q - (x+y)/(m-1) + 2*f/(m*(m-1)) := by
  have hp : 0 < m := by linarith
  have hd : 0 < m-1 := by linarith
  apply add_nonneg _ (div_nonneg (by linarith) (mul_pos hp hd).le)
  apply sub_nonneg.mpr
  rw [div_le_iff₀ hd]
  have hq : 0 ≤ q := by nlinarith
  nlinarith

theorem debit (T lower cost F s : ℝ)
    (ht : 0 < T) (hs : 0 ≤ s) (htot : 3/4*T ≤ lower)
    (hcross : cost ≤ T/8) (hpay : lower-cost ≤ s*F)
    (hf : F ≤ 9/8) : T/2 < s := by
  nlinarith [mul_le_mul_of_nonneg_left hf hs]

theorem upper_offset (a q B v theta bound cap C H : ℝ)
    (ha : 0 < a) (ha' : a ≤ 1) (hq : 1 ≤ q) (hb : 0 < B)
    (ht : theta ≤ bound+1) (hp : a*bound ≤ q*B*v + H*cap)
    (hs : C*cap ≤ a) (hh : H ≤ C) (hc : 0 ≤ cap) :
    (a*theta)/(q*B) ≤ v+2/B := by
  have hq' : 0 < q := by linarith
  have h1 := mul_le_mul_of_nonneg_left ht ha.le
  have h2 := mul_le_mul_of_nonneg_right hh hc
  rw [div_le_iff₀ (mul_pos hq' hb), add_mul]
  have simpB : 2/B*(q*B) = 2*q := by
    rw [mul_comm q B, ← mul_assoc, div_mul_cancel₀ _ hb.ne']
  rw [simpB]
  nlinarith

theorem room (r b s : ℤ) (mass e : ℝ)
    (pos : 15/16 ≤ mass)
    (small : e ≤ 245/1600)
    (ineq : (↑(r-b-s) : ℝ)*mass ≤ e) :
    r-b ≤ s := by
  by_contra hn
  have h1 : (1:ℝ) ≤ (↑(r-b-s):ℝ) := by exact_mod_cast (show 1 ≤ r-b-s by omega)
  nlinarith

#print axioms room
#print axioms inactive
#print axioms active
#print axioms debit
#print axioms upper_offset

end RadialTilt
