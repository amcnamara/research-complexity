import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Zero payments let a fixed column support charge one factor coordinate
only a bounded amount across all selectors. A row can choose its activity
after seeing the entire tuple and all realizable edge weights. -/
namespace VisibleRank.Reuse
noncomputable section
open Real Finset
open scoped Classical

variable {I L A : Type*} [Fintype I] [DecidableEq I] [Fintype L] [Fintype A]

/-- At a zero of a nonnegative factorization, every term vanishes. -/
theorem zeroTerm (f g : L → ℝ) (nf : ∀ l, 0 ≤ f l) (ng : ∀ l, 0 ≤ g l)
    (zero : ∑ l, f l * g l = 0) (l : L) (pos : 0 < g l) : f l = 0 := by
  have le := single_le_sum (s := univ) (fun j _ => mul_nonneg (nf j) (ng j)) (mem_univ l)
  rw [zero] at le
  exact le_antisymm (le_of_mul_le_mul_right (by simpa using le : f l * g l ≤ 0 * g l) pos) (nf l)

/-- The unweighted query mass is twice the hit probability summed
over selectors. This bound includes zero-mass and repeated-symbol cases. -/
theorem perRow (p : I → A → ℝ) (nn : ∀ i x, 0 ≤ p i x)
    (prob : ∀ i, ∑ x, p i x = 1) (hit : I → A → Prop) (u : I → ℝ)
    (nu : ∀ i, 0 ≤ u i)
    (mass : ∀ i, (∑ a, if hit i a then p i a else 0) = u i/2)
    (active : (I → A) → ℝ) (cap : ∀ x, active x ≤ 1)
    (off : ∀ x i, hit i (x i) → active x = 0) :
    (∑ x : I → A, (∏ i, p i (x i)) * (active x * ∑ i, u i)) ≤ 2 := by
  let safe (i) (a) := if hit i a then (0:ℝ) else p i a
  have ns (i) (a) : 0 ≤ safe i a := by
    unfold safe
    split
    · exact le_rfl
    · exact nn _ _
  have one (i : I) : (∑ a, safe i a) ≤ exp (-(u i/2)) := by
    have e : (∑ a, safe i a) + (∑ a, if hit i a then p i a else 0) = 1 := by
      rw [← sum_add_distrib, ← prob i]
      apply sum_congr rfl
      intro a _
      unfold safe
      split <;> simp
    rw [mass] at e
    linarith only [e, add_one_le_exp (-(u i/2))]
  have upper := prod_le_prod (s := univ)
    (fun i _ => sum_nonneg fun a _ => ns i a) (fun i _ => one i)
  rw [Fintype.prod_sum, ← exp_sum, sum_neg_distrib] at upper
  simp only [div_eq_mul_inv, ← sum_mul] at upper
  have each (x : I → A) : (∏ i, p i (x i)) * active x ≤ ∏ i, safe i (x i) := by
    by_cases h : ∃ i, hit i (x i)
    · obtain ⟨i, hi⟩ := h
      rw [off x i hi, mul_zero]
      exact prod_nonneg fun j _ => ns j _
    · push_neg at h
      simp only [safe, if_neg (h _)]
      exact mul_le_of_le_one_right (prod_nonneg fun i _ => nn i _) (cap x)
  let U := ∑ i, u i
  have pos : 0 ≤ U := sum_nonneg fun i _ => nu i
  have aux : exp (-(U/2)) * U ≤ 2 := by
    rw [exp_neg, mul_comm, mul_inv_le_iff₀ (exp_pos _)]
    linarith only [add_one_le_exp (U/2)]
  simp only [← mul_assoc, ← sum_mul]
  refine (mul_le_mul_of_nonneg_right (sum_le_sum (s := univ) fun x _ => each x) pos).trans ?_
  exact (mul_le_mul_of_nonneg_right upper pos).trans aux

/-- `demand` is the sum of required term counts, averaged in the left
query only. `budget` bounds how many columns one active row can serve
within a selector. The conclusion charges each row exactly once. -/
theorem aggregate (p : I → A → ℝ) (nn : ∀ i x, 0 ≤ p i x)
    (prob : ∀ i, ∑ x, p i x = 1) (hit : L → I → A → Prop) (u : L → I → ℝ)
    (nu : ∀ l i, 0 ≤ u l i)
    (mass : ∀ l i, (∑ a, if hit l i a then p i a else 0) = u l i/2)
    (active : L → (I → A) → ℝ) (cap : ∀ l x, active l x ≤ 1)
    (off : ∀ l x i, hit l i (x i) → active l x = 0)
    (demand : (I → A) → ℝ) (budget : ℝ) (nb : 0 ≤ budget)
    (supply : ∀ x, demand x ≤ budget * ∑ l, active l x * ∑ i, u l i) :
    (∑ x : I → A, (∏ i, p i (x i)) * demand x) ≤ budget * (Fintype.card L * (2:ℝ)) := by
  let w (x : I → A) := ∏ i, p i (x i)
  calc
    _ ≤ ∑ x, w x * (budget * ∑ l, active l x * ∑ i, u l i) :=
      sum_le_sum fun x _ => mul_le_mul_of_nonneg_left (supply x)
        (prod_nonneg fun i _ => nn i _)
    _ = budget * ∑ l, ∑ x, w x * (active l x * ∑ i, u l i) := by
      simp only [mul_sum]
      rw [sum_comm]
      exact sum_congr rfl fun l _ => sum_congr rfl fun x _ =>
        sum_congr rfl fun i _ => mul_left_comm _ _ _
    _ ≤ budget * ∑ _l : L, (2:ℝ) :=
      mul_le_mul_of_nonneg_left (sum_le_sum fun l _ =>
        perRow p nn prob (hit l) (u l) (nu l) (mass l) (active l) (cap l) (off l)) nb
    _ = _ := by rw [sum_const, card_univ, nsmul_eq_mul]

#print axioms zeroTerm
#print axioms perRow
#print axioms aggregate
end
end VisibleRank.Reuse
