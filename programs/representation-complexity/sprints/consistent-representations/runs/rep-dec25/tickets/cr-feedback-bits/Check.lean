import Mathlib.MeasureTheory.Measure.Haar.NormedSpace

/-!
Finite identities for the group, message and angle arguments. None of these
statements formalizes the posterior estimates or the full experiment.
-/

namespace Feedback
open Finset

/-- The quadratic interaction vanishes on the diagonal of coincident labels
when two disjoint groups are sampled. This is the remaining off-diagonal sum. -/
theorem disjointMass {α : Type*} [DecidableEq α] (s : Finset α) (p : α → ℝ) :
    (∑ i ∈ s, p i * ∑ j ∈ s.erase i, p j) =
      (∑ i ∈ s, p i)^2 - ∑ i ∈ s, p i ^ 2 := by
  rw [sq, sum_mul, ← sum_sub_distrib]
  apply sum_congr rfl
  intro i hi
  have h := sum_erase_add _ p hi
  conv_rhs => lhs; rhs; rw [← h]
  ring

/-- A draw between adjacent integers has the target mean. Its excess second
moment is exactly the Bernoulli variance of the fractional part. -/
theorem rounded (k r : ℝ) :
    (1-r)*k + r*(k+1) = k+r ∧
    (1-r)*k^2 + r*(k+1)^2 = (k+r)^2 + r*(1-r) := by
  constructor <;> ring

/-- Hessian identity for distinct coordinates at a third anchor.
Here d_j-d_l = c*d_jl and d_ij-d_il = c*d_ijl by factor deletion. -/
theorem anchor (di dj dl dij dil djl dijl c : ℝ)
    (h : dj - dl = c*djl) (g : dij - dil = c*dijl) :
    (di*dj-dij) - (di*dl-dil) = c*(di*djl-dijl) := by
  linear_combination di*h - g

/-- One row of the trigonometric stack is an eigenvector under the sum
of the separate column second derivatives tested against the residual. -/
theorem frequency {α : Type*} [Fintype α] (y a : α → ℝ) (j : ℝ) :
    (∑ i, y i * ((-(j^2) * a i) * (∑ k, a k * y k))) =
       -(j^2) * (∑ k, a k * y k)^2 := by
  conv_rhs => rw [sq (∑ k, a k * y k), ← mul_assoc, mul_sum]
  apply sum_congr rfl
  intro i _
  ring

/-- The derivative of the centered transport cancels the prior drift
in the posterior divergence computation of (9). -/
theorem drift (Q H u b l : ℝ) :
    Q*(-b*H-l)*l + b*(H-u)*l =
      -Q*l^2 + b*((1-Q)*H-u)*l := by
  ring

#print axioms disjointMass
#print axioms rounded
#print axioms anchor
#print axioms frequency
#print axioms drift
end Feedback
