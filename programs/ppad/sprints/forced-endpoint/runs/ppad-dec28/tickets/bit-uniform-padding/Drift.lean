import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

noncomputable section
namespace PaddingDrift

def b (x : ℝ) := (1 - (1-x)^3)/2
def slope (x : ℝ) := (3 - 3*x + x^2)/2
def denom (a : ℝ) := 2 * (1 + a^3)
def diff (u v : ℝ) := u^2 + u*v + v^2
def part (a c z : ℝ) := (diff 1 (1-z) + c * diff a (a-c*z)) / denom a
def ratio (a c x : ℝ) := slope x * part a c (b x)
def bias (a c x : ℝ) := (1 + a^3 - (1-b x)^3 - (a-c*b x)^3) / denom a

theorem factor (a c x : ℝ) : bias a c x = x * ratio a c x := by
  unfold bias ratio part diff
  rw [← mul_div_assoc, ← mul_div_assoc]
  congr 1
  have eq : x * slope x = b x := by unfold slope b; ring
  rw [← mul_assoc, eq]
  ring

theorem bounds {x : ℝ} (hx : 0 ≤ x) (hx1 : x ≤ 1) : 0 ≤ b x ∧ b x ≤ 1/2 := by
  have lo := pow_nonneg (sub_nonneg.mpr hx1) 3
  have hi : (1-x)^3 ≤ 1^3 := pow_le_pow_left₀ (sub_nonneg.mpr hx1) (by linarith) _
  unfold b
  constructor <;> linarith

theorem diffMono {u v w : ℝ} (hu : 0 ≤ u) (hv : 0 ≤ v) (h : v ≤ w) :
    diff u v ≤ diff u w := by
  unfold diff
  exact add_le_add (add_le_add le_rfl (mul_le_mul_of_nonneg_left h hu))
    (pow_le_pow_left₀ hv h 2)

/- Write a = 1 - τ and c = 1 - 2τ. On this range the bias divided
   by x decreases at least linearly, including at its continuous extension. -/
theorem decrease {a c x y : ℝ} (ha : 1/2 ≤ a) (ha1 : a ≤ 1)
    (hc : 0 ≤ c) (hc1 : c ≤ 1) (hx : 0 ≤ x) (hxy : x ≤ y) (hy : y ≤ 1) :
    (y-x)/8 ≤ ratio a c x - ratio a c y := by
  have ha0 : 0 ≤ a := by linarith
  have den : 0 < denom a := by
    unfold denom
    linarith [pow_nonneg ha0 3]
  have den4 : denom a ≤ 4 := by
    unfold denom
    linarith [pow_le_pow_left₀ ha0 ha1 3]
  have hb := bounds (hx.trans hxy) hy
  have h1 : 0 ≤ 1-b y := by linarith
  have h2 : 0 ≤ a-c*b y := by linarith [mul_le_mul_of_nonneg_right hc1 hb.1]
  have ord : b x ≤ b y := by
    have h : (1-y)^3 ≤ (1-x)^3 :=
      pow_le_pow_left₀ (by linarith) (by linarith) _
    unfold b
    linarith
  have partOrd : part a c (b y) ≤ part a c (b x) := by
    unfold part
    exact div_le_div_of_nonneg_right (add_le_add
      (diffMono zero_le_one h1 (sub_le_sub_left ord _))
      (mul_le_mul_of_nonneg_left (diffMono ha0 h2
        (sub_le_sub_left (mul_le_mul_of_nonneg_left ord hc) _)) hc)) den.le
  have partLo : 1/4 ≤ part a c (b y) := by
    unfold part
    apply (le_div_iff₀ den).mpr
    have hn : 0 ≤ diff a (a-c*b y) :=
      add_nonneg (add_nonneg (sq_nonneg _) (mul_nonneg ha0 h2)) (sq_nonneg _)
    have hh : 1 ≤ diff 1 (1-b y) := by unfold diff; linarith [sq_nonneg (1-b y)]
    linarith [mul_nonneg hc hn]
  have spos : 0 ≤ slope x := by unfold slope; linarith [sq_nonneg x]
  have dec : (y-x)/2 ≤ slope x - slope y := by
    unfold slope
    nlinarith [mul_nonneg (sub_nonneg.mpr hxy) (show 0 ≤ 2-x-y by linarith)]
  unfold ratio
  linarith only [mul_le_mul_of_nonneg_left partOrd spos,
    mul_le_mul dec partLo (by linarith : (0 : ℝ) ≤ 1/4)
      ((by linarith : 0 ≤ (y-x)/2).trans dec)]

theorem ends {a c : ℝ} (ha : 1/2 ≤ a) (ha1 : a ≤ 1) (hc : 0 ≤ c) (hc1 : c ≤ 1) :
    9/8 ≤ ratio a c 0 ∧ ratio a c 1 ≤ 1/2 := by
  have ha0 : 0 ≤ a := by linarith
  have den : 0 < denom a := by unfold denom; linarith [pow_nonneg ha0 3]
  constructor
  · unfold ratio part
    rw [← mul_div_assoc]
    apply (le_div_iff₀ den).mpr
    unfold diff b slope denom
    linarith [pow_le_pow_left₀ ha0 ha1 3, mul_nonneg hc (sq_nonneg a)]
  · rw [← one_mul (ratio a c 1), ← factor]
    unfold bias
    apply (div_le_iff₀ den).mpr
    have hb : b 1 = 1/2 := by unfold b; ring
    rw [hb]
    unfold denom
    linarith [pow_nonneg (show 0 ≤ a-c*(1/2) by linarith) 3]

end PaddingDrift
end
#print axioms PaddingDrift.factor
#print axioms PaddingDrift.decrease
#print axioms PaddingDrift.ends
