import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Complex.Exponential
import Mathlib.Tactic.Linarith

/-! Deterministic mask comparison and the adaptive dimension charge in support.md. -/

namespace ReplacementSupport

open Finset

section Erasure

variable {ι : Type} [DecidableEq ι]

/-- Fix T, A and a successful B. Success as a function of the word absorbs A.
    A missed label i was absent from B and from the old mask H. -/
def missed (T B : Finset ι) (ok : Finset ι → Prop) (p : Finset ι × ι) : Prop :=
  p.1 ⊆ T ∧ p.2 ∈ T ∧ p.2 ∉ B ∪ p.1 ∧
    ∀ C ⊆ B ∪ p.1, ¬ok (insert p.2 C)

/-- The label belongs to the mask. There is a successful completion and
    every successful completion of the observed bits omits that label. -/
def forced (T B : Finset ι) (ok : Finset ι → Prop) (p : Finset ι × ι) : Prop :=
  p.1 ⊆ T ∧ p.2 ∈ p.1 ∧
    (∃ C ⊆ T, ok C ∧ C \ p.1 = B \ p.1) ∧
    ∀ C ⊆ T, ok C → C \ p.1 = B \ p.1 → p.2 ∉ C

def toggle (p : Finset ι × ι) : Finset ι × ι := (insert p.2 p.1, p.2)

theorem toggle_forces {T B : Finset ι} {ok : Finset ι → Prop}
    (hB : B ⊆ T) (hb : ok B) {p : Finset ι × ι} (hp : missed T B ok p) :
    forced T B ok (toggle p) := by
  rcases p with ⟨H, i⟩
  rcases hp with ⟨hH, hi, _, hmiss⟩
  refine ⟨insert_subset hi hH, mem_insert_self _ _, ⟨B, hB, hb, rfl⟩, ?_⟩
  change ∀ C ⊆ T, ok C → C \ insert i H = B \ insert i H → i ∉ C
  intro C _ hc heq hic
  have sub : C.erase i ⊆ B ∪ H := by
    intro j hj
    obtain ⟨hne, hmem⟩ := mem_erase.mp hj
    by_cases hjH : j ∈ H
    · exact mem_union_right _ hjH
    · have hjC : j ∈ C \ insert i H := mem_sdiff.mpr
        ⟨hmem, fun h => (mem_insert.mp h).elim hne hjH⟩
      rw [heq] at hjC
      exact mem_union_left _ (mem_sdiff.mp hjC).1
  apply hmiss (C.erase i) sub
  rwa [insert_erase hic]

theorem toggle_leftInverse {T B : Finset ι} {ok : Finset ι → Prop}
    {p : Finset ι × ι} (hp : missed T B ok p) :
    ((toggle p).1.erase (toggle p).2, (toggle p).2) = p := by
  have h : p.2 ∉ p.1 := fun hi => hp.2.2.1 (mem_union_right _ hi)
  simp only [toggle, erase_insert h, Prod.mk.eta]

open scoped Classical in
/-- The exact cardinality comparison underlying the conditional expectation
    in (7), with no assumption on how the success predicate is defined. -/
theorem mask_count [Fintype ι] {T B : Finset ι} {ok : Finset ι → Prop}
    (hB : B ⊆ T) (hb : ok B) :
    (univ.filter (missed T B ok)).card ≤ (univ.filter (forced T B ok)).card := by
  apply card_le_card_of_injOn toggle
  · intro p hp
    exact mem_filter.mpr ⟨mem_univ _, toggle_forces hB hb (mem_filter.mp hp).2⟩
  · intro p hp q hq heq
    have ep := toggle_leftInverse (mem_filter.mp hp).2
    have eq := toggle_leftInverse (mem_filter.mp hq).2
    rw [heq] at ep
    exact ep.symm.trans eq

end Erasure

/-- A branch is marked tested before revealing the bit. A left branch
    has probability 1/3 and a right branch has probability 2/3. -/
inductive Trial
| done : Trial
| skip (zero one : Trial) : Trial
| test (zero one : Trial) : Trial

/-- Maximum number of tested ones on any path. -/
def growth : Trial → ℕ
| .done => 0
| .skip l r => max (growth l) (growth r)
| .test l r => max (growth l) (growth r + 1)

/-- Mean of 2 raised to the number of tested zeros. -/
noncomputable def weight : Trial → ℝ
| .done => 1
| .skip l r => (weight l + 2 * weight r) / 3
| .test l r => (2 * weight l + 2 * weight r) / 3

theorem charge (t : Trial) : weight t ≤ (2 : ℝ) ^ growth t := by
  induction t with
  | done => simp [weight, growth]
  | skip l r hl hr =>
    have h₀ : weight l ≤ (2 : ℝ) ^ max (growth l) (growth r) :=
      hl.trans (pow_le_pow_right₀ (by norm_num) (le_max_left _ _))
    have h₁ : weight r ≤ (2 : ℝ) ^ max (growth l) (growth r) :=
      hr.trans (pow_le_pow_right₀ (by norm_num) (le_max_right _ _))
    rw [weight, growth]
    linarith
  | test l r hl hr =>
    have h₀ : weight l ≤ (2 : ℝ) ^ max (growth l) (growth r + 1) :=
      hl.trans (pow_le_pow_right₀ (by norm_num) (le_max_left _ _))
    have h₁ : (2 : ℝ) ^ (growth r + 1) ≤ 2 ^ max (growth l) (growth r + 1) :=
      pow_le_pow_right₀ (by norm_num) (le_max_right _ _)
    rw [pow_succ] at h₁
    rw [weight, growth]
    linarith

theorem inverse_factor (a : ℝ) (ha : 0 ≤ a) :
    3/4 + (1/4) * (a * (1/3 + (2/3)/2) + (1-a) * (2/3 + (1/3)/3)) ≤ 17/18 := by
  linarith

theorem panel : (32 : ℕ) * 17^64 < 18^64 := by norm_num

/-- Multiply the two exponential moments on successful outcomes.
    The finite measure μ has total mass p and need not be normalized.
    x is the logarithm of the dimension and forced-zero charge, and y
    is the logarithm of the actual error weight. -/
theorem paired_moments {Ω : Type} [Fintype Ω] (μ x y : Ω → ℝ)
    (hμ : ∀ i, 0 ≤ μ i) (avg : ∑ i, μ i * y i ≤ ∑ i, μ i * x i)
    (d h : ℕ) (pos : ∑ i, μ i * Real.exp (x i) ≤ 2^d)
    (neg : ∑ i, μ i * Real.exp (-y i) ≤ (17/18)^h) :
    (∑ i, μ i)^2 ≤ 2^d * (17/18)^h := by
  have mass := sum_nonneg (s := univ) fun i _ => hμ i
  have pair (i j : Ω) :
      μ i * μ j + μ i * x i * μ j - μ i * (μ j * y j) ≤
      μ i * Real.exp (x i) * (μ j * Real.exp (-y j)) := by
    have t := mul_le_mul_of_nonneg_left (Real.add_one_le_exp (x i + -y j))
      (mul_nonneg (hμ i) (hμ j))
    rw [Real.exp_add] at t
    linarith
  have bound := sum_le_sum (s := univ) fun i _ =>
    sum_le_sum (s := univ) fun j _ => pair i j
  simp only [sum_sub_distrib, sum_add_distrib, ← mul_sum, ← sum_mul] at bound
  have rhs := mul_le_mul pos neg
    (sum_nonneg fun i _ => mul_nonneg (hμ i) (Real.exp_pos _).le)
    (pow_nonneg (by norm_num) d)
  linarith [mul_le_mul_of_nonneg_left avg mass]

#print axioms mask_count
#print axioms charge
#print axioms inverse_factor
#print axioms panel
#print axioms paired_moments

end ReplacementSupport
