import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi
import Mathlib.Tactic.Ring

/-! Weighted tensor-power bound from a graph of pairs with small cross products. -/

namespace NumericalPrice

open Finset

variable {E : Type*} [Fintype E]

/-- Retain an independent set by dropping a lower endpoint of every edge. -/
theorem discard (B : Finset (E × E)) (w f : E → ℝ) (A M : ℝ)
    (hw : ∀ x, 0 ≤ w x ∧ w x ≤ 1)
    (ind : ∀ S : Finset E, (∀ e ∈ B, e.1 ∈ S → e.2 ∉ S) → ∑ x ∈ S, w x ≤ A)
    (hf : ∀ x, 0 ≤ f x) (hm : ∀ x, f x ≤ M) (hM : 0 ≤ M) :
    ∑ x, w x * f x ≤ A * M + ∑ e ∈ B, min (f e.1) (f e.2) := by
  classical
  let drop (e : E × E) := if f e.1 ≤ f e.2 then e.1 else e.2
  let D := B.image drop
  have hi : ∑ x ∈ univ \ D, w x ≤ A := by
    apply ind
    intro e he h1 h2
    have h : drop e ∈ D := mem_image_of_mem drop he
    unfold drop at h
    split at h
    · exact (mem_sdiff.mp h1).2 h
    · exact (mem_sdiff.mp h2).2 h
  rw [← sum_sdiff (subset_univ D)]
  apply add_le_add
  · refine le_trans ?_ (mul_le_mul_of_nonneg_right hi hM)
    rw [sum_mul]
    exact sum_le_sum fun x _ => mul_le_mul_of_nonneg_left (hm x) (hw x).1
  · apply le_trans (sum_image_le_of_nonneg (s := B) (g := drop)
      (f := fun x => w x * f x) fun x _ => mul_nonneg (hw x).1 (hf x))
    refine sum_le_sum fun e _ => ?_
    apply le_trans (mul_le_of_le_one_left (hf (drop e)) (hw (drop e)).2)
    unfold drop
    split
    · rename_i h
      exact le_min le_rfl h
    · rename_i h
      exact le_min (le_of_not_ge h) le_rfl

/-- No independence or product form is required of the function f.
The scale r can be zero, as can individual entries of the kernel. -/
theorem power [Nonempty E] (B : Finset (E × E)) (w : E → ℝ) (K : E → E → ℝ)
    (A U : ℝ) (hw : ∀ x, 0 ≤ w x ∧ w x ≤ 1) (ha : 0 ≤ A) (hu : 0 ≤ U)
    (ind : ∀ S : Finset E, (∀ e ∈ B, e.1 ∈ S → e.2 ∉ S) → ∑ x ∈ S, w x ≤ A)
    (hk : ∀ x y, 0 ≤ K x y ∧ K x y ≤ U)
    (n : ℕ) (r : ℝ) (hr : 0 ≤ r)
    (f : (Fin n → E) → ℝ) (hf : ∀ x, 0 ≤ f x)
    (cross : ∀ x y, f x * f y ≤ (r * ∏ i, K (x i) (y i)) ^ 2) :
    ∑ x, (∏ i, w (x i)) * f x ≤ r * (A * U + ∑ e ∈ B, K e.1 e.2) ^ n := by
  classical
  induction n generalizing r with
  | zero =>
    rw [Fintype.sum_unique]
    simp only [Finset.univ_eq_empty, prod_empty, one_mul, pow_zero, mul_one]
    apply le_of_sq_le_sq _ hr
    simpa [sq] using cross default default
  | succ n ih =>
    let Y := Fin n → E
    let c : E × Y ≃ (Fin (n+1) → E) := Fin.consEquiv (fun _ => E)
    let g (i : E) (x : Y) := f (c (i, x))
    let W (x : Y) := ∏ j, w (x j)
    let C := A * U + ∑ e ∈ B, K e.1 e.2
    have hW (x : Y) : 0 ≤ W x := prod_nonneg fun _ _ => (hw _).1
    have hg (i : E) (x : Y) : 0 ≤ g i x := hf _
    have h (i j : E) (x y : Y) :
        g i x * g j y ≤ (r * K i j * ∏ k, K (x k) (y k)) ^ 2 := by
      simpa only [g, c, Fin.consEquiv, Equiv.coe_fn_mk, Fin.prod_univ_succ,
        Fin.cons_zero, Fin.cons_succ, mul_assoc] using cross (c (i, x)) (c (j, y))
    choose top _ ht using fun x : Y => exists_max_image univ (fun i => g i x) univ_nonempty
    let M (x : Y) := g (top x) x
    let L (e : E × E) (x : Y) := min (g e.1 x) (g e.2 x)
    have hM : ∑ x, W x * M x ≤ r * U * C ^ n := by
      apply ih _ (mul_nonneg hr hu) M (fun x => hg _ _)
      intro x y
      apply le_trans (h (top x) (top y) x y)
      have hp : 0 ≤ ∏ k, K (x k) (y k) := prod_nonneg fun _ _ => (hk _ _).1
      exact pow_le_pow_left₀ (mul_nonneg (mul_nonneg hr (hk _ _).1) hp)
        (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left (hk _ _).2 hr) hp) 2
    have hL (e : E × E) : ∑ x, W x * L e x ≤ r * K e.1 e.2 * C ^ n := by
      have hl (x : Y) : 0 ≤ L e x := le_min (hg _ _) (hg _ _)
      apply ih _ (mul_nonneg hr (hk _ _).1) _ hl
      intro x y
      exact le_trans (mul_le_mul (min_le_left _ _) (min_le_right _ _) (hl y) (hg _ _))
        (h e.1 e.2 x y)
    rw [← Equiv.sum_comp c, Fintype.sum_prod_type, sum_comm]
    calc
      _ = ∑ x, W x * ∑ i, w i * g i x := by
        apply sum_congr rfl
        intro x _
        rw [mul_sum]
        apply sum_congr rfl
        intro i _
        simp only [g, W, c, Fin.consEquiv, Equiv.coe_fn_mk, Fin.prod_univ_succ,
          Fin.cons_zero, Fin.cons_succ]
        ring
      _ ≤ ∑ x, W x * (A * M x + ∑ e ∈ B, L e x) := by
        refine sum_le_sum fun x _ => mul_le_mul_of_nonneg_left ?_ (hW x)
        exact discard B w (fun i => g i x) A (M x) hw ind (fun i => hg i x)
          (fun i => ht x i (mem_univ i)) (hg _ _)
      _ = A * (∑ x, W x * M x) + ∑ e ∈ B, ∑ x, W x * L e x := by
        simp_rw [mul_add, mul_sum, sum_add_distrib]
        rw [sum_comm (s := univ) (t := B)]
        congr 1
        exact sum_congr rfl fun x _ => mul_left_comm _ _ _
      _ ≤ A * (r * U * C ^ n) + ∑ e ∈ B, r * K e.1 e.2 * C ^ n :=
        add_le_add (mul_le_mul_of_nonneg_left hM ha) (sum_le_sum fun e _ => hL e)
      _ = _ := by
        rw [← sum_mul, ← mul_sum, pow_succ]
        unfold C
        ring

#print axioms discard
#print axioms power
end NumericalPrice
