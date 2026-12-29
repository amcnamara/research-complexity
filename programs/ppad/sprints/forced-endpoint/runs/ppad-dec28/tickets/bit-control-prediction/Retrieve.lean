import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! Structural steps for the recursive identification argument. -/
namespace ControlRetrieve
open Finset
open scoped Classical
noncomputable section

variable {I J Z H R : Type} [Fintype I]

/-- A directed conflict graph of bounded outdegree has a vertex with
bounded total incidence, in every induced graph. Use incidences with
multiplicity, so counting a mutual pair twice is harmless. -/
theorem low [Nonempty I] (a : I → I → ℝ) (b : ℝ)
    (out : ∀ i, ∑ j, a i j ≤ b) :
    ∃ i, ∑ j, (a i j + a j i) ≤ 2*b := by
  by_contra! high
  have t : ∑ _i : I, 2*b < ∑ i, ∑ j, (a i j + a j i) :=
    sum_lt_sum_of_nonempty univ_nonempty fun i _ => high i
  have e : ∑ i, ∑ j, a i j ≤ ∑ _i : I, b := sum_le_sum fun i _ => out i
  have p : ∑ i, ∑ j, a j i = ∑ i, ∑ j, a i j := sum_comm
  simp_rw [sum_add_distrib] at t
  rw [p, ← mul_sum] at t
  linarith

omit [Fintype I] in
/-- Every surviving top-degree term meets the chosen set, so fixing it
decreases the degree even for pairwise differences. -/
theorem drop (v h : Finset J) (n : ℕ) (top : v.card ≤ n+1)
    (hit : v.card = n+1 → ∃ j, j ∈ v ∧ j ∈ h) :
    (v.filter (fun j => j ∉ h)).card ≤ n := by
  by_cases eq : v.card = n+1
  · obtain ⟨j, a, b⟩ := hit eq
    have sub : v.filter (fun j => j ∉ h) ⊂ v := by
      refine ⟨filter_subset _ _, fun k => ?_⟩
      exact (mem_filter.mp (k a)).2 b
    have := card_lt_card sub
    omega
  · have := card_filter_le v (fun j => j ∉ h)
    omega

omit [Fintype I] in
/-- A family of tested assignments that can replace the relevant fixed
pins while leaving all other free pins alone distinguishes the candidates. -/
theorem recover (f g : Z → R) (put : H → Z → Z)
    (can : ∀ z, ∃ h, f (put h z) = f z ∧ g (put h z) = g z)
    (agree : ∀ h z, f (put h z) = g (put h z)) :
    f = g := by
  funext z
  obtain ⟨h,a,b⟩ := can z
  rw [← a, ← b, agree]

omit [Fintype I] in
/-- The same transcript register can be uncomputed once the work and
the inverse work leave its argument register unchanged. -/
theorem undo (f : J → H → H) (invol : ∀ x y, f x (f x y) = y)
    (arg : J) (a b : H) (same : b = f arg a) :
    f arg b = a := by rw [same, invol]

theorem layerCost (m : ℕ) (n : ℕ → ℕ)
    (base : n 0 ≤ 3) (step : ∀ i, n (i+1) ≤ 2*m*n i + 3) (j : ℕ) :
    n j + 1 ≤ 4*(2*m+4)^j := by
  induction j with
  | zero => simp; omega
  | succ k ih =>
    rw [pow_succ, ← Nat.mul_assoc]
    have q := Nat.mul_le_mul_right (2*m+4) ih
    have h := step k
    nlinarith

#print axioms low
#print axioms drop
#print axioms recover
#print axioms undo
#print axioms layerCost
end
end ControlRetrieve
