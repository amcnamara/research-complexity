import Mathlib.Algebra.BigOperators.Field
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
A finite construction of square lists for a contraction.
The lists at a product concatenate. The list at a weighted sum uses
one extra centered square per term, with total weight one.
-/

namespace JoinResidual
noncomputable section
open Finset
variable {I J K : Type} [Fintype I] [Fintype J] [Fintype K]

def energy (s : I → ℝ) : ℝ := ∑ i, (s i)^2

def times (x : ℝ) (a : I → ℝ) (b : J → ℝ) : I ⊕ J → ℝ :=
  Sum.elim a (fun j => x * b j)

/-- The second list carries the first scalar. No pairs of list entries. -/
theorem times_ok (x y : ℝ) (a : I → ℝ) (b : J → ℝ)
    (ha : energy a = 1 - x^2) (hb : energy b = 1 - y^2) :
    energy (times x a b) = 1 - (x*y)^2 := by
  unfold energy at *
  rw [Fintype.sum_sum_type]
  simp only [times, Sum.elim_inl, Sum.elim_inr, mul_pow, ← mul_sum, ha, hb]
  ring

def blend (w x : I → ℝ) (z : ℝ) (a : I → J → ℝ) : I × (Unit ⊕ J) → ℝ :=
  fun p => Real.sqrt (w p.1) *
    Sum.elim (fun _ => x p.1 - z) (a p.1) p.2

theorem blend_ok (w x : I → ℝ) (z : ℝ) (a : I → J → ℝ)
    (hw : ∀ i, 0 ≤ w i) (mass : ∑ i, w i = 1) (mean : ∑ i, w i * x i = z)
    (ha : ∀ i, energy (a i) = 1 - (x i)^2) :
    energy (blend w x z a) = 1 - z^2 := by
  have step (i : I) :
      (∑ j, (blend w x z a (i,j))^2) = (1+z^2)*w i - 2*z*(w i*x i) := by
    rw [Fintype.sum_sum_type]
    have h := ha i
    unfold energy at h
    simp only [blend, Sum.elim_inl, Sum.elim_inr, mul_pow, Real.sq_sqrt (hw i),
      ← mul_sum, h, Fintype.sum_unique]
    ring
  unfold energy
  rw [Fintype.sum_prod_type]
  simp_rw [step]
  rw [sum_sub_distrib, ← mul_sum, ← mul_sum, mass, mean]
  ring

/-- The active tuple can depend on the input, but the slot type stays fixed. -/
theorem overlay (a : I → J → ℝ) (i : I)
    (off : ∀ k, k ≠ i → ∀ j, a k j = 0) :
    energy (fun j => ∑ k, a k j) = energy (a i) := by
  congr 1
  funext j
  exact Fintype.sum_eq_single i (fun k hk => off k hk j)

/-- Restore the original row from its lower endpoint f and deviation z. -/
def recover (f d z : ℝ) (a : K → ℝ) : Unit ⊕ Unit ⊕ K → ℝ :=
  Sum.elim (fun _ => Real.sqrt (f * (1-d)))
    (Sum.elim (fun _ => Real.sqrt (f*d/2) * (1+z)) (fun k => Real.sqrt (f*d/2) * a k))

theorem recover_ok (f d z : ℝ) (a : K → ℝ) (hf : 0 ≤ f) (hd : 0 ≤ d) (hd' : d ≤ 1)
    (ha : energy a = 1 - z^2) :
    energy (recover f d z a) = f * (1+d*z) := by
  unfold energy at *
  rw [Fintype.sum_sum_type, Fintype.sum_sum_type]
  have h₁ := Real.sq_sqrt (mul_nonneg hf (sub_nonneg.mpr hd'))
  have h₂ := Real.sq_sqrt (div_nonneg (mul_nonneg hf hd) (show (0:ℝ) ≤ 2 by norm_num))
  simp only [Fintype.sum_unique, recover, Sum.elim_inl, Sum.elim_inr,
    mul_pow, h₁, h₂, ← mul_sum, ha]
  ring

/-- A positive reference value f is rounded down from s. The coefficients
of the nonconstant monomials have sum at most f*(1+d)-s. These give a
subprobability, completed with an observation zero. -/
theorem weights (f s d g : ℝ) (v t : I → ℝ)
    (hf : 0 < f) (hd : 0 < d) (hs : f ≤ s) (hv : ∀ i, 0 ≤ v i)
    (cap : s + ∑ i, v i ≤ f * (1+d)) (expr : s + ∑ i, v i * t i = g) :
    0 ≤ (s-f)/(f*d) ∧ (∀ i, 0 ≤ v i/(f*d)) ∧
    (s-f)/(f*d) + (∑ i, v i/(f*d)) ≤ 1 ∧
    f * (1 + d * ((s-f)/(f*d) + ∑ i, (v i/(f*d)) * t i)) = g := by
  have hp := mul_pos hf hd
  refine ⟨div_nonneg (sub_nonneg.mpr hs) hp.le, fun i => div_nonneg (hv i) hp.le, ?_, ?_⟩
  · rw [← sum_div, ← add_div, div_le_iff₀ hp]
    linarith only [cap]
  · simp_rw [div_mul_eq_mul_div]
    rw [← sum_div, ← add_div, mul_add, mul_one, ← mul_assoc, mul_div_cancel₀ _ hp.ne']
    linarith only [expr]

#print axioms weights
#print axioms times_ok
#print axioms blend_ok
#print axioms overlay
#print axioms recover_ok
end
end JoinResidual
