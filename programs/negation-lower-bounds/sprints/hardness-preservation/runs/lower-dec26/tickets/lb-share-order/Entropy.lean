import Mathlib.Analysis.SpecialFunctions.Log.NegMulLog
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

namespace OrderedPins

open Real

/-- Entropy at a monotone split. No lower bound on the smaller section. -/
theorem split_bound {q a b : ℝ} (hq : 0 < q) (hq' : q ≤ 1)
    (ha : 0 ≤ a) (hab : a ≤ b) :
    negMulLog ((1-q)*a + q*b) ≤ (1-q)*negMulLog a + q*negMulLog b +
      negMulLog q * (b-a) := by
  let r := (1-q)*a + q*b
  have hr : r = a + q*(b-a) := by unfold r; ring
  have har : a ≤ r := by
    rw [hr]
    exact le_add_of_nonneg_right (mul_nonneg hq.le (sub_nonneg.mpr hab))
  change negMulLog r ≤ _
  by_cases hr0 : r = 0
  · have a0 := le_antisymm (har.trans hr0.le) ha
    have b0 : b = 0 := by
      rw [hr0, a0, sub_zero, zero_add] at hr
      exact (mul_eq_zero.mp hr.symm).resolve_left hq.ne'
    simp [a0,b0,hr0]
  have pr := lt_of_le_of_ne (ha.trans har) (Ne.symm hr0)
  let p := a/r
  have hp : 0 ≤ p := div_nonneg ha pr.le
  have hp' : 0 ≤ 1-p := sub_nonneg.mpr ((div_le_one pr).mpr har)
  have e : p + (1-p) = 1 := by ring
  have pa : p*r = a := div_mul_cancel₀ _ hr0
  have pb : (1-p)*(r/q) = b-a := by
    rw [← mul_div_assoc, sub_mul, one_mul, pa, div_eq_iff hq.ne']
    linarith [hr, mul_comm (b-a) q]
  have x := concaveOn_negMulLog.2 pr.le (le_refl (0 : ℝ)) hp hp' e
  have y := concaveOn_negMulLog.2 pr.le (div_nonneg pr.le hq.le) hp hp' e
  simp only [smul_eq_mul, pa, negMulLog_zero, mul_zero, add_zero] at x
  simp only [smul_eq_mul, pa, pb, show a + (b-a) = b by ring] at y
  have z := negMulLog_mul q (r/q)
  rw [mul_div_cancel₀ _ hq.ne'] at z
  have w := congrArg (fun t => (1-p)*t) z
  have c := congrArg (fun t => t * negMulLog q) pb
  dsimp only at w c
  linarith only [mul_le_mul_of_nonneg_left x (sub_nonneg.mpr hq'),
    mul_le_mul_of_nonneg_left y hq.le, w, c]

/-- The two statistics of a finite decision tree on independent q-bits.
At a split the high mean dominates the low mean. For an increasing Boolean
function, exposing positions in order gives these mean/influence recursions. -/
inductive Stats (q : ℝ) : ℝ → ℝ → Prop
  | no : Stats q 0 0
  | yes : Stats q 1 0
  | split {a b i j : ℝ} : Stats q a i → Stats q b j → a ≤ b →
      Stats q ((1-q)*a + q*b) ((1-q)*i + q*j + (b-a))

theorem tree_entropy {q a i : ℝ} (hq : 0 < q) (hq' : q ≤ 1) (s : Stats q a i) :
    0 ≤ a ∧ negMulLog a ≤ negMulLog q * i := by
  induction s with
  | no => simp
  | yes => simp
  | @split a b i j _ _ hab lo hi =>
    have u := sub_nonneg.mpr hq'
    exact ⟨add_nonneg (mul_nonneg u lo.1) (mul_nonneg hq.le hi.1), by
      linarith only [split_bound hq hq' lo.1 hab, mul_le_mul_of_nonneg_left lo.2 u,
        mul_le_mul_of_nonneg_left hi.2 hq.le]⟩

#print axioms split_bound
#print axioms tree_entropy
end OrderedPins
