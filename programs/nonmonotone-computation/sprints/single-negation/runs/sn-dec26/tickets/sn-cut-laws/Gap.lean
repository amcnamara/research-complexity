import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.Matrix.Adjugate
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

/-! The integer cross matrix in the two-basis argument. -/
namespace CutGap
open Finset Matrix

variable {I : Type*} [Fintype I] [DecidableEq I]

theorem signed (B : Matrix I I ℤ) (z : I → ℝ)
    (eq : ∀ i, ∑ j, (B i j : ℝ) * z j = 1) :
    ∃ p : ℤ, (B.det : ℝ) * ∑ i, z i = p := by
  let y (i : I) := ∑ j, B.adjugate i j
  have each (i : I) : (B.det : ℝ) * z i = (y i : ℝ) := by
    have dot (j : I) : (∑ k, (B.adjugate i k : ℝ) * B k j) =
        (B.det : ℝ) * (if i = j then 1 else 0) := by
      have h := congrArg (fun A : Matrix I I ℤ => A i j) (adjugate_mul B)
      simp only [mul_apply, smul_apply, smul_eq_mul, one_apply] at h
      exact_mod_cast h
    symm
    calc
      (y i : ℝ) = ∑ k, (B.adjugate i k : ℝ) * (∑ j, (B k j : ℝ) * z j) := by
        simp [eq, y]
      _ = ∑ j, (∑ k, (B.adjugate i k : ℝ) * B k j) * z j := by
        simp only [mul_sum, sum_mul, mul_assoc]
        exact sum_comm
      _ = (B.det : ℝ) * z i := by simp [dot]
  exact ⟨∑ i, y i, by simp [mul_sum, each]⟩

theorem gap (B : Matrix I I ℤ) (z : I → ℝ) (ne : B.det ≠ 0)
    (eq : ∀ i, ∑ j, (B i j : ℝ) * z j = 1) (below : ∑ i, z i < 1) :
    1 ≤ (|B.det| : ℤ) * (1 - ∑ i, z i : ℝ) := by
  obtain ⟨p,hp⟩ := signed B z eq
  rcases lt_or_gt_of_ne ne with hn | hp'
  · have hd : (B.det : ℝ) < 0 := by exact_mod_cast hn
    have h : (B.det : ℝ) < p := by
      rw [← hp]
      simpa using (mul_lt_mul_of_neg_left below hd)
    have g : B.det < p := by exact_mod_cast h
    have u : (1 : ℝ) ≤ p - (B.det : ℝ) := by exact_mod_cast (show (1:ℤ) ≤ p - B.det by omega)
    rw [abs_of_neg hn, Int.cast_neg, mul_sub, mul_one, neg_mul, hp]
    linarith
  · have hd : 0 < (B.det : ℝ) := by exact_mod_cast hp'
    have h : (p : ℝ) < B.det := by
      rw [← hp]
      simpa using (mul_lt_mul_of_pos_left below hd)
    have g : p < B.det := by exact_mod_cast h
    have u : (1 : ℝ) ≤ (B.det : ℝ) - p := by exact_mod_cast (show (1:ℤ) ≤ B.det - p by omega)
    rwa [abs_of_pos hp', mul_sub, mul_one, hp]

-- D and next are the two absolute determinants before and after adjoining k vectors.
theorem grow (r s k D next : ℕ) (pos : 0 < r)
    (inv : 4*r*D ≤ (4*r)^(2^s)) (step : next ≤ D*(4*r*D)^k) :
    4*r*next ≤ (4*r)^(2^(s+k)) := by
  calc
    4*r*next ≤ 4*r*(D*(4*r*D)^k) := Nat.mul_le_mul_left _ step
    _ = (4*r*D)^(k+1) := by rw [← Nat.mul_assoc, Nat.mul_comm, pow_succ]
    _ ≤ ((4*r)^(2^s))^(k+1) := Nat.pow_le_pow_left inv _
    _ ≤ (4*r)^(2^(s+k)) := by
      rw [← pow_mul, pow_add]
      exact Nat.pow_le_pow_right (by omega) (Nat.mul_le_mul_left _ (Nat.lt_two_pow_self))

#print axioms signed
#print axioms gap
#print axioms grow
end CutGap
