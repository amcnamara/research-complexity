import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Unnormalized spectral inequality for one sign character. The hypotheses
are a sign-reversing table permutation for each pair of different address
patterns, and a bound on the number of rows in one address fiber.
-/
namespace Signs
open Finset

variable {X Y A : Type} [Fintype X] [Fintype Y]
variable (R : X → Y → ℝ) (addr : X → A)
variable (unit : ∀ x y, R x y ^ 2 = 1)
variable (flip : ∀ x z, addr x ≠ addr z → ∃ e : Y ≃ Y,
  ∀ y, R x (e y) * R z (e y) = -(R x y * R z y))

omit [Fintype X] in
include flip in
theorem orthogonal (x z : X) (hne : addr x ≠ addr z) :
    ∑ y, R x y * R z y = 0 := by
  obtain ⟨e,h⟩ := flip x z hne
  have hz := Fintype.sum_equiv e (fun y => -(R x y * R z y))
    (fun y => R x y * R z y) (fun y => (h y).symm)
  rw [sum_neg_distrib] at hz
  linarith

variable [DecidableEq A]
variable {b : ℝ} (fiber : ∀ x, ∑ z, (if addr x = addr z then (1 : ℝ) else 0) ≤ b)

include unit flip fiber in
theorem gram (x : X) :
    ∑ z, |∑ y, R x y * R z y| ≤ b * Fintype.card Y := by
  calc
    _ ≤ ∑ z, (if addr x = addr z then (1 : ℝ) else 0) * Fintype.card Y := by
      apply sum_le_sum
      intro z _
      split
      · rw [one_mul]
        refine (abs_sum_le_sum_abs _ _).trans ?_
        have he : ∀ (u : X) (y : Y), |R u y| = 1 := by
          intro u y
          have hs := unit u y
          have ht := abs_nonneg (R u y)
          nlinarith [sq_abs (R u y)]
        simp [abs_mul, he]
      · rename_i h
        rw [orthogonal R addr flip x z h]
        simp
    _ ≤ _ := by
      rw [← sum_mul]
      exact mul_le_mul_of_nonneg_right (fiber x) (Nat.cast_nonneg _)

variable (u : X → ℝ) (v : Y → ℝ)
variable (hu : ∀ x, |u x| ≤ 1) (hv : ∀ y, |v y| ≤ 1)

include unit flip fiber hu in
theorem energy :
    (∑ y, (∑ x, u x * R x y)^2) ≤
    Fintype.card X * (b * Fintype.card Y) := by
  calc
    _ = ∑ x, ∑ z, u x * u z * ∑ y, R x y * R z y := by
      simp_rw [pow_two, sum_mul_sum]
      rw [sum_comm]
      apply sum_congr rfl
      intro x _
      rw [sum_comm]
      apply sum_congr rfl
      intro z _
      rw [mul_sum]
      apply sum_congr rfl
      intro y _
      ring
    _ ≤ ∑ _x : X, b * Fintype.card Y := by
      apply sum_le_sum
      intro x _
      refine le_trans ?_ (gram R addr unit flip fiber x)
      apply sum_le_sum
      intro z _
      refine le_trans (le_abs_self _) ?_
      rw [abs_mul, abs_mul]
      have hm : |u x| * |u z| ≤ 1 := by
        simpa using mul_le_mul (hu x) (hu z) (abs_nonneg (u z)) zero_le_one
      exact mul_le_of_le_one_left (abs_nonneg _) hm
    _ = _ := by simp

include unit flip fiber hu hv in
theorem correlation :
    (∑ y, v y * ∑ x, u x * R x y)^2 ≤
    Fintype.card Y * (Fintype.card X * (b * Fintype.card Y)) := by
  have hv2 : ∑ y, v y ^ 2 ≤ (Fintype.card Y : ℝ) := by
    calc
      _ ≤ ∑ _y : Y, (1 : ℝ) := by
        apply sum_le_sum
        intro y _
        rw [← sq_abs]
        simpa [pow_two] using mul_le_mul (hv y) (hv y) (abs_nonneg (v y)) zero_le_one
      _ = _ := by simp
  refine (sum_mul_sq_le_sq_mul_sq univ v (fun y => ∑ x, u x * R x y)).trans ?_
  exact mul_le_mul hv2 (energy R addr unit flip fiber u hu)
    (sum_nonneg fun _ _ => sq_nonneg _) (Nat.cast_nonneg _)

section Gadget
variable {I : Type} [Fintype I] [DecidableEq I]

abbrev Tables (I : Type) := I → Bool → Bool

def toggle (i : I) (a : Bool) (y : Tables I) : Tables I :=
  fun j b => if j = i ∧ b = a then !(y j b) else y j b

def swapCell (i : I) (a : Bool) : Tables I ≃ Tables I :=
  { toFun := toggle i a
    invFun := toggle i a
    left_inv := by intro y; funext j b; simp [toggle]; split <;> simp
    right_inv := by intro y; funext j b; simp [toggle]; split <;> simp }

noncomputable def readSign (x : I → Bool) (y : Tables I) :=
  ∏ i, if y i (x i) then (-1 : ℝ) else 1

omit [DecidableEq I] in
theorem signUnit (x : I → Bool) (y : Tables I) : readSign x y ^ 2 = 1 := by
  rw [readSign, ← prod_pow]
  apply prod_eq_one
  intro i _
  split <;> norm_num

theorem signFlip (x z : I → Bool) (h : x ≠ z) :
    ∃ e : Tables I ≃ Tables I, ∀ y,
      readSign x (e y) * readSign z (e y) = -(readSign x y * readSign z y) := by
  obtain ⟨i,hi⟩ : ∃ i, x i ≠ z i := by
    by_contra h'
    exact h (funext fun j => by_contra fun hx => h' ⟨j,hx⟩)
  refine ⟨swapCell i (x i), ?_⟩
  intro y
  have hz : readSign z (swapCell i (x i) y) = readSign z y := by
    apply prod_congr rfl
    intro j _
    by_cases hj : j = i
    · subst j
      simp [swapCell, toggle, Ne.symm hi]
    · simp [swapCell, toggle, hj]
  have hx : readSign x (swapCell i (x i) y) = -readSign x y := by
    unfold readSign
    rw [← mul_prod_erase _ _ (mem_univ i), ← mul_prod_erase _ (fun j => if y j (x j) then (-1 : ℝ) else 1) (mem_univ i)]
    rw [← neg_mul]
    congr 1
    · cases he : y i (x i) <;> simp [swapCell, toggle, he]
    · apply prod_congr rfl
      intro j hj
      simp [swapCell, toggle, (mem_erase.mp hj).1]
  rw [hz, hx, neg_mul]

/-- Take I to be the kt addresses of the character. Unused inputs can
    be fixed arbitrarily, since the factors are arbitrary bounded functions. -/
theorem indexBound (f : (I → Bool) → ℝ) (g : Tables I → ℝ)
    (hf : ∀ x, |f x| ≤ 1) (hg : ∀ y, |g y| ≤ 1) :
    (∑ y, g y * ∑ x, f x * readSign x y)^2 ≤
      Fintype.card (Tables I) * ((2:ℝ)^Fintype.card I * Fintype.card (Tables I)) := by
  have h : ∀ x : I → Bool, ∑ z, (if id x = id z then (1 : ℝ) else 0) ≤ 1 :=
    fun _ => by simp
  have h' := correlation readSign id signUnit signFlip h f g hf hg
  simpa [Fintype.card_fun] using h'
end Gadget

#print axioms signFlip
#print axioms indexBound
#print axioms orthogonal
#print axioms gram
#print axioms energy
#print axioms correlation
end Signs
