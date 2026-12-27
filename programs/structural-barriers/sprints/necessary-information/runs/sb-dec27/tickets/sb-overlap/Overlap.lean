import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Data.Real.Sqrt
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! Finite core of the order bound. Corner names are masks relative to the pilot
    mode. The exceptional location and the order may be arbitrarily coupled. -/
namespace Overlap
open Finset Real

inductive Corner where
  | center | a | b | both
  deriving DecidableEq
open Corner

/-- The event outside the packing requires the other singleton. -/
def pick (firstA : Bool) : Corner := if firstA then b else a

/-- 27 times the reference answer-error mass. -/
def weight (w : Bool) (exceptional atPoint : Corner) : ℝ :=
  if atPoint = exceptional then (if w then 1 else 8) else (if w then 4 else 2)

noncomputable def score (w : Bool) (exceptional target : Corner) : ℝ :=
  if exceptional = target then (if w then -3/4 else 3) else 0

/-- Equation (9) after clearing the pilot mode probability. The common
    factor z absorbs the reciprocal normalizer and any history mass. -/
theorem neighbor (p₀ p₁ z : ℝ) (w firstA : Bool) (t : Corner) :
    p₀ * (p₁ * z * weight w t (pick firstA) - p₁ * z * weight w t b) =
    p₁ * (p₀ * z * weight w t center * score w t (pick firstA) -
          p₀ * z * weight w t center * score w t b) := by
  cases t <;> cases firstA <;> cases w <;>
    simp (config := { decide := true }) [pick, weight, score] <;> ring

/-- Aggregate over the finitely many values of (third error, first label,
    exceptional location relative to the mode). -/
theorem signedDifference {ι : Type} [Fintype ι] (p₀ p₁ : ℝ) (z : ι → ℝ)
    (w firstA : ι → Bool) (t : ι → Corner) :
    p₀ * ((∑ i, p₁ * z i * weight (w i) (t i) (pick (firstA i))) -
          (∑ i, p₁ * z i * weight (w i) (t i) b)) =
    p₁ * ((∑ i, p₀ * z i * weight (w i) (t i) center * score (w i) (t i) (pick (firstA i))) -
          (∑ i, p₀ * z i * weight (w i) (t i) center * score (w i) (t i) b)) := by
  rw [← sum_sub_distrib, ← sum_sub_distrib, mul_sum, mul_sum]
  exact sum_congr rfl (fun i _ => neighbor p₀ p₁ (z i) (w i) (firstA i) (t i))

/-- One term in the binary relative entropy estimate. -/
theorem rootTerm (p q : ℝ) (hp : 0 < p) (hq : 0 < q) :
    (√p - √q)^2 ≤ p * log (p/q) - p + q := by
  have h := log_le_sub_one_of_pos (sqrt_pos_of_pos (div_pos hq hp))
  rw [log_sqrt (div_pos hq hp).le, log_div hq.ne' hp.ne', sqrt_div hq.le] at h
  have h' := mul_le_mul_of_nonneg_left h hp.le
  have heq : p * (√q / √p) = √p * √q := by
    rw [← mul_div_assoc, div_eq_iff (sqrt_pos_of_pos hp).ne']
    nlinarith only [congrArg (fun x : ℝ => x * √q) (sq_sqrt hp.le)]
  rw [mul_sub p _ 1, heq] at h'
  rw [log_div hp.ne' hq.ne']
  nlinarith only [h', sq_sqrt hp.le, sq_sqrt hq.le]

/-- The strengthened estimate used for rare neighbors in (10). -/
theorem binaryBound (p q : ℝ) (hp : 0 < p) (hq : 0 < q) (hp' : p < 1) (hq' : q < 1) :
    (√p - √q)^2 ≤ p * log (p/q) + (1-p) * log ((1-p)/(1-q)) := by
  linarith only [rootTerm p q hp hq,
    rootTerm (1-p) (1-q) (sub_pos.mpr hp') (sub_pos.mpr hq'),
    sq_nonneg (√(1-p) - √(1-q))]

/-- A,B are the two neighbor masses, U,V the corresponding signed masses
    at the mode, and F the actual probability of the wrong order. -/
theorem orderFloor (p₀ p₁ A B U V F err drift : ℝ)
    (h₀ : 0 ≤ p₀) (h₀' : p₀ ≤ 1) (h₁ : 0 < p₁)
    (diff : p₀ * (A - B) = p₁ * (U - V))
    (ha : |A - p₁| ≤ err) (hb : |B - p₁| ≤ err)
    (hu : U ≤ 3 * F + drift) (hv : 1/9 ≤ V + drift) :
    1/27 - (2*err/p₁ + 2*drift)/3 ≤ F := by
  have h : B - A ≤ 2 * err := by linarith only [(abs_le.mp ha).1, (abs_le.mp hb).2]
  have e := le_trans (abs_nonneg _) ha
  have h' : V - U ≤ 2*err/p₁ := by
    apply (le_div_iff₀ h₁).mpr
    linarith only [diff, mul_le_mul_of_nonneg_left h h₀,
      mul_le_mul_of_nonneg_right h₀' (show 0 ≤ 2*err by linarith only [e])]
  linarith only [h', hu, hv]

#print axioms neighbor
#print axioms signedDifference
#print axioms rootTerm
#print axioms binaryBound
#print axioms orderFloor

end Overlap
