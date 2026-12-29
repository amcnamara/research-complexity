import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.Chebyshev
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Estimates for width.md. All spaces here are finite. Only orthogonality
through the chosen degree is needed, not a complete basis. -/
namespace Fillings
open Finset
open scoped Classical
noncomputable section

variable {X R J : Type} [Fintype X] [Fintype R] [Fintype J]

def synth (v : R → X → ℝ) (a : R → ℝ) (x : X) : ℝ := ∑ r, a r * v r x

def ortho (p : X → ℝ) (v : R → X → ℝ) : Prop :=
  ∀ r s, (∑ x, p x * v r x * v s x) = if r = s then 1 else 0

theorem expand (p f : X → ℝ) (v : R → X → ℝ) (a : R → ℝ) :
    (∑ x, p x * f x * synth v a x) = ∑ r, a r * ∑ x, p x * f x * v r x := by
  unfold synth
  simp_rw [mul_sum]
  rw [sum_comm]
  exact sum_congr rfl fun _ _ => sum_congr rfl fun _ _ => by ring

theorem energy (p : X → ℝ) (v : R → X → ℝ) (a : R → ℝ) (orth : ortho p v) :
    (∑ x, p x * synth v a x ^ 2) = ∑ r, a r ^ 2 := by
  have lin (r : R) : (∑ x, p x * synth v a x * v r x) = a r := by
    have h := expand p (v r) v a
    simp_rw [orth r] at h
    simp only [mul_ite, mul_one, mul_zero, sum_ite_eq, mem_univ, if_true] at h
    exact (sum_congr rfl fun _ _ => by ring).trans h
  simp_rw [sq, ← mul_assoc]
  rw [expand]
  simp_rw [lin]

theorem bessel (p f : X → ℝ) (v : R → X → ℝ) (pos : ∀ x, 0 ≤ p x)
    (orth : ortho p v) :
    (∑ r, (∑ x, p x * f x * v r x) ^ 2) ≤ ∑ x, p x * f x ^ 2 := by
  let a (r : R) := ∑ x, p x * f x * v r x
  have cross : (∑ x, p x * f x * synth v a x) = ∑ r, a r ^ 2 := by
    rw [expand]
    exact sum_congr rfl fun r _ => (sq (a r)).symm
  have H : (∑ x, 2 * (p x * f x * synth v a x)) ≤
      ∑ x, (p x * f x ^ 2 + p x * synth v a x ^ 2) := by
    refine sum_le_sum fun x _ => ?_
    nlinarith only [mul_nonneg (pos x) (sq_nonneg (f x - synth v a x))]
  rw [← mul_sum, sum_add_distrib, energy p v a orth, cross] at H
  change (∑ r, a r ^ 2) ≤ _
  linarith

/-- The chosen set of indices may use the whole input. -/
theorem selected (p : X → ℝ) (W : J → X → ℝ) (take : X → Finset J)
    (cap : ℕ) (u : ℝ) (pos : ∀ x, 0 ≤ p x) (norm : ∑ x, p x = 1)
    (size : ∀ x, (take x).card ≤ cap) (hu : 0 ≤ u)
    (bound : (cap : ℝ) * (∑ i, ∑ x, p x * W i x ^ 2) ≤ u ^ 2) :
    (∑ x, p x * |∑ i ∈ take x, W i x|) ≤ u := by
  let A (x : X) := ∑ i ∈ take x, W i x
  have pt (x : X) : A x ^ 2 ≤ (cap : ℝ) * ∑ i, W i x ^ 2 := by
    refine sq_sum_le_card_mul_sum_sq.trans ?_
    exact mul_le_mul (Nat.cast_le.mpr (size x))
      (sum_le_sum_of_subset_of_nonneg (subset_univ _) (fun _ _ _ => sq_nonneg _))
      (sum_nonneg fun _ _ => sq_nonneg _) (Nat.cast_nonneg _)
  have av : (∑ x, p x * A x ^ 2) ≤ u ^ 2 := by
    refine le_trans ?_ bound
    rw [sum_comm, mul_sum]
    refine sum_le_sum fun x _ => ?_
    rw [← mul_sum, mul_left_comm]
    exact mul_le_mul_of_nonneg_left (pt x) (pos x)
  have cs := sum_sq_le_sum_mul_sum_of_sq_eq_mul (univ : Finset X)
    (r := fun x => p x * |A x|) (f := p) (g := fun x => p x * A x ^ 2)
    (fun x _ => pos x) (fun x _ => mul_nonneg (pos x) (sq_nonneg _))
    (fun x _ => by rw [mul_pow, sq_abs]; ring)
  rw [norm, one_mul] at cs
  change (∑ x, p x * |A x|) ≤ u
  nlinarith only [cs.trans av, hu]

/-- Passing from the error on covered words to a probability bound. -/
theorem transfer (p P : X → ℝ) (A : Finset X) (b u : ℝ)
    (pos : ∀ x, 0 ≤ p x) (norm : ∑ x, p x = 1)
    (mean : ∑ x, p x * P x = b) (second : ∑ x, p x * P x ^ 2 ≤ b)
    (err : (∑ x ∈ A, p x * |P x|) ≤ u) :
    (∑ x ∈ A, p x) ≤ 1 - b + 2*u := by
  let h (x : X) := 2 * (p x * P x) - p x * P x ^ 2
  have f : (∑ x ∈ A, h x) ≤ 2*u := by
    refine le_trans ?_ (mul_le_mul_of_nonneg_left err (by norm_num : (0 : ℝ) ≤ 2))
    rw [mul_sum]
    refine sum_le_sum fun x _ => ?_
    unfold h
    linarith only [mul_le_mul_of_nonneg_left (le_abs_self (P x)) (pos x),
      mul_nonneg (pos x) (sq_nonneg (P x))]
  have g : (∑ x ∈ Aᶜ, h x) ≤ ∑ x ∈ Aᶜ, p x := by
    refine sum_le_sum fun x _ => ?_
    unfold h
    nlinarith only [mul_nonneg (pos x) (sq_nonneg (1 - P x))]
  have hg := add_le_add f g
  rw [sum_add_sum_compl] at hg
  have hh : ∑ x, h x = 2*b - ∑ x, p x * P x ^ 2 := by
    unfold h
    rw [sum_sub_distrib, ← mul_sum, mean]
  rw [hh] at hg
  linarith only [hg, second, (sum_add_sum_compl A p).trans norm]

#print axioms expand
#print axioms energy
#print axioms bessel
#print axioms selected
#print axioms transfer
end
end Fillings
