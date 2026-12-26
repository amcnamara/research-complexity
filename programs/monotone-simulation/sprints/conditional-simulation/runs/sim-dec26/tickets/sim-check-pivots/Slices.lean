import Mathlib.Analysis.SpecialFunctions.Trigonometric.Series
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace PivotalCheck
open Real Finset

/-- The successive fair-bit exposure tree of a real observable. -/
inductive Cube : ℕ → Type where
  | leaf (v : ℝ) : Cube 0
  | node {n : ℕ} (l r : Cube n) : Cube (n+1)

namespace Cube
variable {n : ℕ}

noncomputable def mean : {i : ℕ} → Cube i → ℝ
  | _, leaf v => v
  | _, node l r => (l.mean + r.mean)/2

noncomputable def cdf (x : ℝ) : {i : ℕ} → Cube i → ℝ
  | _, leaf v => if v ≤ x then 1 else 0
  | _, node l r => (l.cdf x + r.cdf x)/2

/-- A change of at most two per bit implies this bound on sibling means. -/
def bounded : {i : ℕ} → Cube i → Prop
  | _, leaf _ => True
  | _, node l r => l.bounded ∧ r.bounded ∧ (l.mean - r.mean)^2 ≤ 4

theorem lower (T : Cube n) (ok : T.bounded) (x t : ℝ) (ht : 0 ≤ t) :
    T.cdf x ≤ exp (t*(x-T.mean) + n*t^2/2) := by
  induction T with
  | leaf v =>
    simp only [cdf, mean, Nat.cast_zero, zero_mul, zero_div, add_zero]
    split
    · exact one_le_exp_iff.mpr (mul_nonneg ht (sub_nonneg.mpr (by assumption)))
    · exact (exp_pos _).le
  | @node n l r il ir =>
    obtain ⟨ol, or', gap⟩ := ok
    let c := t*(x - (l.mean+r.mean)/2) + n*t^2/2
    let z := t*(r.mean-l.mean)/2
    have hl : t*(x-l.mean) + n*t^2/2 = c+z := by unfold c z; ring
    have hr : t*(x-r.mean) + n*t^2/2 = c+ -z := by unfold c z; ring
    have small : z^2/2 ≤ t^2/2 := by
      unfold z
      linarith [mul_le_mul_of_nonneg_left gap (sq_nonneg t)]
    simp only [cdf, mean, Nat.cast_succ]
    calc
      _ ≤ (exp (t*(x-l.mean) + n*t^2/2) + exp (t*(x-r.mean) + n*t^2/2))/2 :=
        by linarith [il ol, ir or']
      _ = exp c * cosh z := by rw [hl, hr, exp_add c z, exp_add c (-z), cosh_eq]; ring
      _ ≤ exp c * exp (t^2/2) :=
        mul_le_mul_of_nonneg_left ((cosh_le_exp_half_sq z).trans (exp_le_exp.mpr small))
          (exp_pos _).le
      _ = _ := by rw [← exp_add]; congr 1; unfold c; ring

/-- The supplied dimension bound d may exceed the actual depth. -/
theorem tail (T : Cube n) (ok : T.bounded) (x a d : ℝ)
    (ha : 0 ≤ a) (drop : x + a ≤ T.mean) (hd : 0 < d) (depth : (n : ℝ) ≤ d) :
    T.cdf x ≤ exp (-(a^2)/(2*d)) := by
  have ht := div_nonneg ha hd.le
  refine (lower T ok x (a/d) ht).trans (exp_le_exp.mpr ?_)
  calc
    _ ≤ a/d*(-a) + d*(a/d)^2/2 := by
      linarith [mul_le_mul_of_nonneg_left (show x-T.mean ≤ -a by linarith) ht,
        mul_le_mul_of_nonneg_right depth (sq_nonneg (a/d))]
    _ = _ := by field_simp; ring

end Cube

/-- A direct alternative to entropy splitting. The low slice means are
rare under the exposed law. Over every other slice few live completions
survive. The retained mass is at least half the original density d.
Use Z = B R and H = γ² R. -/
theorem gain {Y : Type} (s : Finset Y) (w f g : Y → ℝ)
    {L H Z d : ℝ} (budget : H ≤ Z) (big : log 2 ≤ H/32) (dense : exp (-Z) ≤ d)
    (nw : ∀ y ∈ s, 0 ≤ w y) (norm : ∑ y ∈ s, w y = 1)
    (retained : d/2 ≤ ∑ y ∈ s, w y * f y)
    (rare : (∑ y ∈ s, if g y ≤ L/3 then w y else 0) ≤ exp (-H/9))
    (thin : ∀ y ∈ s, L/3 < g y → f y ≤ exp (-(16*Z)/9)) :
    ∃ y ∈ s, d * exp (H/32) < f y := by
  have logpos : 0 < log 2 := log_pos (by norm_num)
  have quarter : exp (-(log 2 + log 2)) = 1/4 := by
    rw [exp_neg, exp_add, exp_log (by norm_num : (0 : ℝ) < 2)]
    norm_num
  have dp := (exp_pos _).trans_le dense
  have small : exp (-H/9) * (d * exp (H/32)) < d/4 := by
    have h : exp (-H/9 + H/32) < exp (-(log 2 + log 2)) :=
      exp_lt_exp.mpr (by linarith)
    rw [exp_add, quarter] at h
    linarith [mul_lt_mul_of_pos_left h dp]
  have other : exp (-(16*Z)/9) < d/4 := by
    have h : exp (-(16*Z)/9) < exp (-Z + -(log 2 + log 2)) :=
      exp_lt_exp.mpr (by linarith)
    rw [exp_add, quarter] at h
    linarith
  by_contra! fail
  have one (y : Y) (hy : y ∈ s) :
      w y * f y ≤ (if g y ≤ L/3 then w y else 0) * (d * exp (H/32)) +
        w y * exp (-(16*Z)/9) := by
    split
    · exact (mul_le_mul_of_nonneg_left (fail y hy) (nw y hy)).trans
        (le_add_of_nonneg_right (mul_nonneg (nw y hy) (exp_pos _).le))
    · rename_i high
      rw [zero_mul, zero_add]
      exact mul_le_mul_of_nonneg_left (thin y hy (lt_of_not_ge high)) (nw y hy)
  have h := sum_le_sum (s := s) one
  rw [sum_add_distrib, ← sum_mul, ← sum_mul, norm, one_mul] at h
  have pay := mul_le_mul_of_nonneg_right rare (mul_pos dp (exp_pos (H/32))).le
  linarith

/-- The two tail estimates at the scales used in gain. -/
theorem split {n l : ℕ} (exposed : Cube n) (live : Cube l)
    (outer : exposed.bounded) (inner : live.bounded)
    {M L p H Z : ℝ} (hm : 0 < M) (hl : 0 ≤ L) (hp : 0 < p)
    (bigMean : L ≤ exposed.mean) (loss : L^2 = M*H)
    (rate : 64*p*Z = H) (outN : (n : ℝ) ≤ 2*M) (inN : (l : ℝ) ≤ 2*p*M) :
    exposed.cdf (L/3) ≤ exp (-H/9) ∧
    (L/3 < live.mean → live.cdf 0 ≤ exp (-(16*Z)/9)) := by
  constructor
  · refine (exposed.tail outer (L/3) (2*L/3) (2*M) (by positivity)
      (by linarith) (by positivity) outN).trans ?_
    apply exp_le_exp.mpr
    field_simp
    rw [div_le_div_iff₀ (by positivity) (by positivity)]
    linarith
  · intro high
    refine (live.tail inner 0 (L/3) (2*p*M) (by positivity)
      (by linarith) (by positivity) inN).trans ?_
    apply exp_le_exp.mpr
    field_simp
    rw [div_le_div_iff₀ (by positivity) (by positivity)]
    linarith [congrArg (fun a : ℝ => M*a) rate]

#print axioms gain
#print axioms split
#print axioms Cube.lower
#print axioms Cube.tail
end PivotalCheck
