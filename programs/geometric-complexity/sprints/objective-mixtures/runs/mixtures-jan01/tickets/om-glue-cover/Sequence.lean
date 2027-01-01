import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixtureSequence
open Finset

/-- Extending each surviving basis by a fixed basis on the lost part
    pays the rank drop exactly at coordinate weight 1/2. -/
theorem weighted_projection {B A : Type*} (s : Finset B) (t : Finset A)
    (e : B → A) (w : A → ℝ) (r m : ℕ)
    (h : ∀ i ∈ s, e i ∈ t) (inj : Set.InjOn e s)
    (hw : ∀ i ∈ t, 0 ≤ w i) (fix : ∀ i ∈ s, w (e i) * 2^m = 1) :
    (s.card : ℝ) * 2^r ≤ (∑ i ∈ t, w i) * 2^(r+m) := by
  classical
  have he : s.image e ⊆ t := by
    intro i hi
    obtain ⟨x,hx,rfl⟩ := mem_image.mp hi
    exact h x hx
  have hh := sum_le_sum_of_subset_of_nonneg (f := w) he (fun i hi _ => hw i hi)
  refine le_trans ?_ (mul_le_mul_of_nonneg_right hh (by positivity : 0 ≤ (2:ℝ)^(r+m)))
  rw [sum_image inj, pow_add, mul_comm ((2:ℝ)^r), ← mul_assoc, sum_mul]
  have H : ∑ x ∈ s, w (e x) * 2^m = (s.card : ℝ) := by
    rw [sum_congr rfl fix]
    simp
  rw [H]

variable {ι : Type*} [DecidableEq ι]

theorem basis_term (S T : Finset ι) (x : ι → ℝ) (r : ℕ)
    (hx : ∀ i, 0 ≤ x i) (hu : ∀ i, x i ≤ 1)
    (hs : ∀ i ∈ S, x i ≤ 5/6) (hit : r ≤ (T ∩ S).card) :
    ∏ i ∈ T, x i ≤ (5/6 : ℝ)^r := by
  let y (i : ι) : ℝ := if i ∈ S then 5/6 else 1
  have h : ∀ i ∈ T, x i ≤ y i := by
    intro i _
    by_cases hi : i ∈ S
    · simpa [y, hi] using hs i hi
    · simpa [y, hi] using hu i
  refine (prod_le_prod (fun i _ => hx i) h).trans ?_
  unfold y
  rw [← prod_filter, filter_mem_eq_inter, prod_const]
  exact pow_le_pow_of_le_one (by norm_num) (by norm_num) hit

theorem choose (x y z mid cap : ℝ) (hc : 0 ≤ cap)
    (hm : 0 ≤ mid) (h : x*y*z ≤ mid^3) (hu : mid ≤ cap) :
    x ≤ cap ∨ y ≤ cap ∨ z ≤ cap := by
  by_contra! hbad
  have h₀ : cap*cap < x*y :=
    (mul_le_mul_of_nonneg_left hbad.2.1.le hc).trans_lt
       (mul_lt_mul_of_pos_right hbad.1 (hc.trans_lt hbad.2.1))
  have h₁ : cap*cap*cap < x*y*z :=
    (mul_le_mul_of_nonneg_left hbad.2.2.le (mul_nonneg hc hc)).trans_lt
       (mul_lt_mul_of_pos_right h₀ (hc.trans_lt hbad.2.2))
  have h₂ := pow_le_pow_left₀ hm hu 3
  nlinarith

/-- Each extra rank group has its own support charge. -/
theorem telescope (g : ℕ → ℝ) (p : ℕ → ℝ) (w : ℝ)
    (hw : 0 < w) (hg : ∀ i, 0 ≤ g i) (base : p 0 ≤ 1)
    (step : ∀ i, w * p (i+1) ≤ g i * p i) (n : ℕ) :
    w^n * p n ≤ ∏ i ∈ range n, g i := by
  induction n with
  | zero => simpa using base
  | succ n ih =>
    rw [pow_succ, mul_assoc, prod_range_succ]
    refine (mul_le_mul_of_nonneg_left (step n) (pow_nonneg hw.le n)).trans ?_
    rw [mul_left_comm, mul_comm _ (g n)]
    exact mul_le_mul_of_nonneg_left ih (hg n)

/-- Reoptimizing the parent after an intentional merge keeps a
    linear number of free labels for a linear total merge budget. -/
theorem budget (n m d spent : ℝ) (h : 0 < n)
    (b : 8*n - 25*spent ≤ d*n + 8*m) (hd : d ≤ 2) (hs : 25*spent ≤ n) :
    5*n ≤ 8*m := by
  nlinarith

#print axioms weighted_projection
#print axioms basis_term
#print axioms choose
#print axioms telescope
#print axioms budget
end MixtureSequence
