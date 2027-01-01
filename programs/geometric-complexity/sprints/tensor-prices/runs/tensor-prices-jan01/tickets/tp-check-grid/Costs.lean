import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace GridCost
open Finset

variable {I : Type*} [Fintype I]

/-- Each coordinate q already includes its signed bit weight.
    Just two upper bounds per bit give the right maximum score. -/
theorem caps (u l h q : I → ℝ) (bit : ∀ i, u i = 0 ∨ u i = 1)
    (bounds : ∀ i, l i ≤ q i ∧ q i ≤ h i) :
    (∀ i, u i*q i ≤ h i*u i ∧ u i*q i ≤ q i-l i*(1-u i)) ∧
    ∀ z : I → ℝ, (∀ i, z i ≤ h i*u i ∧ z i ≤ q i-l i*(1-u i)) →
      ∑ i, z i ≤ ∑ i, u i*q i := by
  constructor
  · intro i
    rcases bit i with e|e <;> rw [e] <;> constructor <;>
      linarith [(bounds i).1, (bounds i).2]
  · intro z feasible
    apply sum_le_sum
    intro i _
    obtain ⟨a,b⟩ := feasible i
    rcases bit i with e|e <;> rw [e] at a b ⊢ <;> linarith

noncomputable def score (s b z : I → ℝ) := ∑ i, (2*b i - s i)*z i
noncomputable def gap (s b z : I → ℝ) := (∑ i, b i) - score s b z

/-- Different scales are allowed, including for the trailing bits. -/
theorem weighted (s b u z : I → ℝ) (pos : ∀ i, 0 < s i)
    (bits : ∀ i, u i = 0 ∨ u i = 1) (raw : ∀ i, b i = s i*u i)
    (box : ∀ i, 0 ≤ z i ∧ z i ≤ 1) :
    0 ≤ gap s b z ∧ (gap s b z = 0 ↔ z = u) := by
  have localCost (i : I) : 0 ≤ b i - (2*b i-s i)*z i ∧
      (b i - (2*b i-s i)*z i = 0 ↔ z i = u i) := by
    rw [raw i]
    rcases bits i with e | e
    · rw [e]
      have hx := (box i).1
      simp [mul_nonneg (pos i).le hx, (pos i).ne']
    · rw [e]
      have eq : s i * 1 - (2*(s i*1)-s i)*z i = s i*(1-z i) := by ring
      rw [eq, mul_eq_zero]
      exact ⟨mul_nonneg (pos i).le (sub_nonneg.mpr (box i).2),
        by rw [or_iff_right (pos i).ne', sub_eq_zero, eq_comm]⟩
  unfold gap score
  rw [← sum_sub_distrib]
  refine ⟨sum_nonneg (fun i _ => (localCost i).1), ?_⟩
  rw [sum_eq_zero_iff_of_nonneg (fun i _ => (localCost i).1)]
  simp only [mem_univ, forall_true_left, funext_iff, fun i => (localCost i).2]

theorem zeroTest (P : Set (I → ℝ)) (s b u z : I → ℝ) (pos : ∀ i, 0 < s i)
    (bits : ∀ i, u i = 0 ∨ u i = 1) (raw : ∀ i, b i = s i*u i)
    (cube : ∀ x ∈ P, ∀ i, 0 ≤ x i ∧ x i ≤ 1)
    (hz : z ∈ P) (best : ∀ x ∈ P, score s b x ≤ score s b z) :
    0 ≤ gap s b z ∧ (gap s b z = 0 ↔ u ∈ P) := by
  obtain ⟨nn,eq⟩ := weighted s b u z pos bits raw (cube _ hz)
  refine ⟨nn,fun h => (eq.mp h) ▸ hz,fun hu => ?_⟩
  have hu0 := (weighted s b u u pos bits raw (cube _ hu)).2.mpr rfl
  unfold gap at *
  linarith [best u hu]

/-- On finitely many generators a vanishing denominator is harmless
    exactly when the numerator there does not require a payment. -/
theorem absorb (d a : I → ℝ) (nn : ∀ i, 0 ≤ d i)
    (safe : ∀ i, d i = 0 → a i ≤ 0) :
    ∃ L : ℝ, 1 ≤ L ∧ ∀ i, a i ≤ L*d i := by
  let t (i : I) := max 0 (a i / d i)
  have tn (i : I) : 0 ≤ t i := le_max_left _ _
  refine ⟨1 + ∑ i, t i, le_add_of_nonneg_right (sum_nonneg fun i _ => tn i), ?_⟩
  intro i
  rcases (nn i).eq_or_lt with hz|hp
  · rw [← hz, mul_zero]
    exact safe i hz.symm
  · apply (div_le_iff₀ hp).mp
    have h := single_le_sum (s := univ) (f := t) (fun j _ => tn j) (mem_univ i)
    exact (le_max_right 0 (a i / d i)).trans (h.trans (le_add_of_nonneg_left zero_le_one))

#print axioms caps
#print axioms zeroTest
#print axioms absorb
end GridCost
