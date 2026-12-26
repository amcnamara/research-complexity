import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Real.Basic
import Mathlib.Tactic

/-! Three independent, possibly signed, normalized laws and one finite
real list. Coefficients are fixed before specializing any of the inputs. -/

namespace ThreeBlocks
open Finset

structure Law (X : Type*) [Fintype X] where
  w : X → ℝ
  norm : ∑ x, w x = 1

variable {J X Y Z : Type*} [Fintype J] [Fintype X] [Fintype Y] [Fintype Z]

noncomputable def mean (a : Law X) (f : X → ℝ) : ℝ := ∑ x, a.w x * f x

theorem applyLaw (a : Law X) (c : J → ℝ) (f : J → X → ℝ)
    (h : ∀ x, ∑ j, c j * f j x = 1) :
    ∑ j, c j * mean a (f j) = 1 := by
  simp only [mean, mul_sum]
  rw [sum_comm, ← a.norm]
  refine sum_congr rfl fun x _ => ?_
  calc
    _ = ∑ j, a.w x * (c j * f j x) := sum_congr rfl fun _ _ => by ring
    _ = _ := by rw [← mul_sum, h, mul_one]

theorem productLaw (a : Law X) (b : Law Y) (d : Law Z)
    (c : J → ℝ) (f : J → X → ℝ) (g : J → Y → ℝ) (h : J → Z → ℝ)
    (identity : ∀ x y z, ∑ j, c j * f j x * g j y * h j z = 1) :
    ∑ j, c j * (mean a (f j) * mean b (g j) * mean d (h j)) = 1 := by
  have hx : ∀ y z, ∑ j, (c j * g j y * h j z) * mean a (f j) = 1 := by
    intro y z
    apply applyLaw a (fun j => c j * g j y * h j z) f
    intro x
    exact (sum_congr rfl (fun j _ => show c j * g j y * h j z * f j x =
      c j * f j x * g j y * h j z by ring)).trans (identity x y z)
  have hy : ∀ z, ∑ j, (c j * mean a (f j) * h j z) * mean b (g j) = 1 := by
    intro z
    apply applyLaw b (fun j => c j * mean a (f j) * h j z) g
    intro y
    refine Eq.trans ?_ (hx y z)
    exact sum_congr rfl fun j _ => by ring
  refine Eq.trans ?_ (applyLaw d (fun j => c j * mean a (f j) * mean b (g j)) h ?_)
  · exact sum_congr rfl fun j _ => by ring
  · intro z
    refine Eq.trans ?_ (hy z)
    exact sum_congr rfl fun j _ => by ring

theorem parityPrice (x : ℝ) (k p n : ℕ) (h : |x| * 2^n ≤ 2^k) :
    |x / 2^(k+p)| * 2^n ≤ 1 / 2^p := by
  rw [abs_div, abs_of_pos (by positivity : 0 < (2:ℝ)^(k+p)), div_mul_eq_mul_div, pow_add]
  rw [div_le_div_iff₀ (by positivity) (by positivity), one_mul]
  exact mul_le_mul_of_nonneg_right h (by positivity)

theorem price (x y z : ℝ) (n : ℕ) (hx : |x| ≤ 1) (hy : |y| ≤ 1) (hz : |z| ≤ 1)
    (hit : |x| * 2^n ≤ 1 ∨ |y| * 2^n ≤ 1 ∨ |z| * 2^n ≤ 1) :
    |x*y*z| * 2^n ≤ 1 := by
  rw [abs_mul, abs_mul]
  rcases hit with h | h | h
  · rw [show |x| * |y| * |z| * 2^n = |x| * 2^n * |y| * |z| by ring]
    exact mul_le_one₀ (mul_le_one₀ h (abs_nonneg _) hy) (abs_nonneg _) hz
  · rw [show |x| * |y| * |z| * 2^n = |y| * 2^n * |x| * |z| by ring]
    exact mul_le_one₀ (mul_le_one₀ h (abs_nonneg _) hx) (abs_nonneg _) hz
  · rw [show |x| * |y| * |z| * 2^n = |z| * 2^n * |x| * |y| by ring]
    exact mul_le_one₀ (mul_le_one₀ h (abs_nonneg _) hx) (abs_nonneg _) hy

theorem mass (a : Law X) (b : Law Y) (d : Law Z)
    (c : J → ℝ) (f : J → X → ℝ) (g : J → Y → ℝ) (h : J → Z → ℝ) (n : ℕ)
    (identity : ∀ x y z, ∑ j, c j * f j x * g j y * h j z = 1)
    (ha : ∀ j, |mean a (f j)| ≤ 1)
    (hb : ∀ j, |mean b (g j)| ≤ 1)
    (hd : ∀ j, |mean d (h j)| ≤ 1)
    (hit : ∀ j, |mean a (f j)| * 2^n ≤ 1 ∨
      |mean b (g j)| * 2^n ≤ 1 ∨ |mean d (h j)| * 2^n ≤ 1) :
    (2:ℝ)^n ≤ ∑ j, |c j| := by
  let v := fun j => mean a (f j) * mean b (g j) * mean d (h j)
  have ev : ∑ j, c j * v j = 1 := productLaw a b d c f g h identity
  calc
    _ = |∑ j, c j * v j| * 2^n := by rw [ev, abs_one, one_mul]
    _ ≤ (∑ j, |c j * v j|) * 2^n :=
      mul_le_mul_of_nonneg_right (abs_sum_le_sum_abs _ _) (by positivity)
    _ ≤ _ := by
      rw [sum_mul]
      refine sum_le_sum fun j _ => ?_
      rw [abs_mul, mul_assoc]
      exact mul_le_of_le_one_right (abs_nonneg _)
        (price _ _ _ n (ha j) (hb j) (hd j) (hit j))

#print axioms applyLaw
#print axioms productLaw
#print axioms parityPrice
#print axioms price
#print axioms mass

end ThreeBlocks
