import Mathlib.Data.Matrix.Rank
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-!
Exact signs and rank for both colors on the constant-weight encoding.
The hypothesis is the representation *after* substitution, one unary mask
per variable on either side. Compare TaggedPrice in neg-share-proof.
-/
namespace LayerPrice
open Finset

variable {A : Type*} [Fintype A] [DecidableEq A]

def ones (A : Type*) : Matrix A A ℝ := Matrix.of fun _ _ => 1
def target (A : Type*) [DecidableEq A] (color : Bool) : Matrix A A ℝ :=
  if color then ones A - 1 else 1

/-- Both the equality and the inequality matrix have full rank. -/
theorem full (color : Bool) (many : 1 < Fintype.card A) :
    (target A color).rank = Fintype.card A := by
  cases color
  · exact Matrix.rank_one
  let z : ℝ := ((Fintype.card A : ℝ) - 1)⁻¹
  let B : Matrix A A ℝ := Matrix.of fun _ _ => z
  have pos : (1 : ℝ) < Fintype.card A := by exact_mod_cast many
  have eq : ((Fintype.card A : ℝ) - 1) * z = 1 := mul_inv_cancel₀ (sub_pos.mpr pos).ne'
  have inv : target A true * (B - 1) = 1 := by
    change (ones A - 1) * (B - 1) = 1
    rw [Matrix.sub_mul, Matrix.one_mul, Matrix.mul_sub, Matrix.mul_one]
    ext x y
    simp only [Matrix.sub_apply, Matrix.mul_apply, ones, B, Matrix.of_apply, one_mul,
      sum_const, card_univ, nsmul_eq_mul]
    calc
      _ = ((Fintype.card A : ℝ) - 1) * z - 1 + (1 : Matrix A A ℝ) x y := by ring
      _ = _ := by rw [eq, sub_self, zero_add]
  have r := Matrix.rank_mul_le_left (target A true) (B - 1)
  rw [inv, Matrix.rank_one] at r
  exact Nat.le_antisymm (target A true).rank_le_card_width r

abbrev Word (d : ℕ) := Fin d → Bool
abbrev Side (d : ℕ) := Fin d → Bool → Bool
def bit (a : Bool) : ℝ := if a then 1 else 0
def sign (a : Bool) : ℝ := if a then -1 else 1

variable {d t : ℕ}
def parity (x : Word d) := ∏ i, sign (x i)
def side (P : Side d) (x : Word d) := ∏ i, bit (P i (x i))

theorem parity_sq (x : Word d) : parity x * parity x = 1 := by
  unfold parity
  rw [← Finset.prod_mul_distrib]
  apply prod_eq_one
  intro i _
  cases h : x i <;> norm_num [sign]

theorem zero (hd : 0 < d) : (∑ x : Word d, parity x) = 0 := by
  unfold parity
  rw [← Fintype.prod_sum (κ := fun _ : Fin d => Bool) (fun _ a => sign a)]
  apply prod_eq_zero (mem_univ (⟨0,hd⟩ : Fin d))
  norm_num [Fintype.sum_bool, sign]

theorem box (P : Side d) : |∑ x, parity x * side P x| ≤ 1 := by
  simp only [parity, side, ← Finset.prod_mul_distrib]
  rw [← Fintype.prod_sum (κ := fun _ : Fin d => Bool) (fun i a => sign a * bit (P i a)),
    Finset.abs_prod]
  apply Finset.prod_le_one (fun _ _ => abs_nonneg _)
  intro i _
  rw [Fintype.sum_bool]
  cases h₁ : P i true <;> cases h₂ : P i false <;> norm_num [bit, sign]

theorem pairing (color : Bool) (hd : 0 < d) :
    |∑ x : Word d, ∑ y, parity x * parity y * target (Word d) color x y| = (2:ℝ)^d := by
  have diag (x : Word d) :
      (∑ y, parity x * parity y * (1 : Matrix (Word d) (Word d) ℝ) x y) = 1 := by
    simp [Matrix.one_apply, parity_sq]
  cases color
  · simp [target, diag, Word, Fintype.card_fun]
  · have row (x : Word d) :
        (∑ y, parity x * parity y * target (Word d) true x y) = -1 := by
      simp only [target, if_true, Matrix.sub_apply, ones, Matrix.of_apply, mul_sub, mul_one]
      rw [sum_sub_distrib, diag, ← mul_sum, zero hd, mul_zero, zero_sub]
    simp [row, Word, Fintype.card_fun]

variable (color : Bool) (P Q : Fin t → Side d) (c : Fin t → ℝ)

def Represents : Prop := ∀ x y, target (Word d) color x y =
  ∑ j, c j * side (P j) x * side (Q j) y

theorem support (hd : 0 < d) (h : Represents color P Q c) : 2^d ≤ t := by
  let U : Matrix (Word d) (Fin t) ℝ := Matrix.of fun x j => c j * side (P j) x
  let V : Matrix (Fin t) (Word d) ℝ := Matrix.of fun j y => side (Q j) y
  have fac : target (Word d) color = U * V := by
    ext x y
    rw [Matrix.mul_apply]
    exact h x y
  have card : Fintype.card (Word d) = 2^d := by simp [Word, Fintype.card_fun]
  have r := full (A := Word d) color (by rw [card]; exact one_lt_pow₀ (by decide) hd.ne')
  rw [fac, card] at r
  rw [← r]
  simpa using (Matrix.rank_mul_le_left U V).trans U.rank_le_card_width

theorem mass (hd : 0 < d) (h : Represents color P Q c) : (2:ℝ)^d ≤ ∑ j, |c j| := by
  let w (R : Side d) := ∑ x, parity x * side R x
  have eq : (∑ x : Word d, ∑ y, parity x * parity y * target (Word d) color x y) =
      ∑ j, c j * w (P j) * w (Q j) := by
    unfold Represents at h
    simp only [h, w, Finset.mul_sum, Finset.sum_mul]
    conv_lhs => rw [Finset.sum_comm]
    conv_rhs => rw [Finset.sum_comm]
    apply sum_congr rfl
    intro _ _
    conv_rhs => rw [Finset.sum_comm]
    apply sum_congr rfl
    intro _ _
    apply sum_congr rfl
    intro _ _
    ring
  rw [← pairing color hd, eq]
  refine (abs_sum_le_sum_abs _ _).trans ?_
  apply sum_le_sum
  intro j _
  rw [abs_mul, abs_mul]
  exact (mul_le_of_le_one_right (mul_nonneg (abs_nonneg _) (abs_nonneg _))
    (box (Q j))).trans (mul_le_of_le_one_right (abs_nonneg _) (box (P j)))

#print axioms full
#print axioms box
#print axioms pairing
#print axioms support
#print axioms mass
end LayerPrice
