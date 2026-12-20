import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace OmissionGap

theorem ambiguous (a g d : ℝ) (ha : 0 ≤ a) (hg : g ≤ 1) (hd : 0 ≤ d)
    (need : 5 < 4-2*a+g*(1+d)) :
    a+1-g < d := by nlinarith

theorem force (d h e q : ℝ) (hd : 0 < d) (hd' : d ≤ 1/32)
    (hh : h ≤ 1/8) (he : e ≤ d/100)
    (budget : (1-d/4)*(1+d)*(1-q) ≤ (1+e)*(1-h)) :
    h+d/2 ≤ q := by
  have hd2 : d*d ≤ d/32 := by nlinarith
  have hw : d-d/4-d*d/4-e ≥ 7*d/10 := by linarith
  have hprod := mul_le_mul hw (show (7:ℝ)/8 ≤ 1-h by linarith)
    (by norm_num) (by linarith)
  by_contra! hyp
  have hpos : 0 < (1-d/4)*(1+d) :=
    mul_pos (by linarith) (by linarith)
  have hlt := mul_lt_mul_of_pos_left hyp hpos
  have hsm : (1-d/4)*(1+d) ≤ 33/32 := by nlinarith
  have hsm' := mul_le_mul_of_nonneg_right hsm hd.le
  linarith only [budget, hprod, hlt, hsm', hd]

theorem degrade (x y a b : ℝ) (hx : 0 ≤ x) (hy : y ≤ 1)
    (ha : x ≤ a) (hb : b ≤ y) (hab : a < b) :
    ∃ u v : ℝ, 0 ≤ u ∧ 0 ≤ v ∧ u+v ≤ 1 ∧ u+v*x = a ∧ u+v*y = b := by
  let v := (b-a)/(y-x)
  have pos : 0 < y-x := by linarith
  have he : v*(y-x) = b-a := div_mul_cancel₀ _ pos.ne'
  have hv : 0 ≤ v := div_nonneg (by linarith) pos.le
  have hw : v ≤ 1 := (div_le_one pos).mpr (by linarith)
  refine ⟨a-v*x,v,?_,hv,?_,?_,?_⟩
  · nlinarith
  · nlinarith [mul_nonneg (sub_nonneg.mpr hw) (sub_nonneg.mpr hy)]
  · ring
  · linarith

theorem increment (d h p v l : ℝ) (hd : 0 < d) (hh : 0 < h)
    (hp : 0 < p) (hu : p ≤ 9*h/8) (hv : d/3 ≤ p-v)
    (hl : 0 < l) (hl' : l ≤ 7/10) :
    d^3/(256*h) ≤ d/16 * ((p-v)^2/(2*p*l)) := by
  have h1 : d^2/9 ≤ (p-v)^2 := by nlinarith
  have h2 : p*l ≤ (9*h/8)*(7/10) := mul_le_mul hu hl' hl.le (by positivity)
  rw [← mul_div_assoc, div_le_div_iff₀ (by positivity) (by positivity)]
  have h3 := mul_le_mul_of_nonneg_left h1 (show 0 ≤ d*h by positivity)
  have h4 := mul_le_mul_of_nonneg_left h2 (show 0 ≤ d^3 by positivity)
  linarith only [h3, h4, show 0 < d^3*h by positivity]

#print axioms ambiguous
#print axioms force
#print axioms degrade
#print axioms increment
end OmissionGap
