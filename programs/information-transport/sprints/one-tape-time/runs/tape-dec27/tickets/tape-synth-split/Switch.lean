import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The perturbed Hadamard test on two groups of rows and two of columns.
    Given a bound on the number of exceptional tiles and the sign Gram identity,
    prove the squared obstruction for any real factors of either reply. -/

namespace SplitReply
open Finset
variable {I K : Type} [Fintype I] [Fintype K]

def contrast (a b c d : ℝ) := a - b - c + d

theorem flip (a b c d : ℝ) :
    contrast (1-a) (1-b) (1-c) (1-d) = -contrast a b c d := by
  unfold contrast
  ring

theorem exchange (h : ℝ) :
    let a := (1+h)/2
    let b := (1-h)/2
    a + b = 1 ∧ b + a = 1 ∧ contrast a b b a = 2*h := by
  dsimp [contrast]
  constructor
  · ring
  constructor <;> ring

def Orthogonal [DecidableEq I] (H : I → I → ℝ) : Prop :=
  ∀ i k, (∑ j, H i j * H k j) = if i = k then (Fintype.card I : ℝ) else 0

private theorem energy [DecidableEq I] (H : I → I → ℝ)
    (hh : Orthogonal H) (a : I → ℝ) :
    (∑ j, (∑ i, a i * H i j)^2) =
    (Fintype.card I : ℝ) * ∑ i, (a i)^2 := by
  calc
    _ = ∑ i, ∑ k, (∑ j, H i j * H k j) * (a i * a k) := by
      simp only [sq, sum_mul, mul_sum]
      rw [sum_comm]
      refine sum_congr rfl fun i _ ↦ ?_
      rw [sum_comm]
      exact sum_congr rfl fun k _ ↦ sum_congr rfl fun j _ ↦ by ring
    _ = _ := by
      unfold Orthogonal at hh
      simp [hh, ite_mul, mul_sum, sq]

def dot (x y : K → ℝ) := ∑ k, x k * y k

private theorem bilinear [DecidableEq I] (H : I → I → ℝ) (hh : Orthogonal H)
    (x y : I → K → ℝ) :
    (∑ j, ∑ i, H i j * dot (x i) (y j))^2 ≤
    ((Fintype.card I : ℝ) * ∑ i, ∑ k, (x i k)^2) * ∑ j, ∑ k, (y j k)^2 := by
  let X (u : I × K) := ∑ i, x i u.2 * H i u.1
  let Y (u : I × K) := y u.1 u.2
  have ex : (∑ u, X u ^ 2) = (Fintype.card I : ℝ) * ∑ i, ∑ k, (x i k)^2 := by
    rw [Fintype.sum_prod_type, sum_comm, sum_comm (f := fun i k ↦ (x i k)^2), mul_sum]
    exact sum_congr rfl fun k _ ↦ energy H hh (fun i ↦ x i k)
  have ey : (∑ u, Y u ^ 2) = ∑ j, ∑ k, (y j k)^2 := by rw [Fintype.sum_prod_type]
  have pair : (∑ j, ∑ i, H i j * dot (x i) (y j)) = ∑ u, X u * Y u := by
    rw [Fintype.sum_prod_type]
    refine sum_congr rfl fun j _ ↦ ?_
    simp only [dot, X, Y, mul_sum, sum_mul]
    rw [sum_comm]
    exact sum_congr rfl fun k _ ↦ sum_congr rfl fun i _ ↦ by ring
  rw [pair, ← ex, ← ey]
  exact sum_mul_sq_le_sq_mul_sq univ X Y

private theorem differences (x y : I → K → ℝ) (U : ℝ)
    (hx : ∀ i, (∑ k, (x i k)^2) ≤ U) (hy : ∀ i, (∑ k, (y i k)^2) ≤ U) :
    (∑ i, ∑ k, (x i k - y i k)^2) ≤ (Fintype.card I : ℝ) * (4*U) := by
  calc
    _ ≤ ∑ _i : I, 4 * U := by
      apply sum_le_sum
      intro i _
      calc
        _ ≤ 2 * (∑ k, (x i k)^2) + 2 * (∑ k, (y i k)^2) := by
          simp only [mul_sum, ← sum_add_distrib]
          exact sum_le_sum fun k _ ↦ by nlinarith [sq_nonneg (x i k + y i k)]
        _ ≤ _ := by linarith [hx i, hy i]
    _ = _ := by simp

def Tile (x X y Y : I → K → ℝ) (i j : I) :=
  contrast (dot (x i) (y j)) (dot (x i) (Y j)) (dot (X i) (y j)) (dot (X i) (Y j))

theorem tile_bound [DecidableEq I] (H : I → I → ℝ) (hh : Orthogonal H)
    (x X y Y : I → K → ℝ) (U V : ℝ) (hu : 0 ≤ U)
    (hx : ∀ i, (∑ k, (x i k)^2) ≤ U) (hX : ∀ i, (∑ k, (X i k)^2) ≤ U)
    (hy : ∀ j, (∑ k, (y j k)^2) ≤ V) (hY : ∀ j, (∑ k, (Y j k)^2) ≤ V) :
    (∑ j, ∑ i, H i j * Tile x X y Y i j)^2 ≤ 16 * (Fintype.card I : ℝ)^3 * U * V := by
  let a (i : I) (k : K) := x i k - X i k
  let b (j : I) (k : K) := y j k - Y j k
  have ht (i j : I) : Tile x X y Y i j = dot (a i) (b j) := by
    simp only [Tile, contrast, dot, a, b, ← sum_sub_distrib, ← sum_add_distrib]
    exact sum_congr rfl fun _ _ ↦ by ring
  simp_rw [ht]
  have hn : 0 ≤ (Fintype.card I : ℝ) := Nat.cast_nonneg _
  apply (bilinear H hh a b).trans
  calc
    _ ≤ ((Fintype.card I : ℝ) * ((Fintype.card I : ℝ) * (4*U))) *
        ((Fintype.card I : ℝ) * (4*V)) := by
      apply mul_le_mul (mul_le_mul_of_nonneg_left (differences x X U hx hX) hn)
        (differences y Y V hy hY)
      · exact sum_nonneg fun j _ ↦ sum_nonneg fun k _ ↦ sq_nonneg _
      · exact mul_nonneg hn (mul_nonneg hn (mul_nonneg (by norm_num) hu))
    _ = _ := by ring

#print axioms flip
#print axioms exchange
#print axioms tile_bound
-- The signed inequality below allows arbitrary exceptional tiles.

theorem exceptional (s h a b c d : ℝ)
    (hs : s = 1 ∨ s = -1) (hh : h = 1 ∨ h = -1)
    (ha : 0 ≤ a ∧ a ≤ 1) (hb : 0 ≤ b ∧ b ≤ 1)
    (hc : 0 ≤ c ∧ c ≤ 1) (hd : 0 ≤ d ∧ d ≤ 1) :
    -2 ≤ s * (h * contrast a b c d) := by
  unfold contrast
  rcases hs with rfl | rfl <;> rcases hh with rfl | rfl <;> linarith

/-- U and V bound squared factor norms. For YES take sign 1,
    for NO take sign -1. A charge of 1 per exceptional tile suffices. -/
theorem perturbed_bound [DecidableEq I] (H : I → I → ℝ) (hh : Orthogonal H)
    (x X y Y : I → K → ℝ) (U V : ℝ) (hu : 0 ≤ U)
    (hx : ∀ i, (∑ k, (x i k)^2) ≤ U) (hX : ∀ i, (∑ k, (X i k)^2) ≤ U)
    (hy : ∀ j, (∑ k, (y j k)^2) ≤ V) (hY : ∀ j, (∑ k, (Y j k)^2) ≤ V)
    (sign : ℝ) (hs : sign = 1 ∨ sign = -1) (charge : I → I → ℝ)
    (score : ∀ i j, 2 - 4 * charge i j ≤ sign * (H i j * Tile x X y Y i j))
    (few : 0 ≤ 2 * (Fintype.card I : ℝ)^2 - 4 * ∑ j, ∑ i, charge i j) :
    (2 * (Fintype.card I : ℝ)^2 - 4 * ∑ j, ∑ i, charge i j)^2 ≤
      16 * (Fintype.card I : ℝ)^3 * U * V := by
  have low : 2 * (Fintype.card I : ℝ)^2 - 4 * ∑ j, ∑ i, charge i j ≤
      sign * (∑ j, ∑ i, H i j * Tile x X y Y i j) := by
    calc
      _ = ∑ j, ∑ i, (2 - 4 * charge i j) := by
        simp only [sum_sub_distrib, ← mul_sum, sum_const, card_univ, nsmul_eq_mul]
        ring
      _ ≤ _ := by
        simp only [mul_sum]
        exact sum_le_sum fun j _ ↦ sum_le_sum fun i _ ↦ score i j
  have bound := pow_le_pow_left₀ few low 2
  have ss : sign^2 = 1 := by rcases hs with rfl | rfl <;> norm_num
  rw [mul_pow, ss, one_mul] at bound
  exact bound.trans (tile_bound H hh x X y Y U V hu hx hX hy hY)

#print axioms exceptional
#print axioms perturbed_bound
-- The shared gate count uses original gate identities.
theorem common_gates {G : Type} [DecidableEq G] (left right : Finset G)
    (s r cf cg : ℕ) (budget : (left ∪ right).card ≤ s)
    (hc : cf ≤ left.card) (hd : cg ≤ right.card)
    (light₀ : s + r < 2 * cf) (light₁ : s + r < 2 * cg) :
    r < (left ∩ right).card := by
  have h := card_union_add_card_inter left right
  omega

#print axioms common_gates
end SplitReply
