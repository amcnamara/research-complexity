import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Powerset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-!
Proof of the exact obstruction on a fixed-word subcube. The coefficients
a i t are from expanding the ith restricted term, including its sign, in
the variables indicating missing bits. Its degree and absolute norm are
hypotheses. The two lower bounds use different weighted restrictions.
-/
namespace ExposureTail
open Finset
open scoped Classical

variable {α ι : Type*} [Fintype ι]

/-- A zero on every small missing set eliminates every small coefficient. -/
theorem low_zero (u : Finset α) (b : Finset α → ℝ) (l : ℕ)
    (low : ∀ s ⊆ u, s.card < l → ∑ t ∈ s.powerset, b t = 0)
    (s : Finset α) (su : s ⊆ u) (sl : s.card < l) : b s = 0 := by
  induction s using Finset.strongInductionOn with
  | _ s ih =>
    have f := low s su sl
    rw [sum_eq_single_of_mem s (mem_powerset_self s)] at f
    · exact f
    · intro t ht ne
      have hts := mem_powerset.mp ht
      have hlt : t ⊂ s := Finset.ssubset_iff_subset_ne.mpr ⟨hts, ne⟩
      exact ih t hlt (hts.trans su) ((card_lt_card hlt).trans sl)

/-- Sum of the high coefficients of the list equals minus one. -/
theorem high_sum (u : Finset α) (a : ι → Finset α → ℝ) (l : ℕ) (pos : 0 < l)
    (low : ∀ s ⊆ u, s.card < l → ∑ t ∈ s.powerset, ∑ i, a i t = 1)
    (emptyInput : ∑ t ∈ u.powerset, ∑ i, a i t = 0) :
    ∑ i, ∑ t ∈ u.powerset with l ≤ t.card, a i t = -1 := by
  let b (t : Finset α) := (if t = ∅ then (1 : ℝ) else 0) - ∑ i, a i t
  have hl : ∀ s ⊆ u, s.card < l → ∑ t ∈ s.powerset, b t = 0 := by
    intro s su sl
    simp only [b, sum_sub_distrib, low s su sl]
    simp
  have hb : ∑ t ∈ u.powerset, b t = 1 := by
    simp only [b, sum_sub_distrib, emptyInput]
    simp
  have eq : (∑ t ∈ u.powerset, b t) =
      -(∑ t ∈ u.powerset with l ≤ t.card, ∑ i, a i t) := by
    rw [sum_filter, ← sum_neg_distrib]
    refine sum_congr rfl fun t ht => ?_
    by_cases le : l ≤ t.card
    · have ne : t ≠ ∅ := by
        intro e
        rw [e, card_empty] at le
        omega
      simp [b, ne, le]
    · rw [low_zero u b l hl t (mem_powerset.mp ht) (by omega)]
      simp [le]
  rw [sum_comm]
  linarith

theorem prices (u : Finset α) (a : ι → Finset α → ℝ) (l : ℕ) (pos : 0 < l)
    (low : ∀ s ⊆ u, s.card < l → ∑ t ∈ s.powerset, ∑ i, a i t = 1)
    (emptyInput : ∑ t ∈ u.powerset, ∑ i, a i t = 0)
    (width : ι → ℕ) (cost : ι → ℝ) (nonneg : ∀ i, 0 ≤ cost i)
    (degree : ∀ i t, width i < t.card → a i t = 0)
    (norm : ∀ i, ∑ t ∈ u.powerset, |a i t| ≤ 2^(width i) * cost i) :
    (∃ i, l ≤ width i) ∧
    (2 : ℝ)^l ≤ ∑ i, 4^(width i) * cost i := by
  let tail (i : ι) := ∑ t ∈ u.powerset with l ≤ t.card, a i t
  have he : ∑ i, tail i = -1 := high_sum u a l pos low emptyInput
  have hn (i : ι) (hi : width i < l) : tail i = 0 := by
    apply sum_eq_zero
    intro t ht
    exact degree i t (hi.trans_le (mem_filter.mp ht).2)
  constructor
  · by_contra! narrow
    have h := sum_eq_zero (s := (univ : Finset ι)) (f := tail) fun i _ => hn i (narrow i)
    linarith
  · have h : 1 ≤ ∑ i, |tail i| := by
      simpa [he] using (abs_sum_le_sum_abs tail univ)
    calc
      (2 : ℝ)^l ≤ 2^l * ∑ i, |tail i| := le_mul_of_one_le_right (by positivity) h
      _ = ∑ i, 2^l * |tail i| := mul_sum _ _ _
      _ ≤ ∑ i, 4^(width i) * cost i := by
        refine sum_le_sum fun i _ => ?_
        have hp := nonneg i
        rcases lt_or_ge (width i) l with hi|hi
        · rw [hn i hi, abs_zero, mul_zero]
          positivity
        have h1 : |tail i| ≤ 2^(width i) * cost i := by
          refine (abs_sum_le_sum_abs _ _).trans (le_trans ?_ (norm i))
          exact sum_le_sum_of_subset_of_nonneg (filter_subset _ _) (by intros; positivity)
        calc
          _ ≤ 2^(width i) * (2^(width i) * cost i) :=
            mul_le_mul (pow_le_pow_right₀ (by norm_num) hi) h1 (abs_nonneg _) (by positivity)
          _ = _ := by rw [← mul_assoc, ← mul_pow]; norm_num

#print axioms low_zero
#print axioms high_sum
#print axioms prices
end ExposureTail
