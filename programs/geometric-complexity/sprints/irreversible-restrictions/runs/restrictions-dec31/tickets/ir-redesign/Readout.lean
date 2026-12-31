import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Module.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.ByContra
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith

namespace IrRedesign
open Finset

/-- Work in the quotient by the retained core. Surjectivity of restriction
of the relations to D supplies all replacements using only kept readings. -/
theorem recoverAll {I V : Type*} [Fintype I] [DecidableEq I]
    [AddCommGroup V] [Module ℝ V] (read : I → V) (D : Finset I)
    (onto : ∀ b : I → ℝ, ∃ a : I → ℝ, (∑ i, a i • read i) = 0 ∧
      ∀ i ∈ D, a i = b i) :
    ∀ j ∈ D, ∃ c : I → ℝ, read j = ∑ i ∈ Dᶜ, c i • read i := by
  intro j hj
  obtain ⟨a, rel, drop⟩ := onto (fun i => if i = j then 1 else 0)
  refine ⟨fun i => -a i, ?_⟩
  have main : (∑ i ∈ D, a i • read i) = read j := by
    calc
      _ = ∑ i ∈ D, (if i = j then (1 : ℝ) else 0) • read i := by
        apply sum_congr rfl
        intro i hi
        rw [drop i hi]
      _ = read j := by simp [ite_smul, hj]
  rw [← sum_add_sum_compl D, main] at rel
  simp only [neg_smul, sum_neg_distrib]
  exact eq_neg_of_add_eq_zero_left rel

/-- Only one supported choice is used. The inclusion probabilities refer
to complete sets of consumers, so no independence of users is assumed. -/
theorem oneChoice {B G : Type*} [Fintype B] [Fintype G]
    (p : B → ℝ) (nonneg : ∀ b, 0 ≤ p b) (mass : ∑ b, p b = 1)
    (saved : G → B → ℝ) (inc : G → ℝ)
    (inclusion : ∀ g, inc g = ∑ b, p b * saved g b) :
    ∃ b, 0 < p b ∧ (∑ g, inc g) ≤ ∑ g, saved g b := by
  classical
  have mean : (∑ b, p b * (∑ g, saved g b)) = ∑ g, inc g := by
    simp_rw [mul_sum]
    rw [sum_comm]
    exact sum_congr rfl (fun i _ => (inclusion i).symm)
  have pos : ∃ b, 0 < p b := by
    by_contra! h
    have z := sum_eq_zero (s := univ) (fun b _ => le_antisymm (h b) (nonneg b))
    linarith
  obtain ⟨i, hi⟩ := pos
  by_contra! bad
  have less : (∑ b, p b * (∑ g, saved g b)) < ∑ b, p b * (∑ g, inc g) := by
    apply sum_lt_sum
    · intro b _
      rcases (nonneg b).eq_or_lt with hb | hb
      · simp [← hb]
      exact (mul_lt_mul_of_pos_left (bad b hb) hb).le
    · exact ⟨i, mem_univ i, mul_lt_mul_of_pos_left (bad i hi) hi⟩
  rw [mean, ← sum_mul, mass, one_mul] at less
  exact lt_irrefl _ less

#print axioms recoverAll
#print axioms oneChoice
end IrRedesign
