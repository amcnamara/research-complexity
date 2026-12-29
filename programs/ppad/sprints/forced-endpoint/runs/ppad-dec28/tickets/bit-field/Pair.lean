import Tensor

/- Support and mass of the 0/1 inner product bit. The model permits arbitrary
   real coefficients and all one-coordinate masks. Tensor.lean is the pinned
   repository source cited in costs.md. -/
namespace BitField
open TaggedPrice Finset

def signPair (a b : Bool) : ℝ := if a && b then -1 else 1
def signMatrix (d : ℕ) := tensor d signPair
noncomputable def answer {d : ℕ} (x y : Word d) : ℝ := (1 - signMatrix d x y) / 2

theorem rightInverse (d : ℕ) :
    signMatrix d * tensor d (fun a b => signPair a b / 2) = 1 := by
  have pair (a b : Bool) :
      (∑ c, signPair a c * (signPair c b / 2)) = if a = b then 1 else 0 := by
    cases a <;> cases b <;> norm_num [Fintype.sum_bool, signPair]
  ext x y
  rw [Matrix.mul_apply, Matrix.one_apply]
  simp only [signMatrix, tensor, Matrix.of_apply, ← Finset.prod_mul_distrib]
  rw [← Fintype.prod_sum (κ := fun _ : Fin d => Bool)
    (fun i c => signPair (x i) c * (signPair c (y i) / 2))]
  simp only [pair]
  by_cases h : x = y
  · subst y
    simp
  · rw [if_neg h]
    obtain ⟨i, hi⟩ := Function.ne_iff.mp h
    exact Finset.prod_eq_zero (mem_univ i) (if_neg hi)

variable {d t : ℕ} (P Q : Fin t → Side d) (c : Fin t → ℝ)
def Exact : Prop := ∀ x y, answer x y = ∑ j, c j * (side (P j) x * side (Q j) y)

theorem count (h : Exact P Q c) : 2^d ≤ t + 1 := by
  let U : Matrix (Word d) (Option (Fin t)) ℝ := Matrix.of
    fun x j => j.elim 1 fun i => -2 * c i * side (P i) x
  let V : Matrix (Option (Fin t)) (Word d) ℝ := Matrix.of
    fun j y => j.elim 1 fun i => side (Q i) y
  have fac : signMatrix d = U * V := by
    ext x y
    rw [Matrix.mul_apply, Fintype.sum_option]
    simp only [U, V, Matrix.of_apply, Option.elim, one_mul]
    have hx : signMatrix d x y = 1 + -2 * answer x y := by unfold answer; ring
    rw [hx, h, Finset.mul_sum]
    apply congrArg (1 + ·)
    apply sum_congr rfl
    intro i _
    ring
  have r := Matrix.rank_mul_le_left (signMatrix d)
    (tensor d (fun a b => signPair a b / 2))
  rw [rightInverse, Matrix.rank_one, fac] at r
  have price := r.trans ((Matrix.rank_mul_le_left U V).trans U.rank_le_card_width)
  simpa [Word, Fintype.card_fun] using price

theorem pairProduct (d : ℕ) (f : Bool → Bool → ℝ) :
    (∑ x, ∑ y, tensor d localY y x * tensor d f x y) =
      (∑ a, ∑ b, localY b a * f a b)^d := by
  let g (i : Fin d) (a b : Bool) := localY b a * f a b
  have h : (∏ i, ∑ a, ∑ b, g i a b) =
      ∑ x, ∑ y, tensor d localY y x * tensor d f x y := by
    rw [Fintype.prod_sum (κ := fun _ : Fin d => Bool) (fun i a => ∑ b, g i a b)]
    apply sum_congr rfl
    intro x _
    rw [Fintype.prod_sum (κ := fun _ : Fin d => Bool) (fun i b => g i (x i) b)]
    simp only [g, tensor, Matrix.of_apply, Finset.prod_mul_distrib]
  rw [← h]
  simp [g]

theorem witness (d : ℕ) :
    (∑ x, ∑ y, tensor d localY y x * answer x y) = (1 - (3:ℝ)^d) / 2 := by
  have total : (∑ x, ∑ y, tensor d localY y x) = 1 := by
    have h := pairProduct d (fun _ _ => 1)
    have one : tensor d (fun _ _ => 1) = Matrix.of (fun _ _ => (1:ℝ)) := by
      ext
      simp [tensor]
    rw [one] at h
    conv_rhs at h => norm_num [Fintype.sum_bool, localY]
    simpa only [Matrix.of_apply, mul_one] using h
  have big : (∑ x, ∑ y, tensor d localY y x * signMatrix d x y) = (3:ℝ)^d := by
    unfold signMatrix
    rw [pairProduct]
    norm_num [Fintype.sum_bool, localY, signPair]
  simp only [answer, div_eq_mul_inv, ← mul_assoc, mul_sub, mul_one, ← Finset.sum_mul,
    Finset.sum_sub_distrib, big, total]

theorem weight (h : Exact P Q c) : ((3:ℝ)^d - 1) / 2 ≤ ∑ j, |c j| := by
  let m (j : Fin t) := ∑ x, ∑ y, tensor d localY y x * (side (P j) x * side (Q j) y)
  have price : ((3:ℝ)^d - 1) / 2 = ∑ j, -c j * m j := by
    rw [show ((3:ℝ)^d - 1) / 2 = -((1 - (3:ℝ)^d) / 2) by ring, ← witness]
    unfold Exact at h
    simp only [h, m, Finset.mul_sum, ← Finset.sum_neg_distrib]
    conv_rhs => rw [Finset.sum_comm]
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
    -c j * m j ≤ |-c j * m j| := le_abs_self _
    _ = |c j| * |m j| := by rw [abs_mul, abs_neg]
    _ ≤ |c j| := mul_le_of_le_one_right (abs_nonneg _) (productBox (P j) (Q j))

#print axioms count
#print axioms weight
end BitField
