import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset

/-! Independent measures on the tested axes, actual joint labels.
The lower bound T counts what must survive every slice. -/
namespace VolumePrice
open Finset

variable {I X B : Type} [Fintype I] [Fintype X] [Fintype B]
  [DecidableEq I] [DecidableEq X]

theorem pressure (w : I → X → ℚ) (nw : ∀ i x, 0 ≤ w i x)
    (one : ∀ i, ∑ x, w i x = 1)
    (E : B → I → Finset X) (T : ℕ)
    (slices : ∀ x : I → X, T ≤ (univ.filter fun b => ∀ i, x i ∈ E b i).card) :
    (T : ℚ) ≤ ∑ b, ∏ i, ∑ y ∈ E b i, w i y := by
  classical
  let p (x : I → X) := ∏ i, w i (x i)
  have total : ∑ x, p x = 1 := by
    dsimp [p]
    rw [← Fintype.prod_sum (κ := fun _ : I => X) w]
    simp [one]
  have eq (x : I → X) (b : B) :
      (if ∀ i, x i ∈ E b i then p x else 0) =
      ∏ i, if x i ∈ E b i then w i (x i) else 0 := by
    split_ifs with h
    · simp [p, h]
    · push_neg at h
      obtain ⟨i, hi⟩ := h
      exact (prod_eq_zero (mem_univ i) (by simp [hi])).symm
  calc
    (T : ℚ) = ∑ x, p x * T := by rw [← Finset.sum_mul, total, one_mul]
    _ ≤ ∑ x, ∑ b, if ∀ i, x i ∈ E b i then p x else 0 := by
      apply sum_le_sum
      intro x _
      rw [← sum_filter, sum_const, nsmul_eq_mul, mul_comm]
      exact mul_le_mul_of_nonneg_right (by exact_mod_cast slices x)
        (prod_nonneg fun i _ => nw i (x i))
    _ = ∑ b, ∏ i, ∑ y ∈ E b i, w i y := by
      rw [sum_comm]
      apply sum_congr rfl
      intro b _
      simp_rw [eq]
      rw [← Fintype.prod_sum (κ := fun _ : I => X)
        (fun i y => if y ∈ E b i then w i y else 0)]
      simp [← sum_filter]

/-- A single product bound can be relaxed on any union of deletion lists. -/
theorem exceptions [DecidableEq B] (bad : Finset B) (value : B → ℚ)
    {T a b : ℚ} (pos : 0 ≤ a) (lb : T ≤ ∑ j, value j)
    (small : ∀ j ∉ bad, value j ≤ a) (cap : ∀ j, value j ≤ b) :
    T ≤ Fintype.card B * a + bad.card * b := by
  calc
    T ≤ ∑ j, value j := lb
    _ ≤ ∑ j, (a + if j ∈ bad then b else 0) := by
      apply sum_le_sum
      intro j _
      split_ifs with h
      · exact (cap j).trans (le_add_of_nonneg_left pos)
      · simpa using small j h
    _ = _ := by simp [sum_add_distrib, ← sum_filter]

#print axioms pressure
#print axioms exceptions
end VolumePrice
