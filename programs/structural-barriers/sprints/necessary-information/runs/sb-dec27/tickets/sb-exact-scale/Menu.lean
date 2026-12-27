import Omissions
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Series
import Mathlib.Analysis.SpecialFunctions.Log.Basic

/-! Exponential moments of the reflected array. The selector can depend
on D. Only the menu of reader functions has to be fixed. -/
noncomputable section
namespace Padding
open Finset Real

variable {I : Type} [Fintype I] [DecidableEq I]

lemma step (x y h : ℝ) (hy : |y| ≤ 4) :
    exp (h * (y + x)) + exp (h * (-y + x)) ≤ 2 * exp (8*h^2) * exp (h*x) := by
  have hs : y ^ 2 ≤ 16 := by
    rcases abs_le.mp hy with ⟨l,r⟩
    nlinarith only [mul_nonneg (sub_nonneg.mpr r) (sub_nonneg.mpr l)]
  have goal : cosh (h*y) ≤ exp (8*h^2) := by
    refine (cosh_le_exp_half_sq _).trans (exp_le_exp.mpr ?_)
    rw [mul_pow]
    linarith only [mul_le_mul_of_nonneg_left hs (sq_nonneg h)]
  rw [cosh_eq] at goal
  rw [mul_add, mul_add, mul_neg, exp_add, exp_add, ← add_mul]
  exact mul_le_mul_of_nonneg_right (by linarith only [goal]) (exp_pos _).le

theorem moment (d : Cube I → ℝ) (hd : ∀ x, |d x| ≤ 1) (B C : Cube I)
    (s : Finset I) (h : ℝ) :
    avg (fun D => exp (h * ∑ i ∈ s, term d B C i D)) ≤ exp (8 * s.card * h^2) := by
  induction s using Finset.induction_on with
  | empty => simp
  | @insert i s hi ih =>
    let f := fun D => exp (h * ∑ j ∈ insert i s, term d B C j D)
    let g := fun D => exp (h * ∑ j ∈ s, term d B C j D)
    obtain ⟨e, neg, fix⟩ := reflect d B C i
    have point (D : Cube I) : f D + f (e D) ≤ 2 * exp (8*h^2) * g D := by
      have eq : (∑ j ∈ s, term d B C j (e D)) = ∑ j ∈ s, term d B C j D :=
        sum_congr rfl fun j hj => fix j (fun hji => hi (hji ▸ hj)) D
      dsimp only [f,g]
      rw [sum_insert hi, sum_insert hi, neg, eq]
      exact step _ _ _ (term_le d hd B C i D)
    have bound := mono point
    have perm : avg (fun D => f (e D)) = avg f := by
      unfold avg
      rw [Equiv.sum_comp e f]
    rw [add, perm, scale] at bound
    change avg f ≤ _
    rw [card_insert_of_not_mem hi, Nat.cast_add, Nat.cast_one,
      show 8 * ((s.card : ℝ) + 1) * h^2 = 8*h^2 + 8*s.card*h^2 by ring, exp_add]
    refine le_trans ?_ (mul_le_mul_of_nonneg_left ih (exp_pos _).le)
    change avg f ≤ exp (8*h^2) * avg g
    linarith only [bound]

variable {M : Type} [Fintype M]

theorem menu (d : M → Cube I → ℝ) (hd : ∀ b x, |d b x| ≤ 1)
    (choice : Cube I → M) (B C : Cube I) (q : ℕ) (hq : Fintype.card M ≤ 2^q)
    (h : ℝ) :
    h * avg (fun D => ∑ i, term (d (choice D)) B C i D)
      ≤ q * log 2 + 8 * Fintype.card I * h^2 := by
  let f := fun b D => exp (h * ∑ i, term (d b) B C i D)
  let score := fun D => ∑ i, term (d (choice D)) B C i D
  let z : ℝ := 8 * Fintype.card I * h^2
  let cost : ℝ := q * log 2 + z
  have bound : avg (fun D => exp (h * score D)) ≤ exp cost := by
    calc
      _ ≤ avg (fun D => ∑ b, f b D) := by
        apply mono
        intro D
        exact single_le_sum (f := fun b => f b D) (fun b _ => (exp_pos _).le)
          (mem_univ (choice D))
      _ = ∑ b, avg (f b) := series univ f
      _ ≤ ∑ _b : M, exp z := by
        apply sum_le_sum
        intro b _
        simpa only [f, z, card_univ] using moment (d b) (hd b) B C univ h
      _ ≤ exp cost := by
        dsimp only [cost]
        rw [sum_const, card_univ, nsmul_eq_mul, exp_add, exp_nat_mul, exp_log (by norm_num : (0:ℝ) < 2)]
        exact mul_le_mul_of_nonneg_right (by exact_mod_cast hq) (exp_pos _).le
  have tangent (D : Cube I) :
      exp cost * (h * score D - cost + 1) ≤ exp (h * score D) := by
    apply le_trans (mul_le_mul_of_nonneg_left (add_one_le_exp _) (exp_pos cost).le)
    rw [← exp_add, add_sub_cancel]
  have main := (mono tangent).trans bound
  rw [scale, add, sub, scale, const, const] at main
  have lhs := le_of_mul_le_mul_left (main.trans_eq (mul_one _).symm) (exp_pos cost)
  change h * avg score ≤ cost
  linarith only [lhs]

#print axioms moment
#print axioms menu
end Padding
