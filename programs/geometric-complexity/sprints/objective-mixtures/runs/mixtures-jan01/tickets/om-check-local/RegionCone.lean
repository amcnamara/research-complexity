import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.LinearAlgebra.AffineSpace.AffineSubspace.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Checks for the local cone on the prescribed mixture simplex.
    All indices in the equations here start at zero. -/
namespace RegionCone
open Finset

/-- A coordinate of an affine residual identity, or a comparison with
    zero, extends from any set spanning the winning region. -/
theorem onSpan {V : Type*} [AddCommGroup V] [Module ℝ V]
    (f : V →ᵃ[ℝ] ℝ) (S : Set V) (h : ∀ x ∈ S, f x = 0)
    (x : V) (hx : x ∈ affineSpan ℝ S) : f x = 0 := by
  refine affineSpan_induction (p := fun z => f z = 0) hx h ?_
  intro c u v w hu hv hw
  rw [f.map_vadd, map_smul, f.linearMap_vsub, hu, hv, hw]
  simp

/-- R is the scalar residual on one target word. Y is the dot product
    with an integer direction. Z is the cumulative column value before
    division by the common positive scale. -/
theorem telescope (h : ℕ) (A R Y Z P q : ℕ → ℝ) (C : ℝ)
    (p0 : P 0 = 1) (pos : ∀ i ≤ h, 0 < P i)
    (prodStep : ∀ i < h, P (i+1) = q i * P i)
    (res : ∀ i < h, R (i+1) = q i * R i - A i * Y i)
    (dir : ∀ i < h, Z (i+1) = Y i + C * q i * Z i)
    (z0 : Z 0 = 0) (last : A h = 0) (done : R h = 0) :
    (∑ i ∈ range h, ((A i - C*A (i+1))/P (i+1)) * Z (i+1)) = R 0 := by
  let f (i : ℕ) := (R i + C * A i * Z i) / P i
  have step (i : ℕ) (hi : i ∈ range h) :
      ((A i - C*A (i+1))/P (i+1)) * Z (i+1) = f i - f (i+1) := by
    have u := mem_range.mp hi
    have v := (pos i u.le).ne'
    have w := (pos (i+1) u).ne'
    dsimp [f]
    field_simp
    rw [prodStep i u, res i u, dir i u]
    ring
  rw [sum_congr rfl step, sum_range_sub']
  simp [f, z0, p0, last, done]

/-- The same word at one witness row fixes the sign on the whole region.
    If the previous column is zero then the scalar residual is nonnegative.
    A negative integer reading would make the next residual too large.
    Once positive the column stays at least one. -/
theorem advance (a r r' q C H z z' : ℝ) (y : ℤ)
    (hq : 1 ≤ q) (hh : 0 ≤ H) (hc : H+1 ≤ C)
    (ha : 0 < a) (hr : r' = q*r - a*y) (small : r' < a)
    (hz : z' = (y : ℝ) + C*q*z) (bound : -H*q ≤ (y : ℝ))
    (prev : (z = 0 ∧ 0 ≤ r) ∨ 1 ≤ z) :
    ((z' = 0 ∧ 0 ≤ r') ∨ 1 ≤ z') ∧ (0 < z → 1 ≤ z') := by
  rcases prev with ⟨hz0, hr0⟩ | hpos
  · have nneg := mul_nonneg (show 0 ≤ q by linarith) hr0
    have sy : 0 ≤ y := by
      by_contra! bad
      have h1 : (y : ℝ) ≤ -1 := by exact_mod_cast (show y ≤ -1 by omega)
      linarith [mul_le_mul_of_nonneg_left h1 ha.le]
    refine ⟨?_, fun hyp => False.elim (by linarith)⟩
    rw [hz0, mul_zero, add_zero] at hz
    rcases eq_or_lt_of_le sy with hy | hy
    · left
      subst y
      simp only [Int.cast_zero, mul_zero, sub_zero] at hr hz
      exact ⟨hz, hr ▸ nneg⟩
    · right
      rw [hz]
      exact_mod_cast (show 1 ≤ y by omega)
  · have big : 1 ≤ z' := by
      have hC := mul_le_mul_of_nonneg_right hc (show 0 ≤ q by linarith)
      have hp : 0 ≤ C*q := mul_nonneg (by linarith) (by linarith)
      linarith [mul_le_mul_of_nonneg_left hpos hp]
    exact ⟨Or.inr big, fun _ => big⟩

/-- Nonnegative row weights and column values at every level, with
    persistence of strict column positivity from any earlier level. -/
theorem cone (h : ℕ) (A R Z P q : ℕ → ℝ) (Y : ℕ → ℤ) (C H : ℝ)
    (hh : 0 ≤ H) (hc : H+1 ≤ C)
    (pos : ∀ i < h, 0 < P (i+1))
    (hq : ∀ i < h, 1 ≤ q i)
    (strong : ∀ i < h, 0 < A i)
    (res : ∀ i < h, R (i+1) = q i * R i - A i * Y i)
    (small : ∀ i < h, R (i+1) < A i)
    (dir : ∀ i < h, Z (i+1) = (Y i : ℝ) + C * q i * Z i)
    (bound : ∀ i < h, -H*q i ≤ (Y i : ℝ))
    (z0 : Z 0 = 0) (r0 : 0 ≤ R 0)
    (B : ℕ → ℝ) (weak : ∀ i < h, C*B (i+1) ≤ B i) :
    (∀ i < h, 0 ≤ (B i - C*B (i+1))/P (i+1) ∧ 0 ≤ Z (i+1)) ∧
    (∀ i j, i ≤ j → j ≤ h → 0 < Z i → 0 < Z j) := by
  have invariant (i : ℕ) (hi : i ≤ h) :
      (Z i = 0 ∧ 0 ≤ R i) ∨ 1 ≤ Z i := by
    induction i with
    | zero => exact Or.inl ⟨z0, r0⟩
    | succ i ih =>
      exact (advance _ _ _ _ _ _ _ _ _ (hq i hi) hh hc (strong i hi)
        (res i hi) (small i hi) (dir i hi) (bound i hi) (ih (by omega))).1
  constructor
  · intro i hi
    refine ⟨div_nonneg (sub_nonneg.mpr (weak i hi)) (pos i hi).le, ?_⟩
    rcases invariant (i+1) hi with h0 | h1
    · exact h0.1.ge
    · linarith
  · intro i j hij hj hp
    induction j, hij using Nat.le_induction with
    | base => exact hp
    | succ j _ ih =>
      have keep := (advance _ _ _ _ _ _ _ _ _ (hq j hj) hh hc (strong j hj)
        (res j hj) (small j hj) (dir j hj) (bound j hj)
        (invariant j (by omega))).2 (ih (by omega))
      linarith

/-- Two rows with crossed zeros cannot use the same list of generators
    with increasing positive supports. -/
theorem cross {ι : Type*} [LinearOrder ι] (T : Finset ι)
    (a b x y : ι → ℝ)
    (ha : ∀ i ∈ T, 0 ≤ a i) (hb : ∀ i ∈ T, 0 ≤ b i)
    (hx : ∀ i ∈ T, 0 ≤ x i) (hy : ∀ i ∈ T, 0 ≤ y i)
    (px : ∀ i ∈ T, ∀ j ∈ T, i ≤ j → 0 < x i → 0 < x j)
    (py : ∀ i ∈ T, ∀ j ∈ T, i ≤ j → 0 < y i → 0 < y j)
    (ax : 0 < ∑ i ∈ T, a i * x i) (byy : 0 < ∑ i ∈ T, b i * y i) :
    (0 < ∑ i ∈ T, a i * y i) ∨ (0 < ∑ i ∈ T, b i * x i) := by
  have findTerm (f : ι → ℝ) (h : 0 < ∑ i ∈ T, f i) : ∃ i ∈ T, 0 < f i := by
    by_contra! bad
    exact (not_le_of_gt h) (sum_nonpos bad)
  obtain ⟨i, hi, ui⟩ := findTerm (fun i => a i * x i) ax
  obtain ⟨j, hj, uj⟩ := findTerm (fun j => b j * y j) byy
  rcases le_total i j with h | h
  · right
    exact sum_pos' (fun l hl => mul_nonneg (hb l hl) (hx l hl))
      ⟨j, hj, mul_pos (pos_of_mul_pos_left uj (hy j hj))
        (px i hi j hj h (pos_of_mul_pos_right ui (ha i hi)))⟩
  · left
    exact sum_pos' (fun l hl => mul_nonneg (ha l hl) (hy l hl))
      ⟨i, hi, mul_pos (pos_of_mul_pos_left ui (hx i hi))
        (py j hj i hi h (pos_of_mul_pos_right uj (hb j hj)))⟩

#print axioms onSpan
#print axioms telescope
#print axioms advance
#print axioms cone
#print axioms cross
end RegionCone
