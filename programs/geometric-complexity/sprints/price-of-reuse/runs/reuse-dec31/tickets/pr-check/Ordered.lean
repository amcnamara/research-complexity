import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! A dyadic proof of the one-direction bound. Charge marked mass only.
The unmarked product law supplies the marginal weights p and q. -/
namespace RegisterReview

open Finset

/-- Interpolate the two rectangle estimates and use weighted AM-GM. -/
theorem rectangle (x p q ε : ℝ) (hp : 0 ≤ p) (hq : 0 ≤ q) (he : 0 ≤ ε)
    (valid : x ≤ ε ^ 5) (moment : x ^ 4 ≤ p ^ 3 * q ^ 2) :
    x ≤ ε * ((3 * p + 2 * q) / 5) := by
  have amgm : p ^ 3 * q ^ 2 ≤ ((3 * p + 2 * q) / 5) ^ 5 := by
    have h : 0 ≤ (p - q)^2 * (243*p^3 + 1296*p^2*q + 304*p*q^2 + 32*q^3) := by
      positivity
    linarith only [h]
  apply le_of_pow_le_pow_left₀ (n := 5) (by decide) (by positivity)
  calc
    x ^ 5 = x * x ^ 4 := by ring
    _ ≤ ε ^ 5 * x ^ 4 := mul_le_mul_of_nonneg_right valid (by positivity)
    _ ≤ ε ^ 5 * ((3 * p + 2 * q) / 5) ^ 5 :=
      mul_le_mul_of_nonneg_left (moment.trans amgm) (by positivity)
    _ = _ := (mul_pow _ _ _).symm

variable {I J : Type*}

def mass (w : I → J → ℝ) (X : Finset I) (Y : Finset J) :=
  ∑ i ∈ X, ∑ j ∈ Y, w i j

private theorem split_cols (w : I → J → ℝ) (X : Finset I) (Y : Finset J)
    (c : J → Prop) [DecidablePred c] :
    mass w X Y = mass w X (Y.filter c) + mass w X (Y.filter fun j => ¬c j) := by
  unfold mass
  rw [← sum_add_distrib]
  exact sum_congr rfl fun i _ => (sum_filter_add_sum_filter_not Y c (w i)).symm

/-- Each column has a cutoff. Its marked entries lie strictly before it.
Assume a fifth-power cap on rectangles wholly before the cutoffs and a
fourth-moment bound on arbitrary rectangles. With cutoffs at most 2^d,
use depth d+1 and offset zero. Rows beyond all cutoffs may be retained. -/
theorem ordered (row : I → ℕ) (cut : J → ℕ) (w : I → J → ℝ)
    (p : I → ℝ) (q : J → ℝ) (ε : ℝ)
    (hp : ∀ i, 0 ≤ p i) (hq : ∀ j, 0 ≤ q j) (he : 0 ≤ ε)
    (support : ∀ i j, cut j ≤ row i → w i j = 0)
    (valid : ∀ X Y, (∀ i ∈ X, ∀ j ∈ Y, row i < cut j) → mass w X Y ≤ ε^5)
    (moment : ∀ X Y, mass w X Y ^ 4 ≤ (∑ i ∈ X, p i)^3 * (∑ j ∈ Y, q j)^2)
    (depth offset : ℕ) (X : Finset I) (Y : Finset J)
    (low : ∀ i ∈ X, offset ≤ row i) (high : ∀ j ∈ Y, cut j < offset + 2^depth) :
    mass w X Y ≤ depth * (ε * ((3 * (∑ i ∈ X, p i) + 2 * (∑ j ∈ Y, q j)) / 5)) := by
  have empty (A : Finset I) (B : Finset J)
      (past : ∀ i ∈ A, ∀ j ∈ B, cut j ≤ row i) : mass w A B = 0 :=
    sum_eq_zero (fun i hi => sum_eq_zero (fun j hj => support i j (past i hi j hj)))
  induction depth generalizing offset X Y with
  | zero =>
    have h := empty X Y fun i hi j hj => by
      have := low i hi
      have h' := high j hj
      rw [pow_zero] at h'
      omega
    rw [h, Nat.cast_zero, zero_mul]
  | succ d ih =>
    let mid := offset + 2^d
    let l := fun i => row i < mid
    let r := fun j => cut j < mid
    let A := X.filter l
    let B := X.filter fun i => ¬l i
    let C := Y.filter r
    let D := Y.filter fun j => ¬r j
    have left := ih offset A C
      (fun i hi => low i (mem_filter.mp hi).1)
      (fun _ hj => (mem_filter.mp hj).2)
    have right := ih mid B D
      (fun _ hi => le_of_not_gt (mem_filter.mp hi).2)
      (fun j hj => by
        have h := high j (mem_filter.mp hj).1
        rw [pow_succ] at h
        unfold mid
        omega)
    have bc := empty B C fun _ hi _ hj =>
      (show cut _ < mid from (mem_filter.mp hj).2).le.trans (le_of_not_gt (mem_filter.mp hi).2)
    have cap := valid A D fun _ hi _ hj =>
      lt_of_lt_of_le (mem_filter.mp hi).2 (le_of_not_gt (mem_filter.mp hj).2)
    have ad := rectangle _ _ _ _ (sum_nonneg (fun i _ => hp i)) (sum_nonneg (fun j _ => hq j))
      he cap (moment A D)
    have split : mass w X Y = mass w A Y + mass w B Y :=
      (sum_filter_add_sum_filter_not X l (fun i => ∑ j ∈ Y, w i j)).symm
    have sx : ∑ i ∈ X, p i = (∑ i ∈ A, p i) + ∑ i ∈ B, p i :=
      (sum_filter_add_sum_filter_not X l p).symm
    have sy : ∑ j ∈ Y, q j = (∑ j ∈ C, q j) + ∑ j ∈ D, q j :=
      (sum_filter_add_sum_filter_not Y r q).symm
    rw [split, split_cols w A Y r, split_cols w B Y r, sx, sy, Nat.cast_succ]
    change mass w A C + mass w A D + (mass w B C + mass w B D) ≤ _
    have hb := mul_nonneg he (sum_nonneg (s := B) (fun i _ => hp i))
    have hc := mul_nonneg he (sum_nonneg (s := C) (fun j _ => hq j))
    linarith only [left, right, bc, ad, hb, hc]

#print axioms rectangle
#print axioms ordered

end RegisterReview
