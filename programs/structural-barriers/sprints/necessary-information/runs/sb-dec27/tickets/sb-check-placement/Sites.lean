import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Any Boolean reader restricted to one block has a short list of sites
with a large mean change on forcing the bit. All other blocks are fixed. -/
namespace Sites
open Finset
noncomputable section
variable {R : Type*} [Fintype R] [DecidableEq R]

def bit (i : R) (x : R → Bool) : ℝ := if x i then 1 else -1
def setBit (i : R) (b : Bool) (x : R → Bool) : R → Bool :=
  fun j => if j = i then b else x j

def flip (i : R) : (R → Bool) ≃ (R → Bool) where
  toFun x := setBit i (!(x i)) x
  invFun x := setBit i (!(x i)) x
  left_inv x := by ext j; by_cases h : j = i <;> simp [setBit, h]
  right_inv x := by ext j; by_cases h : j = i <;> simp [setBit, h]

omit [Fintype R] in
lemma flip_bit (i : R) (x : R → Bool) : bit i (flip i x) = -bit i x := by
  cases h : x i <;> simp [bit, flip, setBit, h]

lemma orthogonal (i j : R) :
    ∑ x, bit i x * bit j x = if j = i then (Fintype.card (R → Bool) : ℝ) else 0 := by
  by_cases h : j = i
  · subst j
    have one : ∀ x, bit i x * bit i x = 1 := by
      intro x
      unfold bit
      split <;> norm_num
    simp [one]
  · have keep : ∀ x, bit j (flip i x) = bit j x := by
      intro x
      simp [bit, flip, setBit, h]
    have eq := Equiv.sum_comp (flip i) (fun x => bit i x * bit j x)
    simp only [flip_bit, keep, neg_mul, sum_neg_distrib] at eq
    rw [if_neg h]
    linarith only [eq]

def coeff (h : (R → Bool) → ℝ) (i : R) : ℝ := ∑ x, h x * bit i x

def totalChange (h : (R → Bool) → ℝ) (i : R) : ℝ :=
  ∑ x, (h (setBit i true x) - h (setBit i false x))

lemma change_eq (h : (R → Bool) → ℝ) (i : R) :
    totalChange h i = 2 * coeff h i := by
  have back := Equiv.sum_comp (flip i) (fun x => h x * bit i x)
  rw [totalChange, coeff, two_mul]
  conv_rhs =>
    rhs
    rw [← back]
  rw [← sum_add_distrib]
  refine sum_congr rfl fun x _ => ?_
  have self : setBit i (x i) x = x := by
    ext j
    by_cases hj : j = i <;> simp [setBit, hj]
  rw [flip_bit]
  change _ = h x * bit i x + h (setBit i (!(x i)) x) * -bit i x
  cases hx : x i <;> rw [hx] at self <;> simp [self, bit, hx] <;> ring

def predicted (h : (R → Bool) → ℝ) (x : R → Bool) : ℝ := ∑ i, coeff h i * bit i x

lemma mixed (h : (R → Bool) → ℝ) (i : R) :
    ∑ x, predicted h x * bit i x = Fintype.card (R → Bool) * coeff h i := by
  simp only [predicted, sum_mul]
  rw [sum_comm]
  simp only [mul_assoc, ← mul_sum, orthogonal]
  simp [mul_comm]

lemma expand (g h : (R → Bool) → ℝ) :
    ∑ x, g x * predicted h x = ∑ i, coeff h i * (∑ x, g x * bit i x) := by
  simp only [predicted, mul_sum]
  rw [sum_comm]
  refine sum_congr rfl fun i _ => sum_congr rfl fun x _ => ?_
  ring

/-- Bessel's inequality with unnormalized counting measure on the cube. -/
theorem energy (h : (R → Bool) → ℝ) (hs : ∀ x, h x ^ 2 ≤ 1) :
    ∑ i, coeff h i ^ 2 ≤ (Fintype.card (R → Bool) : ℝ) ^ 2 := by
  let N := (Fintype.card (R → Bool) : ℝ)
  have pos : 0 < N := by exact Nat.cast_pos.mpr Fintype.card_pos
  have norm : ∑ x, h x ^ 2 ≤ N := by
    exact le_trans (sum_le_sum (fun x _ => hs x)) (by simp [N])
  have first : ∑ x, h x * predicted h x = ∑ i, coeff h i ^ 2 := by
    rw [expand]
    exact sum_congr rfl fun i _ => (sq (coeff h i)).symm
  have second : ∑ x, predicted h x * predicted h x = N * ∑ i, coeff h i ^ 2 := by
    rw [expand, mul_sum]
    refine sum_congr rfl fun i _ => ?_
    rw [mixed]
    unfold N
    ring
  have resid : 0 ≤ ∑ x, (N^2 * h x ^ 2 - (2*N)*(h x * predicted h x)
      + predicted h x * predicted h x) := by
    exact sum_nonneg fun x _ => by nlinarith only [sq_nonneg (N*h x - predicted h x)]
  simp only [sum_add_distrib, sum_sub_distrib, ← mul_sum, first, second] at resid
  change _ ≤ N^2
  apply le_of_mul_le_mul_left _ pos
  linarith only [resid, mul_le_mul_of_nonneg_left norm (sq_nonneg N)]

/-- On fixing the report and the other blocks' decoys, at most 1024 sites
have absolute mean change at least 1/16. N is the number of assignments. -/
theorem shortList (h : (R → Bool) → ℝ) (hs : ∀ x, h x ^ 2 ≤ 1)
    (L : Finset R)
    (high : ∀ i ∈ L, (Fintype.card (R → Bool) : ℝ) ≤ 16 * |totalChange h i|) :
    L.card ≤ 1024 := by
  let N := (Fintype.card (R → Bool) : ℝ)
  have pos : 0 < N := by exact Nat.cast_pos.mpr Fintype.card_pos
  have one (i : R) (hi : i ∈ L) : N^2 ≤ 1024 * coeff h i ^ 2 := by
    have a := high i hi
    rw [change_eq, abs_mul, abs_of_pos (by norm_num : (0:ℝ) < 2)] at a
    have sm : N ≤ 32 * |coeff h i| := by unfold N; linarith only [a]
    have both := mul_self_le_mul_self pos.le sm
    nlinarith only [both, sq_abs (coeff h i)]
  have upper : ∑ i ∈ L, coeff h i ^ 2 ≤ N^2 :=
    le_trans (sum_le_sum_of_subset_of_nonneg (subset_univ L)
      (fun i _ _ => sq_nonneg _)) (energy h hs)
  have bound := sum_le_sum one
  rw [sum_const, nsmul_eq_mul, ← mul_sum] at bound
  have target : (L.card : ℝ) ≤ 1024 := by
    apply le_of_mul_le_mul_right _ (pow_pos pos 2)
    linarith only [bound, upper]
  exact_mod_cast target

#print axioms energy
#print axioms shortList
#print axioms change_eq
#print axioms orthogonal
end
end Sites
