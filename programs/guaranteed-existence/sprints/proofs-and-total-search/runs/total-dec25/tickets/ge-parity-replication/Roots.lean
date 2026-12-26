import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.GroupTheory.Perm.Basic
import Mathlib.Data.Fintype.Perm

/- Reindex the full permutation sum, including the parent and every
   exterior edge. Self-comparisons in the product are assigned one
   in the tournament application. The symmetry holds for arbitrary x. -/
namespace TournamentRoots
open Equiv Finset

variable {V : Type*} [DecidableEq V] [Fintype V]

noncomputable def term (x : V → V → ℝ) (D : Finset V)
    (R : Finset (V × V)) (parents : Finset V) (j : V) (σ : Perm V) : ℝ :=
  (∏ e ∈ R, x (σ e.1) (σ e.2)) *
  (∏ i ∈ parents, x (σ i) (σ j)) *
  ∏ v ∈ D, x (σ j) (σ v)

/-- Root exchange does not assume matching averages as a premise. -/
theorem exchange (x : V → V → ℝ) (D : Finset V) (R : Finset (V × V))
    (parents : Finset V) (ext : ∀ e ∈ R, e.1 ∉ D ∧ e.2 ∉ D)
    (par : ∀ i ∈ parents, i ∉ D) {j b : V} (hj : j ∈ D) (hb : b ∈ D) :
    (∑ σ, term x D R parents j σ) = ∑ σ, term x D R parents b σ := by
  rw [← Equiv.sum_comp (Equiv.mulRight (swap j b)) (term x D R parents j)]
  refine sum_congr rfl fun σ _ => ?_
  change term x D R parents j (σ * swap j b) = _
  have fixed : ∀ v ∉ D, (σ * swap j b) v = σ v := by
    intro v hv
    rw [Perm.mul_apply, swap_apply_of_ne_of_ne]
    · intro h
      exact hv (h.symm ▸ hj)
    · intro h
      exact hv (h.symm ▸ hb)
  have root : (σ * swap j b) j = σ b := by rw [Perm.mul_apply, swap_apply_left]
  unfold term
  rw [root]
  congr 1
  · congr 1
    · refine prod_congr rfl fun e he => ?_
      rw [fixed _ (ext e he).1, fixed _ (ext e he).2]
    · refine prod_congr rfl fun i hi => ?_
      rw [fixed i (par i hi)]
  · refine prod_equiv (swap j b) ?_ (fun v _ => by rw [Perm.mul_apply])
    intro v
    by_cases ha : v = j
    · subst v
      simp [hj, hb]
    by_cases hc : v = b
    · subst v
      simp [hj, hb]
    rw [swap_apply_of_ne_of_ne ha hc]

theorem collect (x : V → V → ℝ) (D : Finset V) (R : Finset (V × V))
    (parents : Finset V) (ext : ∀ e ∈ R, e.1 ∉ D ∧ e.2 ∉ D)
    (par : ∀ i ∈ parents, i ∉ D) {j : V} (hj : j ∈ D) :
    (D.card : ℝ) * (∑ σ, term x D R parents j σ) =
      ∑ σ, ∑ b ∈ D, term x D R parents b σ := by
  calc
    _ = ∑ _b ∈ D, ∑ σ, term x D R parents j σ := by simp
    _ = ∑ b ∈ D, ∑ σ, term x D R parents b σ :=
      sum_congr rfl fun _ hb => exchange x D R parents ext par hj hb
    _ = _ := sum_comm

#print axioms exchange
#print axioms collect
end TournamentRoots
