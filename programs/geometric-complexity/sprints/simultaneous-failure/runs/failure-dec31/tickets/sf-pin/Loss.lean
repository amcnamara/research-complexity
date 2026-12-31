import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

/-! Uniform incidence bounds inside one normal cone of a polytope. -/
namespace PinLoss

open Finset

variable {ι : Type*} [Fintype ι]

noncomputable def loss (a x : ι → ℝ) := ∑ i, a i * x i

noncomputable def keep (t : ℝ) (a : ι → ℝ) (i : ι) := if t < a i then a i else 0

/-- Every point in the target loses at most one per unit facet coefficient. -/
theorem error_bound (a x : ι → ℝ) (t : ℝ) (ht : 0 ≤ t)
    (ha : ∀ i, 0 ≤ a i) (hx : ∀ i, 0 ≤ x i ∧ x i ≤ 1) :
    0 ≤ loss (keep t a) x ∧ loss (keep t a) x ≤ loss a x ∧
    loss a x - loss (keep t a) x ≤ (Fintype.card ι : ℝ) * t := by
  have hkeep (i : ι) : 0 ≤ keep t a i ∧ keep t a i ≤ a i ∧ a i - keep t a i ≤ t := by
    unfold keep
    split
    · exact ⟨ha i, le_rfl, by simpa using ht⟩
    · rename_i small
      exact ⟨le_rfl, ha i, by simpa using le_of_not_gt small⟩
  unfold loss
  refine ⟨sum_nonneg fun i _ => mul_nonneg (hkeep i).1 (hx i).1, ?_, ?_⟩
  · exact sum_le_sum fun i _ => mul_le_mul_of_nonneg_right (hkeep i).2.1 (hx i).1
  · rw [← sum_sub_distrib]
    calc
      _ ≤ ∑ _i : ι, t := by
        apply sum_le_sum
        intro i _
        rw [← sub_mul]
        exact (mul_le_of_le_one_right (sub_nonneg.mpr (hkeep i).2.1)
          (hx i).2).trans (hkeep i).2.2
      _ = _ := by simp

/-- Every retained facet contains the chosen vertex. Equality at the cutoff
    is allowed because only strictly larger coefficients are retained. -/
theorem tight (a z : ι → ℝ) (t δ : ℝ) (hδ : 0 < δ)
    (ha : ∀ i, 0 ≤ a i) (hz : ∀ i, z i = 0 ∨ δ ≤ z i)
    (hsmall : loss a z ≤ t * δ) : loss (keep t a) z = 0 := by
  have hn (i : ι) : 0 ≤ z i := (hz i).elim (fun h => h.ge) (le_trans hδ.le)
  unfold loss
  apply sum_eq_zero
  intro i _
  unfold keep
  split
  · rename_i large
    rcases hz i with hi | hi
    · rw [hi, mul_zero]
    · have hterm : a i * z i ≤ loss a z :=
        single_le_sum (f := fun j => a j * z j)
          (fun j _ => mul_nonneg (ha j) (hn j)) (mem_univ i)
      exact False.elim ((not_lt.mpr (hterm.trans hsmall))
        ((mul_lt_mul_of_pos_right large hδ).trans_le
          (mul_le_mul_of_nonneg_left hi (ha i))))
  · exact zero_mul _

/-- A vertex with weight β in the chosen column has zero repaired gap.
    The target column retains every zero and at least half a unit on losers. -/
theorem simultaneous (a x z : ι → ℝ) (t δ M β W : ℝ)
    (ht : 0 ≤ t) (hsize : (Fintype.card ι : ℝ) * t ≤ 1 / 2)
    (hδ : 0 < δ) (hm : 0 < M * β) (hscale : W ≤ M * β * (t * δ))
    (ha : ∀ i, 0 ≤ a i) (hx : ∀ i, 0 ≤ x i ∧ x i ≤ 1)
    (hz : ∀ i, z i = 0 ∨ δ ≤ z i) :
    (loss a x = 0 → M * β * loss a z ≤ W →
       loss (keep t a) x = 0 ∧ loss (keep t a) z = 0) ∧
    (1 ≤ loss a x → 1 / 2 ≤ loss (keep t a) x) := by
  obtain ⟨hn, hu, hd⟩ := error_bound a x t ht ha hx
  constructor
  · intro hwin hmass
    exact ⟨le_antisymm (hu.trans hwin.le) hn, tight a z t δ hδ ha hz
      (le_of_mul_le_mul_left (hmass.trans hscale) hm)⟩
  · intro hlose
    linarith

#print axioms error_bound
#print axioms tight
#print axioms simultaneous

end PinLoss
