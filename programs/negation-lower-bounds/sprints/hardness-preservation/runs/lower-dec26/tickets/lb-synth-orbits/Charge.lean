import Mathlib.Topology.MetricSpace.Pseudo.Defs
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

namespace PairCharge
open Finset

/-- A pair hitting the chosen term and lying in a set of missing
pairs must be the distinguished collision inside the plant. -/
theorem critical {E : Type} (P M D U : E → Prop) (e : E)
    (unique : ∀ z, P z → M z → z = e)
    (sub : ∀ z, D z → M z)
    (fires : ∀ z, U z → P z)
    (hit : ∃ z, U z ∧ D z) : D e := by
  obtain ⟨z,h,k⟩ := hit
  exact unique z (fires z h) (sub z k) ▸ k

/-- Branches need not partition the extensions. Each union bound
multiplies the current mass bound by at most rho. -/
inductive Tree (ρ : ℝ) : ℕ → ℝ → ℝ → Prop
  | stop {p a : ℝ} (small : a ≤ p) : Tree ρ 0 p a
  | step {n : ℕ} {p a : ℝ} {J : Type} (t : Finset J) (u b : J → ℝ)
      (cover : a ≤ ∑ i ∈ t, b i) (budget : ∑ i ∈ t, u i ≤ ρ*p)
      (next : ∀ i ∈ t, Tree ρ n (u i) (b i)) : Tree ρ (n+1) p a

theorem paths {ρ p a : ℝ} {n : ℕ} (pos : 0 ≤ ρ) (tr : Tree ρ n p a) :
    a ≤ ρ^n*p := by
  induction tr with
  | stop h => simpa using h
  | @step n p a J t u b cover budget _ ih =>
    have aux := cover.trans (sum_le_sum ih)
    rw [← mul_sum] at aux
    rw [pow_succ,mul_assoc]
    exact aux.trans (mul_le_mul_of_nonneg_left budget (pow_nonneg pos _))

/-- A small negative failure rate b compared to the plant failure
rate a pays for the entire mismatch, with additive cap error η. -/
theorem saturated {a b μ C η : ℝ} (nb : 0 ≤ b) (covered : μ ≤ b)
    (C1 : C ≤ 1) (tiny : 2*b ≤ C*a + 2*η) :
    μ ≤ C*(a-b) + 2*η := by
  linarith [mul_le_mul_of_nonneg_right C1 nb]

/-- Sum the mismatch bounds over all output bits. -/
theorem total {I : Type} [Fintype I] (p q μ : I → ℝ) (C e : ℝ)
    (need : 1-e ≤ ∑ i, μ i)
    (each : ∀ i, μ i ≤ C*(q i - p i) + e / Fintype.card I)
    (nonempty : 0 < (Fintype.card I : ℝ)) :
    1-2*e ≤ C*((∑ i, q i) - ∑ i, p i) := by
  have h := need.trans (sum_le_sum (s := univ) (fun i _ => each i))
  rw [sum_add_distrib,← mul_sum,sum_sub_distrib,sum_const,card_univ,nsmul_eq_mul,
    mul_div_cancel₀ _ nonempty.ne'] at h
  linarith

#print axioms critical
#print axioms paths
#print axioms saturated
#print axioms total
end PairCharge
