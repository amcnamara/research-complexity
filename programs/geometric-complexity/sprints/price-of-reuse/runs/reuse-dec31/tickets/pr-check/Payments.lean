import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-!
Two finite implications for the independent register check.
P is the ordered set of payload steps on one path. E indexes one fixed
family of switches for one source. Every occurrence uses its own end
column at both prices. All sets of recipients use the same E.
-/
namespace RegisterReview

open Finset

variable {P I E L : Type*} [LinearOrder P] [Fintype I] [Fintype E] [Fintype L]

private theorem term_zero {β z : I → ℝ} (hb : ∀ i, 0 ≤ β i) (hz : ∀ i, 0 ≤ z i)
    (ht : ∑ i, β i * z i = 0) (i : I) : β i * z i = 0 :=
  (sum_eq_zero_iff_of_nonneg (fun k _ => mul_nonneg (hb k) (hz k))).mp ht i (mem_univ _)

/-- A later positive term cannot use a row that paid at an earlier price.
The earlier zero is tested on the chosen *later* column. -/
theorem fresh (lam slack : P → I → ℝ) (payer : P → I)
    (hl : ∀ u i, 0 ≤ lam u i) (hf : ∀ v i, 0 ≤ slack v i)
    (pays : ∀ v, 0 < lam v (payer v) * slack v (payer v))
    (cross : ∀ u v, u < v → ∑ i, lam u i * slack v i = 0) :
    Function.Injective payer := by
  have sep : ∀ u v, u < v → payer u ≠ payer v := by
    intro u v huv heq
    have hu : lam u (payer u) ≠ 0 := left_ne_zero_of_mul (pays u).ne'
    have hv : slack v (payer v) ≠ 0 := right_ne_zero_of_mul (pays v).ne'
    rw [← heq] at hv
    exact (mul_ne_zero hu hv) (term_zero (hl u) (hf v) (cross u v huv) _)
  intro u v h
  exact (lt_trichotomy u v).elim (fun h' => (sep u v h' h).elim)
    (fun h' => h'.elim id (fun h'' => (sep v u h'' h.symm).elim))

/-- Existence of a split on one switch. The crossed upper bound follows
from the positive gap identity at a single hit and the negative gap identity. -/
theorem feasible (lo hi f : ℝ) (cap : L → ℝ)
    (hf : 0 ≤ f) (hp : 0 < lo * f) (order : lo ≤ hi)
    (hc : ∀ l, 0 ≤ cap l) (cross : hi * f ≤ ∑ l, cap l) :
    ∃ share : L → ℝ, (∀ l, 0 ≤ share l ∧ share l ≤ cap l) ∧
      ∑ l, share l = lo * f := by
  have hle := (mul_le_mul_of_nonneg_right order hf).trans cross
  have htot := hp.trans_le hle
  refine ⟨fun l => (lo * f / ∑ j, cap j) * cap l, ?_, ?_⟩
  · intro l
    exact ⟨mul_nonneg (div_nonneg hp.le htot.le) (hc l),
      mul_le_of_le_one_left (hc l) ((div_le_one htot).mpr hle)⟩
  · rw [← mul_sum, div_mul_cancel₀ _ htot.ne']

/-- Fixed support witnesses force many large totals for *every* feasible split.
The witness subfamilies W are specified using the two multiplier arrays alone.
The proof tests the set of large recipients of the supplied split. -/
theorem many_recipients (start stop z : E → L → ℝ) (demand : E → ℝ) (k : ℕ)
    (threshold : ℝ) (ht : 0 ≤ threshold)
    (hs : ∀ e l, 0 ≤ stop e l) (hz : ∀ e l, 0 ≤ z e l)
    (win : ∀ e, ∑ l, stop e l * z e l = 0)
    (blocks : ∀ U : Finset L, U.card ≤ k → ∃ W : Finset E,
      Fintype.card L * threshold < ∑ e ∈ W, demand e ∧
      ∀ e ∈ W, ∀ l ∈ U, 0 < start e l → 0 < stop e l)
    (share : E → L → ℝ)
    (nonneg : ∀ e l, 0 ≤ share e l)
    (cap : ∀ e l, share e l ≤ start e l * z e l)
    (split : ∀ e, ∑ l, share e l = demand e) :
    k < (univ.filter (fun l => threshold < ∑ e, share e l)).card := by
  classical
  let U := univ.filter (fun l => threshold < ∑ e, share e l)
  change k < U.card
  by_contra h
  obtain ⟨W, hmass, matching⟩ := blocks U (le_of_not_gt h)
  have small (l : L) : ∑ e ∈ W, share e l ≤ threshold := by
    by_cases hl : l ∈ U
    · have vanishes (e : E) (he : e ∈ W) : share e l = 0 := by
        apply le_antisymm _ (nonneg e l)
        apply (cap e l).trans
        by_cases hp : 0 < start e l
        · have zero := term_zero (hs e) (hz e) (win e) l
          have zz := (mul_eq_zero.mp zero).resolve_left (matching e he l hl hp).ne'
          rw [zz, mul_zero]
        · exact mul_nonpos_of_nonpos_of_nonneg (le_of_not_gt hp) (hz e l)
      rw [sum_eq_zero vanishes]
      exact ht
    · apply (sum_le_sum_of_subset_of_nonneg (subset_univ W)
        (fun e _ _ => nonneg e l)).trans
      exact le_of_not_gt (fun h' => hl (mem_filter.mpr ⟨mem_univ l, h'⟩))
  apply not_le_of_gt hmass
  calc
    ∑ e ∈ W, demand e = ∑ e ∈ W, ∑ l, share e l :=
      sum_congr rfl (fun e _ => (split e).symm)
    _ = ∑ l, ∑ e ∈ W, share e l := sum_comm
    _ ≤ ∑ _l : L, threshold := sum_le_sum (fun l _ => small l)
    _ = Fintype.card L * threshold := by rw [sum_const, card_univ, nsmul_eq_mul]

#print axioms fresh
#print axioms feasible
#print axioms many_recipients

end RegisterReview
