import Mathlib.Data.Rat.Cast.Order
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Arithmetic of the stronger prefix test. Scale mixed, constant and
double-mixed masses by s, giving x,y,d respectively. The two extra terms
pay for outputs gained by choosing among both available kinds of table. -/
namespace Masks

lemma extra {x y d w e f : ℚ} (hy : y ≤ 1) (hd : 0 ≤ d)
    (hw : 0 ≤ w) (he : 0 ≤ e) (hf : 0 ≤ f) (account : y-d ≤ e+f)
    (l : (1+w)*(x+e) ≤ 1) (r : (1-w)*(x+f) ≤ 1) :
    y ≤ d + 4*(1-x) := by
  rcases le_total x (3/4) with small|big
  · linarith
  have x0 : 0 ≤ x := by linarith
  have wx : w*x ≤ 1-x := by linarith [mul_nonneg hw he]
  have third : 3*w ≤ 1 := by linarith [mul_le_mul_of_nonneg_left big hw]
  have one : e ≤ 1-x := by linarith [mul_nonneg hw (add_nonneg x0 he)]
  have three : f ≤ 3*(1-x) := by
    linarith [mul_le_mul_of_nonneg_right third hf]
  linarith

/-- Sufficiency of the two necessary costs when p ≤ 1/10. Assumptions
are stated after scaling the maximum legal child score to one. -/
theorem sharp {p r s a x y d w e f : ℚ}
    (hp : 0 ≤ p) (tiny : 10*p ≤ 1) (hr : 0 ≤ r) (one : r < 1)
    (scale : s = 1-r^2) (ha : 0 ≤ a) (ha' : a ≤ 1)
    (y0 : 0 ≤ y) (d0 : 0 ≤ d)
    (mixed : x ≤ 1) (flex : (1-a^2)*x ≤ s)
    (fixed : (1+a)*y ≤ 1) (double : (1+a)*d ≤ s)
    (hw : 0 ≤ w) (he : 0 ≤ e) (hf : 0 ≤ f) (account : y-d ≤ e+f)
    (l : (1+w)*(x+e) ≤ 1) (u : (1-w)*(x+f) ≤ 1) :
    (1-p)*x+p*y ≤ max ((1-p)*s+p) (1-p*r) := by
  have p1 : 0 ≤ 1-p := by linarith
  have s1 : s ≤ 1 := by nlinarith
  have y1 : y ≤ 1 := by linarith [mul_nonneg ha y0]
  have plus := extra y1 d0 hw he hf account l u
  have mix : (1-p)*x+p*y ≤ (1-5*p)*x+p*d+4*p := by
    linarith only [mul_le_mul_of_nonneg_left plus hp]
  have five : 0 ≤ 1-5*p := by linarith
  have low (a' : a < 1) : 0 < 1-a^2 := by nlinarith
  rcases le_total a p with ap|pa
  · apply le_trans _ (le_max_left _ _)
    apply le_of_mul_le_mul_left _ (low (by linarith))
    have sa : (1-p)*s+p ≤ 1 := by linarith [mul_le_mul_of_nonneg_left s1 p1]
    have t : a*((1-p)*s+p) ≤ p :=
      (mul_le_mul_of_nonneg_left sa ha).trans (by simpa using ap)
    linarith only [mul_le_mul_of_nonneg_left flex p1,
      mul_le_mul_of_nonneg_left fixed (mul_nonneg hp (sub_nonneg.mpr ha')),
      mul_le_mul_of_nonneg_left t ha]
  apply le_trans _ (le_max_right _ _)
  apply mix.trans
  rcases le_total r a with ra|ar
  · have dd : d ≤ 1-r := by
      apply le_of_mul_le_mul_left _ (show 0 < 1+r by linarith)
      linarith [mul_le_mul_of_nonneg_right ra d0]
    linarith only [mul_le_mul_of_nonneg_left mixed five, mul_le_mul_of_nonneg_left dd hp]
  · have cut : p*(1-r)*(1-a) ≤ (1-5*p)*(r+a) := by
      calc
        _ ≤ p*(1-r) := mul_le_of_le_one_right (mul_nonneg hp (by linarith)) (by linarith)
        _ ≤ p := mul_le_of_le_one_right hp (by linarith)
        _ ≤ (1-5*p)*(2*p) := by linarith only [mul_le_mul_of_nonneg_left tiny hp]
        _ ≤ _ := mul_le_mul_of_nonneg_left (by linarith) five
    apply le_of_mul_le_mul_left _ (low (by linarith))
    rw [scale] at flex double
    linarith only [mul_le_mul_of_nonneg_left flex five,
      mul_le_mul_of_nonneg_left double (mul_nonneg hp (sub_nonneg.mpr ha')),
      mul_le_mul_of_nonneg_left cut (sub_nonneg.mpr ar)]

#print axioms sharp
end Masks
