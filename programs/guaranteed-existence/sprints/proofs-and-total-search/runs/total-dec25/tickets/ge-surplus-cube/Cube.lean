import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! Integral cancellations in the one-double witness. -/
noncomputable section
namespace SurplusCube
open MeasureTheory

def tilt (a : ℝ) (g g' g'' : ℝ → ℝ) (x : ℝ) : ℝ :=
  g x + a * g' x + (g'' x - x * g' x) / 2

private theorem sameIntegral (l r : ℝ) (f g h : ℝ → ℝ)
    (hf : Continuous f) (hg : Continuous g)
    (dh : ∀ x, HasDerivAt h (f x - g x) x) (hl : h l = 0) (hr : h r = 0) :
    (∫ x in l..r, f x) = ∫ x in l..r, g x := by
  apply sub_eq_zero.mp
  rw [← intervalIntegral.integral_sub (hf.intervalIntegrable l r) (hg.intervalIntegrable l r)]
  exact (intervalIntegral.integral_eq_sub_of_hasDerivAt (f := h) (f' := fun x => f x - g x)
      (fun x _ => dh x) ((hf.sub hg).intervalIntegrable l r)).trans (by rw [hl, hr, sub_zero])

/-- (14) with the actual finite derivative discrepancy retained in the integral.
    The opposite pairs contribute the term with factor -(a-y). -/
theorem collision (a y l r : ℝ) (g g' g'' B B' : ℝ → ℝ)
    (dg : ∀ x, HasDerivAt g (g' x) x) (dg' : ∀ x, HasDerivAt g' (g'' x) x)
    (dB : ∀ x, HasDerivAt B (B' x) x) (cg'' : Continuous g'') (cB' : Continuous B')
    (hl : g' l = 0) (hr : g' r = 0) :
    (∫ x in l..r, (tilt a g g' g'' x - (a - y) * g' x) * B x) =
      ∫ x in l..r, g x * B x + (g' x / 2) * ((2 * y - x) * B x - B' x) := by
  have cg : Continuous g := continuous_iff_continuousAt.mpr fun x => (dg x).continuousAt
  have cg' : Continuous g' := continuous_iff_continuousAt.mpr fun x => (dg' x).continuousAt
  have cB : Continuous B := continuous_iff_continuousAt.mpr fun x => (dB x).continuousAt
  unfold tilt
  apply sameIntegral l r _ _ (fun x => g' x * B x * (1/2))
  · fun_prop
  · fun_prop
  · intro x
    convert ((dg' x).mul (dB x)).mul_const (1/2 : ℝ) using 1
    ring
  · simp [hl]
  · simp [hr]

/-- The limiting mass calculation for any smooth tail with the stated ODE.
    Both g and its first derivative vanish at the cutoff. -/
theorem objective (a l r : ℝ) (g g' g'' F F' : ℝ → ℝ)
    (dg : ∀ x, HasDerivAt g (g' x) x) (dg' : ∀ x, HasDerivAt g' (g'' x) x)
    (dF : ∀ x, HasDerivAt F (F' x) x)
    (dF' : ∀ x, HasDerivAt F' ((2 * a - x) * F' x) x)
    (cg'' : Continuous g'') (hl : g l = 0) (hr : g r = 0) (hl' : g' l = 0) (hr' : g' r = 0) :
    (∫ x in l..r, tilt a g g' g'' x * F x) =
      ∫ x in l..r, 3/2 * (g x * F x) := by
  have cg : Continuous g := continuous_iff_continuousAt.mpr fun x => (dg x).continuousAt
  have cg' : Continuous g' := continuous_iff_continuousAt.mpr fun x => (dg' x).continuousAt
  have cF : Continuous F := continuous_iff_continuousAt.mpr fun x => (dF x).continuousAt
  unfold tilt
  apply sameIntegral l r _ _ (fun x => a * (g x * F x) +
    (g' x * F x - g x * F' x - x * (g x * F x)) * (1/2))
  · fun_prop
  · fun_prop
  · intro x
    have p := (dg x).mul (dF x)
    have q := (((dg' x).mul (dF x)).sub ((dg x).mul (dF' x))).sub ((hasDerivAt_id' x).mul p)
    convert (p.const_mul a).add (q.mul_const (1/2 : ℝ)) using 1
    ring
  · simp [hl, hl']
  · simp [hr, hr']

/-- Scalar price after taking the ratio of two consecutive beta integrals. -/
theorem rowCharge (n m t : ℝ) (hn : n ≠ 1) (hm : m ≠ 1) :
    (n-1)/(m-1) * ((m-1)/(2*(n-1)) * t) = t/2 := by
  have hn' := sub_ne_zero.mpr hn
  have hm' := sub_ne_zero.mpr hm
  field_simp
  ring

#print axioms collision
#print axioms objective
#print axioms rowCharge

end SurplusCube
