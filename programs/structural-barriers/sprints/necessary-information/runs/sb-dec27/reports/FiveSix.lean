import Mathlib.Algebra.Field.ZMod
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! Local certificates for five_six.md. The conditional laws, estimates of
their moments and the communication protocols are outside this file. -/
namespace FiveSix

theorem remaining (bad : ℝ) (cost : bad * (29/100)^2 ≤ 8005/100000) :
    1/21 ≤ 1-bad := by linarith

theorem later : 501/100 * (29/100 : ℝ)^2 < (2*(13/40))^2 := by norm_num

theorem margin (p r : ℝ) (hp : (1+322/1000)/2 ≤ p)
    (hr : r ≤ (1-322/1000)/2) : 209/1000 ≤ p-4/3*r := by linarith

theorem selection (root sel err : ℝ) (hr : root^2 ≤ 501/100)
    (he : err ≤ 316/1000000)
    (score : 209/1000 * (sel-err) - 4/3*err ≤ (root-1)/6) :
    sel < 99/100 := by
  have upper : root < 22384/10000 := by
    by_contra! hc
    nlinarith
  linarith

theorem advantage (d sel loss : ℝ) (hd : 1/21 ≤ d) (hs : sel < 99/100)
    (hl : loss ≤ 1/10000) :
    1/10000 < d*(1-sel)/2 - loss := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hd) (sub_nonneg.mpr hs.le)]

variable {J : Type*} [Fintype J]

def outside (x : J → ZMod 2) (i : J) := (∑ j, x j) + x i

theorem sum_outside [DecidableEq J] (x : J → ZMod 2) (i : J) :
    outside x i = ∑ j ∈ Finset.univ.erase i, x j := by
  unfold outside
  rw [← Finset.sum_erase_add _ x (Finset.mem_univ i), add_assoc, ← two_mul,
      show (2 : ZMod 2) = 0 by decide, zero_mul, add_zero]

theorem invert (even : Even (Fintype.card J)) : Function.Involutive (outside (J:=J)) := by
  have hc : (Fintype.card J : ZMod 2) = 0 := by
    obtain ⟨m,hm⟩ := even
    rw [hm, Nat.cast_add, ← two_mul, show (2 : ZMod 2) = 0 by decide, zero_mul]
  intro x
  funext i
  unfold outside
  rw [Finset.sum_add_distrib, Finset.sum_const, Finset.card_univ, nsmul_eq_mul, hc,
    zero_mul, zero_add, ← add_assoc, ← two_mul, show (2 : ZMod 2) = 0 by decide,
    zero_mul, zero_add]

#print axioms remaining
#print axioms later
#print axioms margin
#print axioms selection
#print axioms advantage
#print axioms sum_outside
#print axioms invert
end FiveSix
