import Mathlib.Algebra.BigOperators.Field
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Diagonal tests at common contact points. All weights and supports are finite. -/
namespace PanelContact
open Finset

variable {A I J B : Type*} [Fintype A] [Fintype I] [Fintype J] [Fintype B]

/-- One extra product bounds every conditional slack, including at zero mass. -/
theorem complement (w : A → ℝ) (v : A → J → ℝ) (M : ℝ)
    (hv : ∀ j, 0 ≤ ∑ a, w a * v a j)
    (hc : 0 ≤ ∑ a, w a * (M - ∑ j, v a j))
    (j : J) :
    0 ≤ ∑ a, w a * v a j ∧ ∑ a, w a * v a j ≤ (∑ a, w a) * M := by
  simp_rw [mul_sub, sum_sub_distrib, mul_sum, ← sum_mul] at hc
  rw [sum_comm (f := fun a j => w a * v a j)] at hc
  exact ⟨hv j, (single_le_sum (fun i _ => hv i) (mem_univ j)).trans
    (sub_nonneg.mp hc)⟩

omit [Fintype I] in
/-- A supporting multiplier kills its own slack in every signed combination. -/
theorem tight (f : A → ℝ) (u s : A → I → ℝ) (i : I)
    (h : ∀ a, u a i * s a i = 0) :
    ∑ a, f a * u a i * s a i = 0 := by
  apply sum_eq_zero
  intro a _
  rw [mul_assoc, h, mul_zero]

/-- Diagonal evaluation of linear forms on the homogeneous input points. -/
theorem diagonal (f H : A → ℝ) (u : A → I → ℝ)
    (v : A → J → ℝ) (L : I → J → ℝ)
    (hr : ∀ a, ∑ i, u a i * (∑ j, L i j * v a j) = H a) :
    ∑ i, ∑ j, L i j * (∑ a, f a * u a i * v a j) =
      ∑ a, f a * H a := by
  have he : ∀ i, ∑ j, L i j * (∑ a, f a * u a i * v a j) =
      ∑ a, f a * (u a i * (∑ j, L i j * v a j)) := by
    intro i
    simp_rw [mul_sum]
    rw [sum_comm]
    refine sum_congr rfl (fun a _ => sum_congr rfl (fun j _ => ?_))
    ring
  simp_rw [he]
  rw [sum_comm]
  simp_rw [← mul_sum, hr]

/-- A nonnegative conic combination of the tested products passes the split. -/
theorem conic (f : A → ℝ) (G : A → I → ℝ) (c : I → ℝ)
    (h : ∀ i, 0 ≤ ∑ a, f a * G a i) (hc : ∀ i, 0 ≤ c i) :
    0 ≤ ∑ a, f a * (∑ i, G a i * c i) := by
  simp_rw [mul_sum, ← mul_assoc]
  rw [sum_comm]
  simp_rw [← sum_mul]
  exact sum_nonneg (fun i _ => mul_nonneg (h i) (hc i))

/-- The loss bound is per column. No bound on the height of a hit spike is used. -/
theorem shortfall (p q d h z : A → ℝ) (e : ℝ)
    (hp : ∀ a, 0 ≤ p a ∧ p a ≤ (1+e) * d a)
    (hq : ∀ a, q a ≤ h a) (hz : ∀ a, 0 ≤ z a)
    (ht : 10 * (∑ a, p a * z a) ≤ 19 * (∑ a, q a * z a)) :
    ∑ a, p a ≤ (1+e) * (∑ a, d a * max (1 - z a) 0)
      + 19/10 * (∑ a, h a * z a) := by
  have h₀ : ∑ a, p a - ∑ a, p a * z a ≤
      (1+e) * (∑ a, d a * max (1 - z a) 0) := by
    rw [← sum_sub_distrib, mul_sum]
    apply sum_le_sum
    intro a _
    have hs := mul_le_mul_of_nonneg_left (le_max_left (1-z a) 0) (hp a).1
    have hm := mul_le_mul_of_nonneg_right (hp a).2 (le_max_right (1-z a) 0)
    rw [mul_sub, mul_one] at hs
    rw [mul_assoc] at hm
    exact hs.trans hm
  have h₁ : ∑ a, q a * z a ≤ ∑ a, h a * z a :=
    sum_le_sum (fun a _ => mul_le_mul_of_nonneg_right (hq a) (hz a))
  linarith

/-- The per-column deficits have small total, even for a nonuniform reference. -/
theorem missing (r p : B → ℝ) (e : ℝ) (he : 0 ≤ e)
    (hr : ∀ b, 0 ≤ r b) (hr' : ∑ b, r b ≤ 1)
    (hp : 1-e ≤ ∑ b, p b) (hd : ∀ b, p b ≤ (1+e) * r b) :
    ∑ b, max (r b - p b) 0 ≤ 2*e := by
  calc
    _ ≤ ∑ b, ((1+e) * r b - p b) := by
      apply sum_le_sum
      intro b _
      apply max_le
      · linarith [mul_nonneg he (hr b)]
      · exact sub_nonneg.mpr (hd b)
    _ ≤ 2*e := by
      rw [sum_sub_distrib, ← mul_sum]
      linarith [mul_le_mul_of_nonneg_left hr' (show 0 ≤ 1+e by linarith)]

/-- Trace of a signed sum of translated outer products. -/
theorem trace (f H : A → ℝ) (x l : A → J → ℝ)
    (h : ∀ a, ∑ j, x a j * l a j = H a) :
    ∑ j, (∑ a, f a * x a j * l a j) = ∑ a, f a * H a := by
  rw [sum_comm]
  refine sum_congr rfl (fun a _ => ?_)
  simp_rw [mul_assoc, ← mul_sum, h]

/-- P = C + L. E projects onto the common kernel, which C kills and which
contains the image of L. The trace after restricting P to that kernel is
the trace of L, even if the columns of P are chosen independently. -/
theorem kernel (P C L E : I → I → ℝ) (m : ℝ)
    (hs : ∀ i j, P i j = C i j + L i j)
    (hc : ∀ i j, ∑ k, C i k * E k j = 0)
    (hl : ∀ i j, ∑ k, E i k * L k j = L i j)
    (ht : ∑ i, C i i = -10/9 * m) :
    (∑ i, ∑ k, P i k * E k i) = (∑ i, P i i) + 10/9 * m := by
  calc
    _ = ∑ i, ∑ k, L i k * E k i := by
      refine sum_congr rfl (fun i _ => ?_)
      simp_rw [hs, add_mul, sum_add_distrib, hc, zero_add]
    _ = ∑ k, L k k := by
      rw [sum_comm]
      refine sum_congr rfl (fun k _ => ?_)
      simp_rw [mul_comm (L _ k), hl]
    _ = _ := by
      simp_rw [hs, sum_add_distrib, ht]
      ring

#print axioms complement
#print axioms tight
#print axioms diagonal
#print axioms conic
#print axioms shortfall
#print axioms missing
#print axioms trace
#print axioms kernel
end PanelContact
