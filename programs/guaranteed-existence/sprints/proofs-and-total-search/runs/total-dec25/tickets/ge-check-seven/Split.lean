import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic

/-! Normalize a gap polynomial coefficient by the factorials of its exponents.
A split merges a positive part to the left or to the right. At the right end
the missing parent has coefficient zero. -/

namespace RankSplit
open Finset

noncomputable def split (x a b : ℝ) := (a-b)/x

/-- One side of the split after multiplication by all the factorials.
The scalar c contains the old coefficient and untouched normalization factors. -/
theorem rescale (i j : ℕ) (c : ℝ) :
    c * (Nat.choose (i+(j+1)) (j+1) : ℝ) * i.factorial * j.factorial =
    c * (Nat.factorial (i+(j+1)) : ℝ) / (j+1 : ℝ) := by
  have h := Nat.choose_mul_factorial_mul_factorial (Nat.le_add_left (j+1) i)
  rw [Nat.add_sub_cancel, Nat.factorial_succ j] at h
  have hr := congrArg Nat.cast (α := ℕ) (β := ℝ) h
  push_cast at hr
  rw [eq_div_iff (by positivity), ← hr]
  ring

/-- When adjacent parts x,y are short, their sum is short one level earlier.
The three surviving values correspond to sending both left, one each or both right. -/
theorem adjacent {x y : ℝ} (hx : 0 < x) (hy : 0 < y) (a b c : ℝ) :
    split x (split y a b) (split (x+y) a c) =
    split y (split (x+y) a c) (split x b c) := by
  have h := add_pos hx hy
  unfold split
  field_simp
  ring

theorem separate (x y a b c d : ℝ) :
    split x (split y a b) (split y c d) = split y (split x a c) (split x b d) := by
  unfold split
  simp only [div_eq_mul_inv]
  ring

/-- Abstract induction over the prescribed normalized splits, including zero
entries and the terminal case by using a zero right value. -/
theorem envelope {S : Type*} (r : ℕ → S → ℝ)
    (initial : ∀ s, |r 0 s| ≤ 1)
    (step : ∀ t s, r (t+1) s = 0 ∨ ∃ (x : ℝ) (a b : S),
        1 ≤ x ∧ r (t+1) s = split x (r t a) (r t b)) (t : ℕ) :
    ∀ s, |r t s| ≤ 2^t := by
  induction t with
  | zero => simpa using initial
  | succ t ih =>
    intro s
    rcases step t s with h | ⟨x, a, b, hx, h⟩
    · rw [h, abs_zero]; positivity
    rw [h, split, abs_div, abs_of_pos (lt_of_lt_of_le zero_lt_one hx)]
    apply (div_le_self (abs_nonneg _) hx).trans
    exact (abs_sub _ _).trans ((add_le_add (ih a) (ih b)).trans_eq (by ring))

/-- Deterministic multilinear estimate. A tuple chooses the difference
coordinate for each ordinary or exceptional argument. No sampling hypothesis. -/
theorem mixed {I J : Type*} [Fintype I] [DecidableEq I] [Fintype J]
    (v : I → J → ℝ) (r : (I → J) → ℝ) {t : ℕ} (hr : ∀ u, |r u| ≤ 2^t)
    (b : I → ℝ) (hb : ∀ i, ∑ j, |v i j| ≤ b i) :
    |∑ u : I → J, r u * ∏ i, v i (u i)| ≤ 2^t * ∏ i, b i := by
  have hs : (∑ u : I → J, ∏ i, |v i (u i)|) = ∏ i, ∑ j, |v i j| := by
    simpa using (Finset.sum_prod_piFinset (univ : Finset J) (fun i j => |v i j|))
  refine (abs_sum_le_sum_abs _ _).trans ?_
  calc
    _ ≤ ∑ u : I → J, (2 : ℝ)^t * ∏ i, |v i (u i)| := by
      refine sum_le_sum fun u _ => ?_
      rw [abs_mul, Finset.abs_prod]
      exact mul_le_mul_of_nonneg_right (hr u) (prod_nonneg fun _ _ => abs_nonneg _)
    _ ≤ _ := by
      rw [← mul_sum, hs]
      exact mul_le_mul_of_nonneg_left (prod_le_prod
        (fun _ _ => sum_nonneg fun _ _ => abs_nonneg _) fun i _ => hb i) (by positivity)

#print axioms rescale
#print axioms adjacent
#print axioms separate
#print axioms envelope
#print axioms mixed
end RankSplit
