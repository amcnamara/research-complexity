import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Complex.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset
namespace LateCalibration

/-- The bit-noise operator after extracting the count phase.
The variable z is i times the sign at the output bit. -/
noncomputable def twisted (z : ℂ) (g : ℂ → ℂ) : ℂ := (3 * g z + z * g (-z)) / 4
noncomputable def high (z : ℂ) : ℂ := (1 - 3*z)/10
noncomputable def low (z : ℂ) : ℂ := (9 + 3*z)/10

theorem split (z : ℂ) (hz : z^2 = -1) :
    low z + high z = 1 ∧ twisted z high = -z/5 ∧
    twisted z low = 3/4 + 9*z/20 := by
  unfold twisted low high
  refine ⟨by ring, ?_, ?_⟩
  · calc
      _ = -z/5 + 3*(z^2+1)/40 := by ring
      _ = _ := by rw [hz]; ring
  · calc
      _ = 3/4 + 9*z/20 - 3*(z^2+1)/40 := by ring
      _ = _ := by rw [hz]; ring

/-- A high site outside a proposed Fourier mask forces the
coefficient sum to cancel by pairing with its bit flip. -/
theorem cancel {X : Type*} (words : Finset X) (flip : X ≃ X) (g : X → ℂ)
    (hf : ∀ x, flip x ∈ words ↔ x ∈ words)
    (hg : ∀ x ∈ words, g (flip x) = -g x) :
    ∑ x ∈ words, g x = 0 := by
  have h : ∑ x ∈ words, g x = -(∑ x ∈ words, g x) := by
    calc
      _ = ∑ x ∈ words, g (flip x) :=
        (sum_equiv flip (fun i => (hf i).symm) (fun _ _ => rfl)).symm
      _ = _ := by rw [← sum_neg_distrib]; exact sum_congr rfl hg
  have hh := congrArg (fun v : ℂ => v + ∑ x ∈ words, g x) h
  simp only [neg_add_cancel, ← two_mul] at hh
  exact (mul_eq_zero.mp hh).resolve_left (by norm_num)

/-- The one-step comparison weights the local discrepancy by
the reference history mass q, not the true history mass p. -/
theorem pathStep {O : Type*} (out : Finset O) (p q : ℝ)
    (u v : O → ℝ) (hq : 0 ≤ q)
    (hu : ∀ a ∈ out, 0 ≤ u a) (h : ∑ a ∈ out, u a = 1) :
    ∑ a ∈ out, |p*u a - q*v a| ≤
    |p-q| + q * ∑ a ∈ out, |u a - v a| := by
  calc
    _ ≤ ∑ a ∈ out, (|p-q| * u a + q*|u a-v a|) := by
      refine sum_le_sum (fun a ha => ?_)
      rw [show p*u a - q*v a = (p-q)*u a + q*(u a-v a) by ring]
      simpa only [abs_mul, abs_of_nonneg hq, abs_of_nonneg (hu a ha)] using
        abs_add_le ((p-q)*u a) (q*(u a-v a))
    _ = _ := by rw [sum_add_distrib, ← mul_sum, ← mul_sum, h, mul_one]

open scoped ComplexConjugate

/-- Under bit complementation the marked modulation conjugates,
and the count phase conjugates with multiplier i^n. -/
theorem rotate (ω a ψ P : ℂ) (h : ω*a = -conj ω) :
    (ω*(a*conj ψ)*conj P).re = -(ω*ψ*P).re := by
  have e : ω*(a*conj ψ)*conj P = -conj (ω*ψ*P) := by
    rw [← mul_assoc ω a, h, map_mul, map_mul]
    ring
  rw [e, Complex.neg_re, Complex.conj_re]

/-- Signed moment test on the two clean count distributions. -/
theorem margin (correlation error : ℝ) (h : 1/2-error ≤ correlation)
    (he : error ≤ 1/8) : (1:ℝ)/4 < (3/4) * correlation := by
  linarith

#print axioms split
#print axioms cancel
#print axioms pathStep
#print axioms rotate
#print axioms margin
end LateCalibration
