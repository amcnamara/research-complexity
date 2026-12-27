import Mathlib.LinearAlgebra.Matrix.Permanent
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-! Finite reduction for equation (8). The binary permanent bound is
an explicit premise. Columns are rounded using fresh independent bits. -/

namespace Transverse
open Finset
noncomputable section
variable {I : Type*} [Fintype I] [DecidableEq I]

def bit (b : Bool) : ℝ := if b then 1 else 0

/-- Write a column from the unit cube as a mixture of binary columns. -/
theorem binary_mix (x : I → ℝ) (lo : ∀ i, 0 ≤ x i) (hi : ∀ i, x i ≤ 1) :
    ∃ p : (I → Bool) → ℝ, (∀ v, 0 ≤ p v) ∧ (∑ v, p v) = 1 ∧
      ∀ i, ∑ v, p v * bit (v i) = x i := by
  let w := fun i (b : Bool) => if b then x i else 1 - x i
  have mass (i : I) : ∑ b, w i b = 1 := by
    simp [Fintype.sum_bool, w]
  refine ⟨fun v => ∏ i, w i (v i), ?_, ?_, ?_⟩
  · intro v
    apply prod_nonneg
    intro i _
    unfold w
    split
    · exact lo i
    · exact sub_nonneg.mpr (hi i)
  · rw [← Fintype.prod_sum w]
    simp only [mass, prod_const_one]
  intro i
  let g := fun j b => w j b * (if i = j then bit b else 1)
  have avg (j : I) : ∑ b, g j b = if i = j then x i else 1 := by
    by_cases h : i = j
    · subst j
      simp [Fintype.sum_bool, g, w, bit]
    · simpa [g, h] using mass j
  calc
    _ = ∑ v : I → Bool, ∏ j, g j (v j) := by
      apply sum_congr rfl
      intro v _
      simp only [g, prod_mul_distrib]
      rw [prod_ite_eq_of_mem _ i (fun j => bit (v j)) (mem_univ i)]
    _ = ∏ j, ∑ b, g j b := (Fintype.prod_sum g).symm
    _ = _ := by
      simp_rw [avg]
      rw [prod_ite_eq_of_mem _ i (fun _ => x i) (mem_univ i)]

/-- Extend any product of affine column-sum bounds on binary matrices
to entries in [0,1]. For (8), take A = h! / h^h and t = 2(1+ln h). -/
theorem cube_extension (A t : ℝ)
    (binary : ∀ v : I → I → Bool,
      (Matrix.of fun i j => bit (v j i)).permanent ≤
        A * ∏ j, ((∑ i, bit (v j i)) + t))
    (W : Matrix I I ℝ) (lo : ∀ i j, 0 ≤ W i j) (hi : ∀ i j, W i j ≤ 1) :
    W.permanent ≤ A * ∏ j, ((∑ i, W i j) + t) := by
  choose p nonneg mass entry using fun j =>
    binary_mix (fun i => W i j) (fun i => lo i j) (fun i => hi i j)
  let wt := fun v : I → I → Bool => ∏ j, p j (v j)
  have expand (σ : Equiv.Perm I) :
      ∏ j, W (σ j) j = ∑ v : I → I → Bool, wt v * ∏ j, bit (v j (σ j)) := by
    calc
      _ = ∏ j, ∑ col, p j col * bit (col (σ j)) :=
        prod_congr rfl fun j _ => (entry j (σ j)).symm
      _ = _ := by
        rw [Fintype.prod_sum]
        simp only [prod_mul_distrib, wt]
  have affine (j : I) :
      (∑ col, p j col * ((∑ i, bit (col i)) + t)) = (∑ i, W i j) + t := by
    simp only [mul_add, sum_add_distrib, ← sum_mul, mass, one_mul, mul_sum]
    rw [sum_comm]
    exact congrArg (· + t) (sum_congr rfl fun i _ => entry j i)
  calc
    _ = ∑ v : I → I → Bool, wt v *
        (Matrix.of fun i j => bit (v j i)).permanent := by
      simp only [Matrix.permanent, Matrix.of_apply, expand, mul_sum]
      exact sum_comm
    _ ≤ ∑ v : I → I → Bool, wt v * (A * ∏ j, ((∑ i, bit (v j i)) + t)) := by
      apply sum_le_sum
      intro v _
      exact mul_le_mul_of_nonneg_left (binary v) (prod_nonneg fun j _ => nonneg j _)
    _ = A * ∏ j, ∑ col, p j col * ((∑ i, bit (col i)) + t) := by
      rw [Fintype.prod_sum, mul_sum]
      apply sum_congr rfl
      intro v _
      rw [prod_mul_distrib]
      unfold wt
      ring
    _ = _ := by simp only [affine]

/-- Clear the entry cap C. This is the weighted estimate used for
the column factors. -/
theorem weighted_bound (A t C : ℝ) (hc : 0 < C)
    (binary : ∀ v : I → I → Bool,
      (Matrix.of fun i j => bit (v j i)).permanent ≤
        A * ∏ j, ((∑ i, bit (v j i)) + t))
    (W : Matrix I I ℝ) (lo : ∀ i j, 0 ≤ W i j) (hi : ∀ i j, W i j ≤ C) :
    W.permanent ≤ A * ∏ j, ((∑ i, W i j) + C*t) := by
  let V := Matrix.of fun i j => W i j / C
  have scale (i j : I) : C * V i j = W i j := mul_div_cancel₀ _ hc.ne'
  have fact := cube_extension A t binary V
    (fun i j => div_nonneg (lo i j) hc.le)
    (fun i j => (div_le_one hc).mpr (hi i j))
  calc
    _ = C^Fintype.card I * V.permanent := by
      simp only [Matrix.permanent, mul_sum]
      apply sum_congr rfl
      intro σ _
      rw [← card_univ, pow_card_mul_prod]
      simp only [scale]
    _ ≤ C^Fintype.card I * (A * ∏ j, ((∑ i, V i j) + t)) :=
      mul_le_mul_of_nonneg_left fact (by positivity)
    _ = _ := by
      rw [mul_left_comm, ← card_univ, pow_card_mul_prod]
      simp only [mul_add, mul_sum, scale]

#print axioms binary_mix
#print axioms cube_extension
#print axioms weighted_bound

end
end Transverse
