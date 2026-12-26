import Mathlib.Data.Matrix.Rank
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-!
One restriction of a tagged answer. Coordinates are the two unassigned literal
values in each block. A mask on one side of a pair is any subset of Bool.
The same 2 by 2 matrix supplies the rank inverse and the mass witness.
-/
namespace TaggedPrice
open Finset

abbrev Word (d : ℕ) := Fin d → Bool
abbrev Mask := Bool → Bool
abbrev Side (d : ℕ) := Fin d → Mask

def val (b : Bool) : ℝ := if b then 1 else 0
def localD (a b : Bool) : ℝ := if a && b then 0 else 1
def localY (a b : Bool) : ℝ := if a && b then -1 else if a || b then 1 else 0

def tensor (d : ℕ) (f : Bool → Bool → ℝ) : Matrix (Word d) (Word d) ℝ :=
  Matrix.of fun x y => ∏ i, f (x i) (y i)

def side {d : ℕ} (P : Side d) (x : Word d) := ∏ i, val (P i (x i))

theorem contract (a b : Bool) :
    (∑ c : Bool, localD a c * localY c b) = if a = b then 1 else 0 := by
  cases a <;> cases b <;> norm_num [Fintype.sum_bool, localD, localY]

theorem inverse (d : ℕ) : tensor d localD * tensor d localY = 1 := by
  ext x y
  rw [Matrix.mul_apply, Matrix.one_apply]
  simp only [tensor, Matrix.of_apply, ← Finset.prod_mul_distrib]
  rw [← Fintype.prod_sum (κ := fun _ : Fin d => Bool)
    (fun i c => localD (x i) c * localY c (y i))]
  simp only [contract]
  by_cases h : x = y
  · subst y
    simp
  · rw [if_neg h]
    obtain ⟨i,hi⟩ := Function.ne_iff.mp h
    exact Finset.prod_eq_zero (mem_univ i) (if_neg hi)

variable {d t : ℕ} (P Q : Fin t → Side d) (c : Fin t → ℝ)

def Represents : Prop := ∀ x y : Word d,
    tensor d localD x y = ∑ j, c j * side (P j) x * side (Q j) y

theorem support (h : Represents P Q c) : 2^d ≤ t := by
  let U : Matrix (Word d) (Fin t) ℝ := Matrix.of fun x j => c j * side (P j) x
  let V : Matrix (Fin t) (Word d) ℝ := Matrix.of fun j y => side (Q j) y
  have fac : tensor d localD = U * V := by
    ext x y
    rw [Matrix.mul_apply]
    exact h x y
  have r := Matrix.rank_mul_le_left (tensor d localD) (tensor d localY)
  rw [inverse, Matrix.rank_one, fac] at r
  have cost := r.trans ((Matrix.rank_mul_le_left U V).trans U.rank_le_card_width)
  simpa [Word, Fintype.card_fun] using cost

theorem box (p q : Mask) :
    |∑ a, ∑ b, localY b a * (val (p a) * val (q b))| ≤ 1 := by
  rw [Fintype.sum_bool, Fintype.sum_bool, Fintype.sum_bool]
  cases h₁ : p true <;> cases h₂ : p false <;>
    cases h₃ : q true <;> cases h₄ : q false <;> norm_num [val, localY]

theorem productBox (p q : Side d) :
    |∑ x, ∑ y, tensor d localY y x * (side p x * side q y)| ≤ 1 := by
  let f (i : Fin d) (a b : Bool) := localY b a * (val (p i a) * val (q i b))
  have factor :
      (∏ i, ∑ a, ∑ b, f i a b) =
        ∑ x, ∑ y, tensor d localY y x * (side p x * side q y) := by
    rw [Fintype.prod_sum (κ := fun _ : Fin d => Bool) (fun i a => ∑ b, f i a b)]
    apply sum_congr rfl
    intro x _
    rw [Fintype.prod_sum (κ := fun _ : Fin d => Bool) (fun i b => f i (x i) b)]
    simp only [f, tensor, Matrix.of_apply, side, Finset.prod_mul_distrib]
  rw [← factor, Finset.abs_prod]
  exact Finset.prod_le_one (fun _ _ => abs_nonneg _) (fun i _ => box (p i) (q i))

theorem pairing (d : ℕ) :
    (∑ x : Word d, ∑ y, tensor d localY y x * tensor d localD x y) = (2:ℝ)^d := by
  have per (x : Word d) : (∑ y, tensor d localY y x * tensor d localD x y) = 1 := by
    simpa only [Matrix.mul_apply, Matrix.one_apply_eq, mul_comm] using
      congrArg (fun A => A x x) (inverse d)
  simp [per, Word, Fintype.card_fun]

theorem mass (h : Represents P Q c) : (2:ℝ)^d ≤ ∑ j, |c j| := by
  let m (j : Fin t) := ∑ x, ∑ y, tensor d localY y x * (side (P j) x * side (Q j) y)
  have price : (2:ℝ)^d = ∑ j, c j * m j := by
    rw [← pairing]
    unfold Represents at h
    simp only [h, m, Finset.mul_sum]
    conv_rhs =>
      rw [Finset.sum_comm]
    apply sum_congr rfl
    intro _ _
    conv_rhs => rw [Finset.sum_comm]
    apply sum_congr rfl
    intro _ _
    apply sum_congr rfl
    intro _ _
    ring
  rw [price]
  apply sum_le_sum
  intro j _
  calc
    c j * m j ≤ |c j * m j| := le_abs_self _
    _ = |c j| * |m j| := abs_mul _ _
    _ ≤ |c j| := mul_le_of_le_one_right (abs_nonneg _) (productBox (P j) (Q j))

#print axioms inverse
#print axioms support
#print axioms productBox
#print axioms mass

end TaggedPrice
