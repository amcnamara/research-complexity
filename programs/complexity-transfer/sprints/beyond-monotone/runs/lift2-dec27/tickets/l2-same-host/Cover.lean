import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Tactic.Linarith

/-! Counting overlapping rectangles with different column blocks.
    All weights have a common positive integer denominator. -/
namespace BoundaryCover

open Finset
variable {I J : Type} [Fintype I] [Fintype J]

def cost (n : ℕ) : ℕ := if n ≤ 1 then 0 else n

theorem combine (a b : ℕ) (ha : 1 ≤ a) (hb : 1 ≤ b) :
    cost a + cost b ≤ cost (a*b) := by
  unfold cost
  split
  · have : a = 1 := by omega
    simp [this]
  split
  · have : b = 1 := by omega
    simp [this, show ¬ a ≤ 1 by omega]
  have hab : 2 * 2 ≤ a*b := Nat.mul_le_mul (by omega) (by omega)
  split
  · omega
  · have a' : 2 ≤ a := by omega
    have b' : 2 ≤ b := by omega
    nlinarith

omit [Fintype J] in
theorem many (s : Finset J) (d : J → ℕ) (hd : ∀ j, 1 ≤ d j) :
    (∑ j ∈ s, cost (d j)) ≤ cost (∏ j ∈ s, d j) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp [cost]
  | @insert j s hj ih =>
    rw [sum_insert hj, prod_insert hj]
    apply le_trans (Nat.add_le_add_left ih _)
    exact combine _ _ (hd j) (Nat.succ_le_of_lt (Finset.prod_pos fun k _ => hd k))

theorem scale (d b w c D : ℕ) (lo : c < d) (hi : d ≤ b)
    (price : w*(b-1) = D*b) : w*c ≤ D*cost d := by
  unfold cost
  split
  · have : c = 0 := by omega
    simp [this]
  · have h : b = (b-1)+1 := by omega
    have hw : w*(b-1) = D*(b-1)+D := by
      rw [price, ← Nat.mul_succ]
      exact congrArg (D * ·) h
    by_cases low : w ≤ D
    · exact Nat.mul_le_mul low lo.le
    · obtain ⟨e, he⟩ := Nat.exists_eq_add_of_le (show c ≤ b-1 by omega)
      rw [he] at hw
      nlinarith [Nat.mul_le_mul_left e (show D ≤ w by omega),
        Nat.mul_le_mul_left D (show c+1 ≤ d by omega)]

theorem capacity (r R D : ℕ) (b w c d : J → ℕ)
    (col : ∀ j, c j < d j) (dims : ∀ j, d j ≤ b j)
    (price : ∀ j, w j * (b j - 1) = D * b j)
    (rows : r * (∏ j, d j) ≤ R) :
    (∑ j, w j * (r * c j)) ≤ D * R := by
  calc
    _ = r * ∑ j, w j * c j := by
      rw [mul_sum]
      exact sum_congr rfl fun j _ => Nat.mul_left_comm _ _ _
    _ ≤ r * ∑ j, D * cost (d j) := by
      apply Nat.mul_le_mul_left
      exact sum_le_sum fun j _ => scale _ _ _ _ _ (col j) (dims j) (price j)
    _ ≤ r * (D * ∏ j, d j) := by
      rw [← mul_sum]
      apply Nat.mul_le_mul_left
      apply Nat.mul_le_mul_left
      apply le_trans (many univ d fun j => by have := col j; omega)
      unfold cost
      split <;> omega
    _ ≤ _ := by
      rw [Nat.mul_left_comm]
      exact Nat.mul_le_mul_left D rows

/-- R = number of points, b j = number of points on the j-th block.
    A nonempty rectangle i has r i rows, c i j columns on block j
    and d i j equal to 2 to the projected affine codimension. -/
theorem width (R D : ℕ) (hR : 0 < R) (hD : 0 < D)
    (b w : J → ℕ) (r : I → ℕ) (c d : I → J → ℕ)
    (price : ∀ j, w j * (b j - 1) = D * b j)
    (rows : ∀ i, r i * (∏ j, d i j) ≤ R)
    (col : ∀ i j, c i j < d i j)
    (dims : ∀ i j, d i j ≤ b j)
    (cover : ∀ j, R * (b j - 1) ≤ ∑ i, r i * c i j) :
    (∑ j, b j) ≤ Fintype.card I := by
  have total : (D*R) * ∑ j, b j ≤ (D*R) * Fintype.card I := by
    calc
      _ = ∑ j, w j * (R * (b j - 1)) := by
        rw [mul_sum]
        refine sum_congr rfl fun j _ => ?_
        rw [Nat.mul_left_comm (w j), price, Nat.mul_left_comm R, Nat.mul_assoc]
      _ ≤ ∑ j, w j * ∑ i, r i * c i j :=
        sum_le_sum fun j _ => Nat.mul_le_mul_left _ (cover j)
      _ = ∑ i, ∑ j, w j * (r i * c i j) := by
        simp_rw [mul_sum]
        rw [sum_comm]
      _ ≤ ∑ _i : I, D * R := sum_le_sum fun i _ =>
        capacity _ _ _ b w _ _ (col i) (dims i) price (rows i)
      _ = _ := by simp [Nat.mul_comm]
  exact le_of_mul_le_mul_left total (Nat.mul_pos hD hR)

#print axioms capacity
#print axioms width

end BoundaryCover
