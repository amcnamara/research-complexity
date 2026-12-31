import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace IrObservable

def clip (a x : ℝ) := min a (max (-a) x)

theorem rampBound (x s : ℝ) (hs : 0 ≤ s) :
    0 ≤ max 0 x - max 0 (x - s) ∧ max 0 x - max 0 (x - s) ≤ s := by
  simp only [max_def]
  split_ifs <;> constructor <;> linarith

/-- On the visible side of the parent the perturbation is bounded
by the competing branch or the baseline hinge. -/
theorem sandwich (a b f y : ℝ) (ha : 0 ≤ a)
    (lo : min a (max 0 b) ≤ y)
    (hi : y ≤ min a (max (max 0 b) f)) :
    max f (max 0 (b - a) + y) = max f (max 0 b) := by
  simp only [min_def, max_def] at *
  split_ifs at * <;> linarith

/-- Two raw linear inputs can supply the scalar without computing
the hinge when both pass through the frozen suffix clips. -/
theorem pairIdentity (a b : ℝ) :
    max 0 (b - max 0 a) +
      (clip (max 0 a) a + clip (max 0 a) (2*b-a)) / 2 = max 0 b := by
  simp only [clip, min_def, max_def]
  split_ifs <;> linarith

/-- If all the normalized left limits are signs and sum to zero,
their total count is even. -/
theorem evenCount {I : Type*} [Fintype I] (r : I → ℝ)
    (signs : ∀ i, r i = 1 ∨ r i = -1) (balance : ∑ i, r i = 0) :
    Even (Fintype.card I) := by
  classical
  let t := Finset.univ.filter (fun i => r i = 1)
  have sumT : ∑ i ∈ t, r i = (t.card : ℝ) := by
    calc
      _ = ∑ _i ∈ t, (1 : ℝ) :=
        Finset.sum_congr rfl fun i hi => (Finset.mem_filter.mp hi).2
      _ = _ := by simp
  have sumC : ∑ i ∈ tᶜ, r i = -((tᶜ.card : ℕ) : ℝ) := by
    calc
      _ = ∑ _i ∈ tᶜ, (-1 : ℝ) := by
        apply Finset.sum_congr rfl
        intro i hi
        exact (signs i).resolve_left fun h =>
          (Finset.mem_compl.mp hi) (Finset.mem_filter.mpr ⟨Finset.mem_univ i, h⟩)
      _ = _ := by simp
  rw [← Finset.sum_add_sum_compl t, sumT, sumC] at balance
  have heq : t.card = tᶜ.card := by
    exact_mod_cast (show (t.card : ℝ) = (tᶜ.card : ℝ) by linarith)
  refine ⟨t.card, ?_⟩
  exact (Finset.card_add_card_compl t).symm.trans (congrArg (t.card + ·) heq.symm)

#print axioms rampBound
#print axioms sandwich
#print axioms pairIdentity
#print axioms evenCount
end IrObservable
