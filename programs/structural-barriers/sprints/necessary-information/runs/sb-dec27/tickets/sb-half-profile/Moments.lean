import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
The finite moment argument for (4) in half.md.
S ranges over masks, X over addresses, J over individual digits.
w s x is the Walsh sign at x, and v j s the sign of membership of j.
-/
namespace HalfMoments
open Finset
variable {X S J : Type} [Fintype X] [Fintype S] [Fintype J]

def mass (w : S → X → ℝ) (H : X → X → ℝ) (s : S) :=
  ∑ x, ∑ y, H x y ^ 2 * (w s x * w s y)

def sizeSign (v : J → S → ℝ) (s : S) := ∑ j, v j s

theorem expand (w : S → X → ℝ) (H : X → X → ℝ) (u : S → ℝ) :
    ∑ s, u s * mass w H s =
      ∑ x, ∑ y, H x y ^ 2 * (∑ s, u s * w s x * w s y) := by
  simp only [mass, mul_sum]
  rw [sum_comm]
  refine sum_congr rfl fun x _ => ?_
  rw [sum_comm]
  exact sum_congr rfl fun y _ => sum_congr rfl fun s _ => by ring

theorem diagonal_sum [DecidableEq X] (w : S → X → ℝ) (H : X → X → ℝ)
    (orth : ∀ x y, ∑ s, w s x * w s y = if x = y then (Fintype.card S : ℝ) else 0) :
    ∑ s, mass w H s = (Fintype.card S : ℝ) * ∑ x, H x x ^ 2 := by
  have he := expand w H (fun _ => 1)
  simp only [one_mul, orth] at he
  rw [he, mul_sum]
  refine sum_congr rfl fun x _ => ?_
  simp [mul_ite, mul_comm]

theorem shifted (w : S → X → ℝ) (H : X → X → ℝ) (u : S → ℝ)
    (gram : ∀ x y, 0 ≤ ∑ s, w s x * w s y)
    (closure : ∀ x, ∃ y, ∀ s, u s * w s x = w s y) :
    0 ≤ ∑ s, u s * mass w H s := by
  rw [expand]
  refine sum_nonneg fun x _ => ?_
  obtain ⟨z, hz⟩ := closure x
  refine sum_nonneg fun y _ => mul_nonneg (sq_nonneg _) ?_
  simp only [hz]
  exact gram z y

theorem moments (w : S → X → ℝ) (H : X → X → ℝ) (v : J → S → ℝ)
    (gram : ∀ x y, 0 ≤ ∑ s, w s x * w s y)
    (closure : ∀ i x, ∃ y, ∀ s, v i s * w s x = w s y)
    (signs : ∀ i s, v i s * v i s = 1) :
    (0 ≤ ∑ s, sizeSign v s * mass w H s) ∧
    ((Fintype.card J : ℝ) * ∑ s, mass w H s ≤
      ∑ s, sizeSign v s ^ 2 * mass w H s) := by
  classical
  have pos (i j : J) : 0 ≤ ∑ s, v i s * v j s * mass w H s := by
    apply shifted w H (fun s => v i s * v j s) gram
    intro x
    obtain ⟨y, hy⟩ := closure j x
    obtain ⟨z, hz⟩ := closure i y
    exact ⟨z, fun s => by rw [mul_assoc, hy, hz]⟩
  constructor
  · simp only [sizeSign, sum_mul]
    rw [sum_comm]
    exact sum_nonneg fun i _ => shifted w H (v i) gram (closure i)
  · have he (s : S) : sizeSign v s ^ 2 * mass w H s =
        ∑ i, ∑ j, v i s * v j s * mass w H s := by
      simp only [sizeSign, pow_two, sum_mul, mul_sum]
      exact sum_comm
    simp_rw [he]
    rw [sum_comm]
    calc
      _ = ∑ _i : J, ∑ s, mass w H s := by simp
      _ ≤ _ := by
        refine sum_le_sum fun i _ => ?_
        rw [sum_comm]
        have h := single_le_sum (f := fun j => ∑ s, v i s * v j s * mass w H s)
          (fun j _ => pos i j) (mem_univ i)
        simpa only [signs, one_mul] using h

/-- On the interval [-B,B], z²+Bz is nonpositive up to 0,
at most 6B up to 3, and at most 2B² otherwise. -/
theorem step {z B f p : ℝ} (b : 0 ≤ B) (hf : 0 ≤ f) (hp : 0 ≤ p)
    (inc : 3 < z → f ≤ p) :
    z^2*f + B*(z*f) ≤ 6*B*f + 2*B^2*p +
        (if B < |z| then 2*z^2*f else 0) := by
  have g := mul_nonneg b hf
  have h := mul_nonneg (sq_nonneg B) hp
  split
  next he =>
    rcases lt_abs.mp he with h1 | h2
    · have t := mul_nonneg (sub_nonneg.mpr h1.le) (mul_nonneg (b.trans h1.le) hf)
      nlinarith only [t, g, h]
    · have t := mul_nonpos_of_nonneg_of_nonpos b
        (mul_nonpos_of_nonpos_of_nonneg (by linarith only [h2, b] : z ≤ 0) hf)
      nlinarith only [t, g, h, mul_nonneg (sq_nonneg z) hf]
  next he =>
    obtain ⟨lo, hi⟩ := abs_le.mp (not_lt.mp he)
    by_cases hz : z ≤ 0
    · have t := mul_nonpos_of_nonneg_of_nonpos (by linarith : 0 ≤ z+B)
        (mul_nonpos_of_nonpos_of_nonneg hz hf)
      nlinarith only [t, g, h]
    have pos := (not_le.mp hz).le
    have t := mul_nonneg (sub_nonneg.mpr hi) (mul_nonneg pos hf)
    by_cases hz3 : z ≤ 3
    · nlinarith only [t, h, mul_nonneg (sub_nonneg.mpr hz3) g]
    · have s := mul_nonneg (sq_nonneg B) (sub_nonneg.mpr (inc (not_le.mp hz3)))
      nlinarith only [t, s, g, mul_nonneg (sub_nonneg.mpr hi) g]

theorem central_mass (z F low : S → ℝ) (a B : ℝ) (b : 0 ≤ B)
    (hf : ∀ s, 0 ≤ F s) (hp : ∀ s, 0 ≤ low s)
    (inc : ∀ s, 3 < z s → F s ≤ low s)
    (first : 0 ≤ ∑ s, z s * F s)
    (second : a * ∑ s, F s ≤ ∑ s, z s ^ 2 * F s) :
    (a-6*B) * ∑ s, F s ≤ 2*B^2 * ∑ s, low s +
      ∑ s, if B < |z s| then 2*z s^2*F s else 0 := by
  have h := sum_le_sum (s := univ) fun i _ => step b (hf i) (hp i) (inc i)
  simp only [sum_add_distrib, ← mul_sum] at h
  linarith only [h, second, mul_nonneg b first]

#print axioms diagonal_sum
#print axioms moments
#print axioms central_mass
end HalfMoments
