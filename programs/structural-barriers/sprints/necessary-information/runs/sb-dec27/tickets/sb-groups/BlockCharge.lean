import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Finite inequalities for a noisy group. A posterior on errors is given.
    The selected disjoint family may be different at every error pattern. -/

namespace GroupLoss
open Finset Real

variable {α ι : Type} [Fintype α] [DecidableEq ι]

/-- For one change of error coordinates, its paid mass is controlled by
    the second moment about any center u. Use the mean for variance. -/
theorem charge (P d : α → ℝ) (u L : ℝ) (flip : Equiv.Perm α)
    (sel : α → Prop) [DecidablePred sel]
    (hp : ∀ e, 0 ≤ P e) (hl : 0 ≤ L)
    (ratio : ∀ e, P e * exp (-L) ≤ P (flip e))
    (change : ∀ e, sel e → 1 ≤ (d e - d (flip e))^2) :
    (∑ e, if sel e then P e * exp (-L) else 0) ≤ 4 * ∑ e, P e * (d e-u)^2 := by
  let f (e : α) := P e * (d e-u)^2
  have hf (e) : 0 ≤ f e := mul_nonneg (hp e) (sq_nonneg _)
  have point (e) : (if sel e then P e * exp (-L) else 0) ≤ 2*f e + 2*f (flip e) := by
    by_cases hs : sel e
    · rw [if_pos hs]
      let a := P e * exp (-L)
      have ha : 0 ≤ a := mul_nonneg (hp e) (exp_pos _).le
      have h₁ : a ≤ P e := mul_le_of_le_one_right (hp e)
        (exp_le_one_iff.mpr (neg_nonpos.mpr hl))
      have h₂ : a ≤ P (flip e) := ratio e
      have hgap : 1 ≤ 2*(d e-u)^2 + 2*(d (flip e)-u)^2 := by
        linarith only [change e hs, sq_nonneg (d e + d (flip e) - 2*u)]
      have ha' := mul_le_mul_of_nonneg_left hgap ha
      have h₃ := mul_le_mul_of_nonneg_right h₁ (sq_nonneg (d e-u))
      have h₄ := mul_le_mul_of_nonneg_right h₂ (sq_nonneg (d (flip e)-u))
      change a ≤ 2*(P e * (d e-u)^2) + 2*(P (flip e) * (d (flip e)-u)^2)
      linarith only [ha', h₃, h₄]
    · rw [if_neg hs]
      linarith only [hf e, hf (flip e)]
  refine le_trans (sum_le_sum (fun e _ => point e)) ?_
  rw [sum_add_distrib, ← mul_sum, ← mul_sum, Equiv.sum_comp flip f]
  change _ ≤ 4 * ∑ e, f e
  linarith

/-- Sum the changes before averaging over the transcript. -/
theorem familyCharge (P d : α → ℝ) (u : ℝ) (A : Finset (Finset ι))
    (F : α → Finset (Finset ι)) (L : Finset ι → ℝ) (flip : Finset ι → Equiv.Perm α)
    (hp : ∀ e, 0 ≤ P e) (hl : ∀ S ∈ A, 0 ≤ L S)
    (inside : ∀ e, F e ⊆ A)
    (ratio : ∀ S ∈ A, ∀ e, P e * exp (-L S) ≤ P (flip S e))
    (change : ∀ S ∈ A, ∀ e, S ∈ F e → 1 ≤ (d e - d (flip S e))^2) :
    (∑ e, P e * ∑ S ∈ F e, exp (-L S)) ≤
      A.card * (4 * ∑ e, P e * (d e-u)^2) := by
  have aux (e : α) : P e * ∑ S ∈ F e, exp (-L S) =
      ∑ S ∈ A, if S ∈ F e then P e * exp (-L S) else 0 := by
    rw [← sum_filter, mul_sum]
    have heq : A.filter (fun S => S ∈ F e) = F e := by
      ext S
      exact mem_filter.trans (and_iff_right_of_imp (fun h => inside e h))
    rw [heq]
  simp_rw [aux]
  rw [sum_comm]
  have step := sum_le_sum fun S hS => charge P d u (L S) (flip S) (fun e => S ∈ F e)
    hp (hl S hS) (ratio S hS) (change S hS)
  simpa only [sum_const, nsmul_eq_mul] using step

/-- The tangent inequality for a disjoint family. The same r is used for
    all histories and all errors, so the argument needs no conditional reweighting. -/
theorem packing [Fintype ι] (F : Finset (Finset ι)) (l : ι → ℝ) (r : ℝ)
    (disj : Set.PairwiseDisjoint (↑F : Set (Finset ι)) (fun S => S)) (hl : ∀ i, 0 ≤ l i) (hr : 0 < r) :
    F.card * (1 + log r) ≤
      r * (∑ S ∈ F, exp (-(∑ i ∈ S, l i))) + ∑ i, l i := by
  have htotal : (∑ S ∈ F, ∑ i ∈ S, l i) ≤ ∑ i, l i := by
    rw [← sum_biUnion (f := l) disj]
    exact sum_le_sum_of_subset_of_nonneg (subset_univ _) (fun i _ _ => hl i)
  have ht (S : Finset ι) :
      1 + log r ≤ r * exp (-(∑ i ∈ S, l i)) + ∑ i ∈ S, l i := by
    have h := Real.add_one_le_exp (log r + -(∑ i ∈ S, l i))
    rw [Real.exp_add, Real.exp_log hr] at h
    linarith only [h]
  have h := sum_le_sum fun S (_ : S ∈ F) => ht S
  rw [sum_const, nsmul_eq_mul, sum_add_distrib, ← mul_sum] at h
  exact le_trans h (add_le_add (le_refl _) htotal)

#print axioms charge
#print axioms familyCharge
#print axioms packing

end GroupLoss
