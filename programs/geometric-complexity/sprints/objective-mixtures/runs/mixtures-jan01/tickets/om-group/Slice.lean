import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/-! Extending a finite local dictionary at one negative vertex. -/
namespace GroupSlice
open Finset
noncomputable section
variable {I R X : Type*} [Fintype I]

/-- Signed coefficients away from the zero cell can be made nonnegative
    on a common scale. No lower bound on the positive deficits is given. -/
theorem scale [Fintype R] (c : R → I → ℝ) (T : R → ℝ)
    (ht : ∀ r, 0 ≤ T r) (hc : ∀ r, T r = 0 → ∀ i, 0 ≤ c r i) :
    ∃ M : ℝ, 0 ≤ M ∧ ∀ r i, 0 ≤ c r i + M*T r := by
  let p : R → I → ℝ := fun r i => |c r i| / T r
  have hp : ∀ r i, 0 ≤ p r i :=
    fun r i => div_nonneg (abs_nonneg _) (ht r)
  let M := ∑ r, ∑ i, p r i
  refine ⟨M, sum_nonneg (fun r _ => sum_nonneg (fun i _ => hp r i)), ?_⟩
  intro r i
  rcases (ht r).eq_or_lt with e | t
  · rw [← e, mul_zero, add_zero]
    exact hc r e.symm i
  have bound : p r i ≤ M :=
    (single_le_sum (f := p r) (fun j _ => hp r j) (mem_univ i)).trans
      (single_le_sum (f := fun u => ∑ j, p u j)
        (fun u _ => sum_nonneg (fun j _ => hp u j)) (mem_univ r))
  have h : |c r i| ≤ M*T r := (div_le_iff₀ t).mp bound
  linarith [neg_le_abs (c r i)]

/-- One extra common column function suffices for any dominating shift.
    The caller supplies a positive cap C on the sums of column entries. -/
theorem extend [Fintype R] (G : R → X → ℝ) (T : R → ℝ)
    (c : R → I → ℝ) (f : X → I → ℝ)
    (ht : ∀ r, 0 ≤ T r) (hc : ∀ r, T r = 0 → ∀ i, 0 ≤ c r i)
    (hf : ∀ x i, 0 ≤ f x i)
    (rep : ∀ r x, G r x = ∑ i, c r i * f x i)
    (C : ℝ) (hC : 0 < C) (cap : ∀ x, (∑ i, f x i) ≤ C) :
    ∃ γ₀ : ℝ, 0 ≤ γ₀ ∧ ∃ g : X → ℝ, (∀ x, 0 ≤ g x) ∧
      ∀ s₀ : R → ℝ, (∀ r, γ₀*T r ≤ s₀ r) → ∃ (d : R → I → ℝ) (s : R → ℝ),
        (∀ r i, 0 ≤ d r i) ∧ (∀ r, 0 ≤ s r) ∧
        (∀ x i, 0 ≤ f x i) ∧
        (∀ r x, G r x + s₀ r = (∑ i, d r i * f x i) + s r * g x) := by
  obtain ⟨M, hm, h⟩ := scale c T ht hc
  refine ⟨M*C, mul_nonneg hm hC.le, fun x => C - ∑ i, f x i,
    fun x => sub_nonneg.mpr (cap x), ?_⟩
  intro w hw
  have bound (r : R) : M*T r ≤ w r / C := by
    apply (le_div_iff₀ hC).mpr
    rw [mul_right_comm]
    exact hw r
  refine ⟨fun r i => c r i + w r/C, fun r => w r/C,
    fun r i => (h r i).trans (add_le_add_left (bound r) _),
    fun r => (mul_nonneg hm (ht r)).trans (bound r), hf, ?_⟩
  intro r x
  have id : (w r/C)*C = w r := div_mul_cancel₀ (w r) hC.ne'
  simp only [rep, add_mul, sum_add_distrib, ← mul_sum]
  linear_combination -id

/-- A product covering any positive zero-word loss is inactive on the
    entire winning cell, even if there are many overlapping products. -/
theorem inactive (c : R → I → ℝ) (f : I → ℝ) (T : R → ℝ)
    (hc : ∀ r i, 0 ≤ c r i) (hf : ∀ i, 0 ≤ f i)
    (rep : ∀ r, T r = ∑ i, c r i * f i) (pos : ∃ u, 0 < T u) :
    ∃ j, 0 < f j ∧ ∀ r, T r = 0 → c r j = 0 := by
  have good : ∃ j, 0 < f j := by
    by_contra! h
    obtain ⟨u, hu⟩ := pos
    have zero : ∀ i, f i = 0 := fun i => le_antisymm (h i) (hf i)
    simp [rep, zero] at hu
  obtain ⟨j, hj⟩ := good
  refine ⟨j, hj, ?_⟩
  intro r hr
  have bound : c r j * f j ≤ ∑ i, c r i * f i :=
    single_le_sum (f := fun i => c r i * f i)
      (fun i _ => mul_nonneg (hc r i) (hf i)) (mem_univ j)
  rw [← rep, hr] at bound
  exact le_antisymm (nonpos_of_mul_nonpos_left bound hj) (hc r j)

#print axioms scale
#print axioms extend
#print axioms inactive
end
end GroupSlice
