import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/- The two prefix bounds arise from a single greedy tree, with coordinates
   ordered by the price. The pivot is position k, H precedes it and L follows
   it. We keep the three blocks separate, so the proof works on empty blocks. -/
namespace TreeComplement

theorem pivot (Y B y x b : ℝ) (bit : b = 0 ∨ b = 1)
    (prev : Y ≤ B) (curr : Y + y ≤ B + b) (cap : y ≤ x) :
    Y + y ≤ B + b * x := by
  rcases bit with h | h
  · rw [h] at curr ⊢
    simpa using curr
  · rw [h, one_mul]
    exact add_le_add prev cap

variable {α : Type*}

/-- The fractional test at one cardinality. The output assigns the
    descending permutation weights minus the greedy tree indicators.
    The conclusion uses neither an integral test x nor an integral y. -/
theorem fractional (H L : Finset α) (r b x y : α → ℝ) (c b₀ x₀ y₀ : ℝ)
    (bit : b₀ = 0 ∨ b₀ = 1)
    (prev : (∑ i ∈ H, y i) ≤ ∑ i ∈ H, b i)
    (curr : (∑ i ∈ H, y i) + y₀ ≤ (∑ i ∈ H, b i) + b₀)
    (cap : y₀ ≤ x₀)
    (left : ∀ i ∈ H, c + 1 ≤ r i ∧ b i ≤ 1 ∧ x i ≤ 1)
    (right : ∀ i ∈ L, r i + 1 ≤ c ∧ 0 ≤ b i ∧ 0 ≤ x i ∧ y i ≤ x i)
    (mass : (∑ i ∈ H, x i) + x₀ + (∑ i ∈ L, x i) = (H.card : ℝ) + 1) :
    (∑ i ∈ H, ((r i - b i) * x i + y i)) +
        ((c - b₀) * x₀ + y₀) + (∑ i ∈ L, ((r i - b i) * x i + y i))
      ≤ (∑ i ∈ H, r i) + c := by
  have hH : (∑ i ∈ H, ((r i - b i) * x i + y i)) ≤
      ∑ i ∈ H, (r i - b i + y i + c * (x i - 1)) := by
    apply Finset.sum_le_sum
    intro i hi
    obtain ⟨hr, hb, hx⟩ := left i hi
    have s : 0 ≤ (r i - b i - c) * (1 - x i) :=
      mul_nonneg (by linarith) (by linarith)
    linarith only [s]
  have hL : (∑ i ∈ L, ((r i - b i) * x i + y i)) ≤
      ∑ i ∈ L, c * x i := by
    apply Finset.sum_le_sum
    intro i hi
    obtain ⟨hr, hb, hx, hy⟩ := right i hi
    have s : 0 ≤ (c - r i + b i - 1) * x i :=
      mul_nonneg (by linarith) hx
    linarith only [s, hy]
  have hp := pivot _ _ _ _ _ bit prev curr cap
  have hm := congrArg (fun t : ℝ => c * t) mass
  dsimp only at hm
  simp only [Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum,
    Finset.sum_const, nsmul_eq_mul, mul_one] at hH hL ⊢
  linarith only [hH, hL, hp, hm]

#print axioms pivot
#print axioms fractional

end TreeComplement
