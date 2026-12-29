import Uniform
import Buckets
import Mathlib.Tactic.FieldSimp

/-! Applying the marginal theorem to the two stated differences of means. -/

namespace MeanCheck
open Finset Real

variable {A X Y : Type}

def count (f : A → X → ℕ) (as : List A) (x : X) : ℕ :=
  (as.map (fun a => f a x)).sum

private lemma count_le (f : A → X → ℕ) (h : ∀ a x, f a x ≤ 1) (as : List A) (x : X) :
    count f as x ≤ as.length := by
  induction as with
  | nil => simp [count]
  | cons a as ih =>
    simp only [count, List.map_cons, List.sum_cons, List.length_cons] at *
    have := h a x
    omega

private noncomputable def score (M D : ℝ) (w : X → ℕ) (f : A → X → ℕ) (a : A) (x : X) : ℝ :=
  (M * f a x - w x) / D

private lemma mean [Fintype X] (M D : ℝ) (w : X → ℕ) (f : A → X → ℕ)
    (a : A) (p : X → ℝ) :
    (∑ x, p x * score M D w f a x) =
      (M * (∑ x, p x * f a x) - (∑ x, p x * w x)) / D := by
  simp only [score, div_eq_mul_inv, mul_sum, sum_mul, ← sum_sub_distrib]
  exact sum_congr rfl fun _ _ => by ring

private lemma list_score (M D : ℝ) (u : X → ℕ) (v : Y → ℕ)
    (f : A → X → ℕ) (g : A → Y → ℕ) (as : List A) (x : X) (y : Y) :
    total (fun a i => score M D u f a i.1 - score M D v g a i.2) as (x,y) =
      (M * count f as x - (as.length : ℝ) * u x -
       (M * count g as y - (as.length : ℝ) * v y)) / D := by
  induction as with
  | nil => simp [total, count]
  | cons a as ih =>
    rw [show total (fun a i => score M D u f a i.1 - score M D v g a i.2)
        (a :: as) (x,y) = (score M D u f a x - score M D v g a y) +
        total (fun a i => score M D u f a i.1 - score M D v g a i.2) as (x,y)
        by simp [total], ih]
    simp only [score, count, List.map_cons, List.sum_cons, List.length_cons,
      Nat.cast_succ, Nat.cast_add]
    ring

/-- The unscaled promise supplies one list and one cut for every bucket.
The functions f and g evaluate the same test on the two different domains. -/
theorem from_means [Fintype X] [Fintype Y] [Nonempty X] [Nonempty Y]
    (u : X → ℕ) (v : Y → ℕ) (f : A → X → ℕ) (g : A → Y → ℕ)
    (P W N b : ℕ) (hu : ∀ x, u x ≤ P) (hv : ∀ y, v y ≤ P)
    (hf : ∀ a x, f a x ≤ 1) (hg : ∀ a y, g a y ≤ 1)
    (hw : 0 < W) (hn : 0 < N) (hb : 0 < b) (width : 2*b ≤ W)
    (size : Fintype.card (X × Y) ≤ 4^P)
    (samples : 64*((P : ℝ)+1) ≤ N * ((W : ℝ)/(2*P + (W : ℝ)))^2)
    (adv : ∀ p q, Law p → Law q → ∃ a, (W : ℝ) ≤
      (∑ y, q y * v y) - (∑ x, p x * u x) +
      ((P : ℝ) + W) * ((∑ x, p x * f a x) - (∑ y, q y * g a y))) :
    ∃ as : List A, as.length = N ∧ ∃ cut : ℕ → ℕ, (∀ j, cut j ≤ N+1) ∧
      (∀ x, cut (u x / b) ≤ count f as x) ∧
      (∀ y, count g as y < cut (v y / b)) := by
  let M : ℝ := (P : ℝ) + W
  let D : ℝ := 2 * (P : ℝ) + W
  have p0 : 0 ≤ (P : ℝ) := Nat.cast_nonneg P
  have w0 : 0 < (W : ℝ) := by exact_mod_cast hw
  have n0 : 0 < (N : ℝ) := by exact_mod_cast hn
  have m0 : 0 ≤ M := by unfold M; linarith
  have d0 : 0 < D := by unfold D; linarith
  have ratio : (W : ℝ) / D ≤ 1 := by
    rw [div_le_iff₀ d0]; unfold D; linarith
  have bound (a x y) : |score M D u f a x - score M D v g a y| ≤ 1 := by
    have ux : (u x : ℝ) ≤ P := by exact_mod_cast hu x
    have vy : (v y : ℝ) ≤ P := by exact_mod_cast hv y
    have fx : (f a x : ℝ) ≤ 1 := by exact_mod_cast hf a x
    have gy : (g a y : ℝ) ≤ 1 := by exact_mod_cast hg a y
    have fx' := mul_le_mul_of_nonneg_left fx m0
    have gy' := mul_le_mul_of_nonneg_left gy m0
    have fx0 := mul_nonneg m0 (Nat.cast_nonneg (α := ℝ) (f a x))
    have gy0 := mul_nonneg m0 (Nat.cast_nonneg (α := ℝ) (g a y))
    have du : D = M + P := by unfold M D; ring
    unfold score
    rw [← sub_div, abs_div, abs_of_pos d0, div_le_iff₀ d0, one_mul, abs_le]
    constructor <;> linarith [Nat.cast_nonneg (α := ℝ) (u x), Nat.cast_nonneg (α := ℝ) (v y)]
  have response : ∀ p q, Law p → Law q → ∃ a, (W : ℝ) / D ≤
      (∑ x, p x * score M D u f a x) - ∑ y, q y * score M D v g a y := by
    intro p q hp hq
    obtain ⟨a, ha⟩ := adv p q hp hq
    refine ⟨a, ?_⟩
    rw [mean, mean, ← sub_div, div_le_div_iff_of_pos_right d0]
    unfold M
    linarith
  have enough : (Fintype.card (X × Y) : ℝ) < exp (N * (((W : ℝ)/D)^2/32)) := by
    have two : 2 ≤ exp 1 := by linarith [add_one_le_exp 1]
    have four : 4 ≤ exp 2 := by
      rw [show (2 : ℝ) = 1 + 1 by norm_num, exp_add]
      nlinarith
    calc
      _ ≤ (4 : ℝ)^P := by exact_mod_cast size
      _ ≤ (exp 2)^P := pow_le_pow_left₀ (by norm_num) four _
      _ = exp ((P : ℝ) * 2) := (exp_nat_mul 2 P).symm
      _ < _ := exp_lt_exp.mpr (by unfold D; linarith only [samples])
  obtain ⟨as, len, pairs⟩ := uniform_list (score M D u f) (score M D v g)
    ((W : ℝ) / D) (div_pos w0 d0) ratio bound response N enough
  refine ⟨as, len, cuts u (count f as) v (count g as) b N hb
    (fun x => len ▸ count_le f hf as x) (fun y => len ▸ count_le g hg as y)
    (M / N) (div_nonneg m0 n0.le) ?_⟩
  intro x y
  have gap := pairs x y
  rw [list_score, len, show (N : ℝ) * ((W : ℝ) / D / 2) = (N * (W : ℝ) / 2) / D by ring,
    div_lt_div_iff_of_pos_right d0] at gap
  have wide : 2*(b : ℝ) ≤ W := by exact_mod_cast width
  rw [div_mul_eq_mul_div, div_mul_eq_mul_div,
    show M * count f as x / N - u x - (M * count g as y / N - v y) =
      (M * count f as x - N * (u x : ℝ) - (M * count g as y - N * (v y : ℝ))) / N
      by field_simp, le_div_iff₀ n0]
  refine le_trans ?_ gap.le
  rw [le_div_iff₀ (by norm_num : (0:ℝ) < 2),
    show (b : ℝ)*N*2 = N*(2*(b : ℝ)) by ring]
  exact mul_le_mul_of_nonneg_left wide n0.le

#print axioms from_means

end MeanCheck
