import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/- Independent class selection. The first bound is the union estimate.
   The second charges the chance of retaining a witness against the
   frequency with which the corresponding physical inequality is deleted. -/
namespace RestrictionConflicts

theorem miss (p : ℝ) (hu : p ≤ 1) (n : ℕ) :
    1 - (n : ℝ) * p ≤ (1-p)^n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ, Nat.cast_succ]
    have h := mul_le_mul_of_nonneg_right ih (sub_nonneg.mpr hu)
    have h0 : (0:ℝ) ≤ n := Nat.cast_nonneg n
    nlinarith [mul_nonneg h0 (sq_nonneg p)]

theorem charge (k f p : ℝ) (d : ℕ) (hp : 0 ≤ p) (hu : p ≤ 1)
    (price : 2*k*f*p = 1) (few : (d : ℝ) + 1 ≤ k*f) :
    1 ≤ 4*k*f * (p * (1-p)^d) := by
  have hm := mul_le_mul_of_nonneg_right few hp
  have hb : (1:ℝ)/2 ≤ (1-p)^d := by
    linarith [miss p hu d]
  have h := congrArg (fun x : ℝ => x * (1-p)^d) price
  dsimp at h
  nlinarith

theorem distinct (sl : ℝ) (positive : 0 < sl) (other base base' : ℝ)
    (ho : other = 0) (hb : base = 0) (hb' : base' = 0) :
    0 < (sl - base) - (other - base') := by linarith

#print axioms miss
#print axioms charge
#print axioms distinct
end RestrictionConflicts
