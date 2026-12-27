import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Max
import Mathlib.Data.Fintype.Prod
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace CutBound
open Finset

variable {X : Type} [Fintype X] [DecidableEq X]

def flag (s : Finset X) (x : X) : ℝ := if x ∈ s then 1 else 0

def variation (Q : X × X → ℝ) (b : X → ℝ) :=
  ∑ e : X × X, Q e * |b e.1 - b e.2|

/-- Discrete integration of all superlevel cuts. Subtract the least positive
height on the support. Its indicator and the remainder add their variations. -/
theorem coarea (Q : X × X → ℝ) (allowed : Finset X)
    (expands : ∀ s ⊆ allowed, ∑ x, flag s x ≤ 4 * variation Q (flag s))
    (b : X → ℝ) (nonneg : ∀ x, 0 ≤ b x)
    (support : ∀ x, 0 < b x → x ∈ allowed) :
    ∑ x, b x ≤ 4 * variation Q b := by
  suffices lemmaFor : ∀ n : ℕ, ∀ u : X → ℝ, (∀ x, 0 ≤ u x) →
      (∀ x, 0 < u x → x ∈ allowed) →
      (univ.filter fun x => 0 < u x).card ≤ n → ∑ x, u x ≤ 4 * variation Q u from
    lemmaFor _ b nonneg support le_rfl
  intro n
  induction n using Nat.strong_induction_on with
  | h n ih =>
    intro u hu sub bound
    let s := univ.filter fun x => 0 < u x
    have hs : ∀ x, x ∈ s ↔ 0 < u x := fun x => by simp [s]
    by_cases empty : s = ∅
    · have allzero : ∀ x, u x = 0 := by
        intro x
        have h := hs x
        rw [empty] at h
        have hn : ¬ 0 < u x := by simpa using h
        exact le_antisymm (not_lt.mp hn) (hu x)
      simp [variation, allzero]
    obtain ⟨i, inside, least⟩ := exists_min_image s u (nonempty_iff_ne_empty.mpr empty)
    have pos := (hs i).mp inside
    let v := fun x => u x - u i * flag s x
    have off : ∀ x, x ∉ s → u x = 0 := by
      intro x hx
      exact le_antisymm (not_lt.mp (fun xt => hx ((hs x).mpr xt))) (hu x)
    have nv : ∀ x, 0 ≤ v x := by
      intro x
      by_cases hx : x ∈ s
      · simpa [v, flag, hx] using sub_nonneg.mpr (least x hx)
      · simpa [v, flag, hx] using hu x
    have incl : ∀ x, 0 < v x → x ∈ s := by
      intro x hv
      by_cases patch : x ∈ s
      · exact patch
      · have hzero : v x = 0 := by simp [v, flag, patch, off x patch]
        exact False.elim (by linarith)
    have small : (univ.filter fun x => 0 < v x).card < s.card := by
      apply card_lt_card
      constructor
      · intro x hx
        exact incl x (mem_filter.mp hx).2
      · intro h
        have h' := (mem_filter.mp (h inside)).2
        simp [v, flag, inside] at h'
    have sa : s ⊆ allowed := fun x hx => sub x ((hs x).mp hx)
    have hv := ih _ (lt_of_lt_of_le small bound) v nv
      (fun x hx => sa (incl x hx)) le_rfl
    have vsum : ∑ x, v x = ∑ x, u x - u i * ∑ x, flag s x := by
      simp [v, sum_sub_distrib, mul_sum]
    have add : variation Q u = variation Q v + u i * variation Q (flag s) := by
      unfold variation
      rw [mul_sum, ← sum_add_distrib]
      apply sum_congr rfl
      intro e _
      have point : |u e.1-u e.2| =
          |v e.1-v e.2| + u i * |flag s e.1-flag s e.2| := by
        by_cases x : e.1 ∈ s <;> by_cases y : e.2 ∈ s
        · simp [v, flag, x, y]
        · simp [v, flag, x, y, off _ y, abs_of_nonneg (hu e.1),
            abs_of_nonneg (sub_nonneg.mpr (least _ x))]
        · simp [v, flag, x, y, off _ x, abs_of_nonneg (hu e.2),
            abs_of_nonpos (sub_nonpos.mpr (least _ y))]
        · simp [v, flag, x, y]
      rw [point]
      ring
    rw [add]
    linarith [mul_le_mul_of_nonneg_left (expands s sa) pos.le]

-- Young's inequality gives the same constant here as Cauchy-Schwarz.
theorem pair (x y : ℝ) :
    4 * |x^2-y^2| ≤ 32*(x-y)^2 + (x^2+y^2)/4 := by
  rcases le_total (x^2) (y^2) with h | h
  · rw [abs_of_nonpos (sub_nonpos.mpr h)]
    nlinarith [sq_nonneg (16*(x-y)+(x+y)), sq_nonneg (x-y)]
  · rw [abs_of_nonneg (sub_nonneg.mpr h)]
    nlinarith [sq_nonneg (16*(x-y)-(x+y)), sq_nonneg (x-y)]

/-- Dirichlet estimate with the two counting marginals of Q.
The expansion assumption is only on the permitted support. -/
theorem energy (Q : X × X → ℝ) (allowed : Finset X)
    (expand : ∀ s ⊆ allowed, ∑ x, flag s x ≤ 4 * variation Q (flag s))
    (positive : ∀ e, 0 ≤ Q e)
    (first : ∀ a : X → ℝ, ∑ e : X × X, Q e * a e.1 = ∑ x, a x)
    (second : ∀ a : X → ℝ, ∑ e : X × X, Q e * a e.2 = ∑ x, a x)
    (w : X → ℝ) (small : ∀ x, 0 < w x ^ 2 → x ∈ allowed) :
    ∑ x, w x^2 ≤ 128 * ((∑ e : X × X, Q e * (w e.1 - w e.2)^2)/2) := by
  have low := coarea Q allowed expand (fun x => w x ^ 2) (fun x => sq_nonneg _) small
  have high : 4 * variation Q (fun x => w x^2) ≤
      32 * (∑ e, Q e * (w e.1 - w e.2)^2) +
      (1/4) * (∑ e, Q e * w e.1^2) + (1/4) * (∑ e, Q e * w e.2^2) := by
    unfold variation
    simp only [mul_sum, ← sum_add_distrib]
    apply sum_le_sum
    intro e _
    linarith [mul_le_mul_of_nonneg_left (pair (w e.1) (w e.2)) (positive e)]
  rw [first (fun x => w x^2), second (fun x => w x^2)] at high
  linarith

#print axioms coarea
#print axioms pair
#print axioms energy
end CutBound
