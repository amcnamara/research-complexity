import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Two-segment signed test from transition.md.
   All sums count atoms, so there is no measure normalization here. -/
namespace UnaryJoin
open Finset

variable {X Y : Type}
variable (I : Finset X) (J : Finset Y) (a b : X → ℝ) (u v : Y → ℝ)

def pair (f : X → Y → ℝ) : ℝ :=
  ∑ i ∈ I, ∑ j ∈ J, a i * u j * f i j

def joined (f : X → Y → ℝ) : ℝ :=
  pair I J a u f + pair I J (fun i => b i - a i) v f

theorem loss (f : X → Y → ℝ) (η : ℝ)
    (err : ∀ i ∈ I, ∀ j ∈ J, a i * u j ≠ 0 → |f i j| ≤ η) :
    |pair I J a u f| ≤ (∑ i ∈ I, |a i|) * (∑ j ∈ J, |u j|) * η := by
  unfold pair
  refine (abs_sum_le_sum_abs _ _).trans ?_
  rw [sum_mul, sum_mul]
  refine sum_le_sum fun i hi => ?_
  refine (abs_sum_le_sum_abs _ _).trans ?_
  rw [mul_sum, sum_mul]
  refine sum_le_sum fun j hj => ?_
  rw [← abs_mul (a i) (u j), abs_mul (a i * u j)]
  by_cases h : a i * u j = 0
  · simp [h]
  exact mul_le_mul_of_nonneg_left (err i hi j hj h) (abs_nonneg _)

/-- The correction is charged for error only on the blue cases it uses.
    F may be arbitrary off the two supports. -/
theorem joined_loss (F truth : X → Y → ℝ) (η K δ : ℝ)
    (hη : 0 ≤ η) (hδ : 0 ≤ δ)
    (ha : (∑ i ∈ I, |a i|) = 1) (hu : (∑ j ∈ J, |u j|) = 1)
    (hb : (∑ i ∈ I, |b i|) ≤ K) (hv : (∑ j ∈ J, |v j|) ≤ δ)
    (ordinary : ∀ i ∈ I, ∀ j ∈ J, a i * u j ≠ 0 → |F i j - truth i j| ≤ η)
    (blue : ∀ i ∈ I, ∀ j ∈ J, (b i - a i) * v j ≠ 0 → |F i j| ≤ η) :
    |joined I J a b u v F - pair I J a u truth| ≤ (1+(K+1)*δ)*η := by
  have hn : (∑ i ∈ I, |b i - a i|) ≤ K + 1 := by
    calc
      _ ≤ ∑ i ∈ I, (|b i| + |a i|) := sum_le_sum fun i _ => abs_sub _ _
      _ ≤ K+1 := by
        rw [sum_add_distrib, ha]
        exact add_le_add_right hb _
  have h₁ := loss I J a u (fun i j => F i j - truth i j) η ordinary
  rw [ha, hu] at h₁
  have h₂ := loss I J (fun i => b i - a i) v F η blue
  have h₃ : (∑ i ∈ I, |b i - a i|) * (∑ j ∈ J, |v j|) ≤ (K+1)*δ :=
    (mul_le_mul_of_nonneg_left hv (sum_nonneg fun _ _ => abs_nonneg _)).trans
      (mul_le_mul_of_nonneg_right hn hδ)
  have h₄ := h₂.trans (mul_le_mul_of_nonneg_right h₃ hη)
  have split : joined I J a b u v F - pair I J a u truth =
      pair I J a u (fun i j => F i j - truth i j) +
      pair I J (fun i => b i - a i) v F := by
    unfold joined pair
    simp only [mul_sub, sum_sub_distrib]
    ring
  rw [split]
  refine (abs_add_le _ _).trans ((add_le_add h₁ h₄).trans ?_)
  exact le_of_eq (by ring)

theorem factor (x : X → ℝ) (y : Y → ℝ) :
    pair I J a u (fun i j => x i * y j) =
    (∑ i ∈ I, a i * x i) * ∑ j ∈ J, u j * y j := by
  unfold pair
  rw [sum_mul]
  refine sum_congr rfl fun i _ => ?_
  rw [mul_sum]
  refine sum_congr rfl fun j _ => ?_
  ring

/-- The multiplier acts on the second segment. At Q = 1 the first
    segment reduces to b even when x and y use every record. -/
theorem multiplier (x : X → ℝ) (y : Y → ℝ) (Q : ℝ)
    (law : (∑ j ∈ J, v j * y j) = Q * (∑ j ∈ J, u j * y j)) :
    joined I J a b u v (fun i j => x i * y j) =
    ((1-Q)*(∑ i ∈ I, a i * x i) + Q*(∑ i ∈ I, b i * x i)) *
      (∑ j ∈ J, u j * y j) := by
  unfold joined
  rw [factor, factor, law]
  simp only [sub_mul, sum_sub_distrib]
  ring

#print axioms loss
#print axioms joined_loss
#print axioms factor
#print axioms multiplier
end UnaryJoin
