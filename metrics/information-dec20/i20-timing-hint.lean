import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace Hint

/-- Each query has its own successful submeasure, dominated by a single
lottery over blocks. Charge them all against one volume upper bound. -/
theorem volume {S B : Type} [Fintype S] [Fintype B]
    (p : B → ℝ) (w hit : S → B → ℝ) (a volumeBound : ℝ)
    (hp : ∀ b, 0 ≤ p b) (prob : ∑ b, p b = 1)
    (bound : ∀ s b, w s b ≤ p b) (nonneg : ∀ s b, 0 ≤ hit s b)
    (mass : ∀ s, a ≤ ∑ b, w s b * hit s b)
    (size : ∀ b, ∑ s, hit s b ≤ volumeBound) :
    (Fintype.card S : ℝ) * a ≤ volumeBound := by
  calc
    _ = ∑ _ : S, a := by simp
    _ ≤ ∑ s, ∑ b, w s b * hit s b := Finset.sum_le_sum fun s _ => mass s
    _ ≤ ∑ s, ∑ b, p b * hit s b := by
      apply Finset.sum_le_sum
      intro s _
      exact Finset.sum_le_sum fun b _ => mul_le_mul_of_nonneg_right (bound s b) (nonneg s b)
    _ = ∑ b, p b * ∑ s, hit s b := by
      simp_rw [Finset.mul_sum]
      exact Finset.sum_comm
    _ ≤ ∑ b, p b * volumeBound :=
      Finset.sum_le_sum fun b _ => mul_le_mul_of_nonneg_left (size b) (hp b)
    _ = _ := by rw [← Finset.sum_mul, prob, one_mul]

/-- Certificate count for every bad block and the loss of successful mass.
    A bad block has at least one omitted sublist of the prescribed size. -/
theorem tails {B I : Type} [Fintype B] [Fintype I]
    (w hit : B → ℝ) (witness : B → I → ℝ) (a q : ℝ)
    (hw : ∀ b, 0 ≤ w b) (mass : a ≤ ∑ b, w b)
    (bad : ∀ b, 1 - hit b ≤ ∑ i, witness b i)
    (spread : ∀ i, ∑ b, w b * witness b i ≤ q) :
    a - (Fintype.card I : ℝ)*q ≤ ∑ b, w b * hit b := by
  have h : (∑ b, w b) - (∑ b, w b * hit b) ≤ (Fintype.card I : ℝ)*q := by
    calc
      _ = ∑ b, w b * (1 - hit b) := by simp_rw [mul_sub, mul_one, Finset.sum_sub_distrib]
      _ ≤ ∑ b, w b * ∑ i, witness b i :=
        Finset.sum_le_sum fun b _ => mul_le_mul_of_nonneg_left (bad b) (hw b)
      _ = ∑ i, ∑ b, w b * witness b i := by
        simp_rw [Finset.mul_sum]
        exact Finset.sum_comm
      _ ≤ ∑ _ : I, q := Finset.sum_le_sum fun i _ => spread i
      _ = _ := by simp
  linarith

#print axioms volume
#print axioms tails
end Hint
