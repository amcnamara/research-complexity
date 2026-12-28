import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/- Finite inequalities for simultaneous profiles. Probability identities,
   addresses and running times are hypotheses or separate hand arguments. -/
namespace ThreeProfiles

-- A = D E(X^2), B = D(D-1)(E X)^2 for one signed difference.
theorem fourth (a b w : ℝ) (lo : 1/2 ≤ a) (hb : 0 ≤ b)
    (terms : w ≤ a + 4*b + 3*a^2 + 6*a*b + b^2) :
    w ≤ 11*(a+b)^2 := by
  nlinarith [sq_nonneg b, mul_nonneg (by linarith : 0 ≤ a+b)
    (by linarith : 0 ≤ a+b-1/2)]

theorem hit (v w p : ℝ) (hv : 1/2 ≤ v) (hp : 0 ≤ p)
    (four : w ≤ 11*v^2) (cs : v^2 ≤ p*w) :
    1/11 ≤ p := by
  by_contra! bad
  have pos : 0 < v := by linarith
  have h := mul_lt_mul_of_pos_right bad (show 0 < 11*v^2 by positivity)
  linarith [mul_le_mul_of_nonneg_left four hp]

theorem thresholdMargin :
    (1-1/16384 : ℝ)/11 - 4/(2*15^2) > 1/16 := by norm_num

theorem oneStep (s p : ℝ) (h : 1/16 ≤ (8*s)*p) :
    1 ≤ (128*s)*p := by
  linarith

-- The centre chooses a bit independently for each repeated row.
theorem centre (j : ℕ) (z : Bool) :
    min j (4-j) ≤ if z then 4-j else j := by
  cases z <;> simp

theorem uniform :
    ((1*4+2*6+1*4 : ℝ) / (4*16)) = 5/16 := by norm_num

-- Union bounds on a single block of iid draws before taking m powers.
theorem miss (a b v l e : ℝ)
    (error : 0 ≤ e)
    (aLo : 1-l*v ≤ a) (aHi : a ≤ 1-l*v+10*e)
    (bLo : 1-l*v ≤ b) (bHi : b ≤ 1-l*v+6*e) :
    |a-b| ≤ 10*e := by
  rw [abs_le]
  constructor <;> linarith

-- Per-column coverage and the final joint selection, with Q=2^b.
theorem assembly (Q fine bad : ℝ)
    (hf : fine * Q^3 ≤ 1) (hb : bad * Q^3 ≤ 1) :
    (fine + bad) * Q^3 ≤ 2 := by linarith

theorem joint (Q loss : ℝ) (hq : 4 ≤ Q)
    (cover : loss * Q^3 ≤ Q^2/4 + 2) :
    loss * Q ≤ 1/2 := by
  apply le_of_mul_le_mul_right _ (show 0 < Q^2 by positivity)
  nlinarith

-- The sum of the positive errors counts only the excessive entries.
theorem certificate (plus minus bound : ℝ)
    (hi : plus ≤ bound) (mean : minus - plus ≤ bound) :
    plus+minus ≤ 3*bound := by linarith

theorem five (p : ℝ) :
    (5*(p*(1-p)^4 + p^4*(1-p)) + 20*(p^2*(1-p)^3 + p^3*(1-p)^2))/5 =
      p*(1-p)+(p*(1-p))^2 := by ring

theorem fiveMargin (p : ℝ) (hl : 0 ≤ p) (hu : p ≤ 1) :
    (p-1/2)^2 ≤ 5/16 - (p*(1-p)+(p*(1-p))^2) := by
  have t : 0 ≤ p*(1-p) := mul_nonneg hl (sub_nonneg.mpr hu)
  have z : p*(1-p) ≤ 1/4 := by nlinarith [sq_nonneg (p-1/2)]
  nlinarith [mul_nonneg (by linarith : 0 ≤ 1/4-p*(1-p))
    (by linarith : 0 ≤ 1/4+p*(1-p))]

theorem priced (g : ℝ) :
    (5/2)*(21+2*g) < 60+5*g ∧ (5:ℝ)/2*45 < 128 := by
  constructor <;> linarith

theorem triple (L p a : ℝ) (hl : 1 ≤ L) (ha : 0 ≤ a)
    (corr : L*(1-2*p) ≥ L*a+(1-a)^2/4) :
    L*(1/4-p/2) ≥ 1/16 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hl) ha, sq_nonneg a]

#print axioms fourth
#print axioms hit
#print axioms thresholdMargin
#print axioms oneStep
#print axioms centre
#print axioms uniform
#print axioms miss
#print axioms assembly
#print axioms joint
#print axioms certificate
#print axioms five
#print axioms fiveMargin
#print axioms priced
#print axioms triple
end ThreeProfiles
