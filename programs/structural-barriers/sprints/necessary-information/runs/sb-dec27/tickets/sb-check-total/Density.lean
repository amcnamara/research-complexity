import Mathlib.Analysis.SpecialFunctions.Trigonometric.Series
import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Algebra.Order.BigOperators.Expect
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum

/-! A direct check of the total query with a public strategy.
The supplier density is relative to a uniform index. No previous project
lemmas are imported. -/

noncomputable section
open Finset Real
open scoped BigOperators Classical

namespace TotalCheck

variable {J I M : Type} [Fintype J] [Fintype I] [Fintype M]

private theorem product_mean [DecidableEq J] (w : J → I → ℝ) :
    (𝔼 x : J → I, ∏ j, w j (x j)) = ∏ j, 𝔼 i, w j i := by
  simp_rw [Fintype.expect_eq_sum_div_card]
  rw [prod_div_distrib, Fintype.prod_sum (κ := fun _ : J => I) w,
    prod_const, card_univ, Fintype.card_fun, Nat.cast_pow]

/-- A menu of nonnegative weights of individual mean at most one.
The price of choosing from it after seeing the sample is at most
the log of the menu size. Only the chosen weight must be positive. -/
theorem menu [Nonempty I] [Nonempty M] (A : I → M) (w : M → I → ℝ)
    (nn : ∀ m x, 0 ≤ w m x) (mass : ∀ m, 𝔼 x, w m x ≤ 1)
    (pos : ∀ x, 0 < w (A x) x) :
    (𝔼 x, log (w (A x) x)) ≤ log (Fintype.card M) := by
  let n : ℝ := Fintype.card M
  have hn : 0 < n := by unfold n; exact_mod_cast Fintype.card_pos
  have total : (𝔼 x, w (A x) x) ≤ n := by
    calc
      _ ≤ 𝔼 x, ∑ m, w m x :=
        expect_le_expect fun x _ => single_le_sum (f := fun m => w m x)
          (fun m _ => nn m x) (mem_univ (A x))
      _ = ∑ m, 𝔼 x, w m x := expect_sum_comm _ _ _
      _ ≤ ∑ _m : M, (1:ℝ) := sum_le_sum fun m _ => mass m
      _ = n := by simp [n]
  have pt (x : I) : n * (log (w (A x) x) - log n) ≤ w (A x) x - n := by
    have h := mul_le_mul_of_nonneg_left
      (log_le_sub_one_of_pos (div_pos (pos x) hn)) hn.le
    rwa [log_div (pos x).ne' hn.ne', mul_sub n (_ / n), mul_div_cancel₀ _ hn.ne', mul_one] at h
  have avg := expect_le_expect (s := univ) (fun x _ => pt x)
  rw [← mul_expect, expect_sub_distrib, Fintype.expect_const, expect_sub_distrib,
    Fintype.expect_const] at avg
  exact sub_nonpos.mp (nonpos_of_mul_nonpos_right (avg.trans (sub_nonpos.mpr total)) hn)

def sign (v d : Bool) : ℝ := if v = d then 1 else -1

variable {W : Type} [Fintype W] [DecidableEq I]

def bias (B : (I → Bool) → W) (D : W → I → Bool) (i : I) : ℝ :=
  𝔼 v, sign (v i) (D (B v) i)

omit [Fintype W] in
theorem bias_le (B : (I → Bool) → W) (D : W → I → Bool) (i : I) :
    bias B D i ≤ 1 := by
  apply expect_le univ_nonempty
  intro v _
  unfold sign
  split <;> norm_num

private theorem fair (d : Bool) (z : ℝ) :
    (𝔼 a : Bool, exp (z * sign a d - z^2/2)) ≤ 1 := by
  have eq : (𝔼 a : Bool, exp (z * sign a d - z^2/2)) =
      cosh z / exp (z^2/2) := by
    rw [Fintype.expect_eq_sum_div_card, Fintype.sum_bool, cosh_eq]
    cases d <;> simp [sign, exp_sub] <;> ring
  rw [eq, div_le_iff₀ (exp_pos _), one_mul]
  exact cosh_le_exp_half_sq _

/-- A fixed report controls the moment on a fresh table. The menu
bound pays for choosing the report from the actual table. -/
theorem square_cost [Nonempty W] (B : (I → Bool) → W) (D : W → I → Bool) :
    (∑ i, bias B D i ^ 2) ≤ 2 * log (Fintype.card W) := by
  let g := bias B D
  let w (r : W) (i : I) (a : Bool) := exp (g i * sign a (D r i) - g i ^ 2 / 2)
  have pos (r : W) (v : I → Bool) : 0 < ∏ i, w r i (v i) :=
    prod_pos fun i _ => exp_pos _
  have mass (r : W) : (𝔼 v : I → Bool, ∏ i, w r i (v i)) ≤ 1 := by
    rw [product_mean (w r)]
    exact prod_le_one (fun _ _ => expect_nonneg fun _ _ => (exp_pos _).le)
      (fun i _ => fair (D r i) (g i))
  have bound := menu B (fun r v => ∏ i, w r i (v i)) (fun r v => (pos r v).le)
    mass (fun v => pos (B v) v)
  have eq (v : I → Bool) : log (∏ i, w (B v) i (v i)) =
      ∑ i, (g i * sign (v i) (D (B v) i) - g i^2 / 2) := by
    unfold w
    rw [← exp_sum, log_exp]
  simp_rw [eq] at bound
  rw [expect_sum_comm] at bound
  have row (i : I) :
      (𝔼 v, (g i * sign (v i) (D (B v) i) - g i ^ 2 / 2)) = (1/2:ℝ) * g i^2 := by
    rw [expect_sub_distrib, Fintype.expect_const, ← mul_expect]
    change g i * g i - g i ^ 2 / 2 = _
    ring
  simp_rw [row] at bound
  rw [← mul_sum] at bound
  change (∑ i, g i ^ 2) ≤ _
  linarith only [bound]

/-- When there is just one supplier coordinate, count every first
message once, including unused messages. -/
theorem one_row [Nonempty M] [Nonempty W]
    (A : I → M) (B : M → (I → Bool) → W) (D : W → I → Bool)
    (good : (1:ℝ)/3 ≤ 𝔼 i, bias (B (A i)) D i) :
    (Fintype.card I : ℝ) ≤ 18 * Fintype.card M * log (Fintype.card W) := by
  have h := mul_le_mul_of_nonneg_left good (Nat.cast_nonneg (α:=ℝ) (Fintype.card I))
  rw [Fintype.card_mul_expect] at h
  have sq : ∑ i, (6 * bias (B (A i)) D i - 1) ≤
      9 * ∑ m, ∑ i, bias (B m) D i ^ 2 := by
    rw [sum_comm, mul_sum]
    refine sum_le_sum fun i _ => ?_
    have a := single_le_sum (f:=fun m => bias (B m) D i ^ 2)
      (fun m _ => sq_nonneg _) (mem_univ (A i))
    dsimp only at a
    linarith only [a, sq_nonneg (3 * bias (B (A i)) D i - 1)]
  have bound := sum_le_sum (s:=univ) (fun m _ => square_cost (B m) D)
  rw [sum_const, card_univ, nsmul_eq_mul] at bound
  rw [sum_sub_distrib, ← mul_sum, sum_const, card_univ, nsmul_eq_mul] at sq
  linarith only [h, sq, bound]

/-! Distribution of a selected coordinate inside a first-message cell.
Allow empty cells. They have zero density everywhere. -/
section Fibers
variable [DecidableEq J] [DecidableEq M]

def cell (A : (J → I) → M) (m : M) := univ.filter fun x => A x = m

def rho (A : (J → I) → M) (m : M) (j : J) (i : I) : ℝ :=
  (Fintype.card I : ℝ) * (#((cell A m).filter (fun x => x j = i)) : ℝ) / #(cell A m)

omit [Fintype M] in
theorem rho_nn (A : (J → I) → M) (m : M) (j : J) (i : I) :
    0 ≤ rho A m j i := by unfold rho; positivity

variable [Nonempty I]

omit [Fintype M] in
theorem rho_pos (A : (J → I) → M) (x : J → I) (j : J) :
    0 < rho A (A x) j (x j) := by
  have mem : x ∈ cell A (A x) := mem_filter.mpr ⟨mem_univ _, rfl⟩
  have den := card_pos.mpr (show (cell A (A x)).Nonempty from ⟨x, mem⟩)
  have num := card_pos.mpr
    (show ((cell A (A x)).filter fun v => v j = x j).Nonempty from
      ⟨x, mem_filter.mpr ⟨mem, rfl⟩⟩)
  have h := Fintype.card_pos (α:=I)
  unfold rho
  positivity

omit [Fintype M] in
private theorem change_index (A : (J → I) → M) (m : M) (j : J) (f : I → ℝ) :
    (𝔼 i, rho A m j i * f i) =
      (∑ x ∈ cell A m, f (x j)) / #(cell A m) := by
  have pos : (0:ℝ) < Fintype.card I := by exact_mod_cast Fintype.card_pos
  apply mul_left_cancel₀ pos.ne'
  rw [Fintype.card_mul_expect, ← sum_fiberwise_of_maps_to'
    (s := cell A m) (t := univ) (g := fun x => x j) (fun _ _ => mem_univ _) f,
    div_eq_mul_inv, ← mul_assoc, mul_sum, sum_mul]
  refine sum_congr rfl fun i _ => ?_
  rw [sum_const, nsmul_eq_mul]
  unfold rho
  ring

omit [Fintype M] in
theorem rho_mass (A : (J → I) → M) (m : M) (j : J) :
    (𝔼 i, rho A m j i) ≤ 1 := by
  have t := change_index A m j (fun _ => 1)
  simp only [mul_one, sum_const, nsmul_eq_mul] at t
  rw [t]
  rcases eq_or_ne (#(cell A m)) 0 with z|z
  · simp [z]
  · exact (div_self (by exact_mod_cast z : (#(cell A m):ℝ) ≠ 0)).le

theorem reindex (A : (J → I) → M) (j : J) (f : M → I → ℝ) :
    (𝔼 x, f (A x) (x j)) = 𝔼 x, 𝔼 i, rho A (A x) j i * f (A x) i := by
  rw [Fintype.expect_eq_sum_div_card, Fintype.expect_eq_sum_div_card,
    ← sum_fiberwise univ A (fun x => f (A x) (x j)),
    ← sum_fiberwise_of_maps_to' (s := univ) (t := univ) (g := A)
      (fun _ _ => mem_univ _) (fun m => 𝔼 i, rho A m j i * f m i)]
  congr 1
  refine sum_congr rfl fun m _ => ?_
  change (∑ x ∈ cell A m, f (A x) (x j)) =
      ∑ _x ∈ cell A m, 𝔼 i, rho A m j i * f m i
  by_cases z : cell A m = ∅
  · simp [z]
  have a : (#(cell A m) : ℝ) ≠ 0 := by
    exact_mod_cast card_ne_zero.mpr (nonempty_iff_ne_empty.mpr z)
  rw [sum_const, nsmul_eq_mul, change_index, mul_div_cancel₀ _ a]
  refine sum_congr rfl fun x hx => ?_
  rw [(mem_filter.mp hx).2]

/-- The information carried about separate uniform coordinates cannot
exceed the cost of choosing the first message. The coordinate densities
are multiplied only against a fresh uniform word. -/
theorem first_cost [Nonempty M] (A : (J → I) → M) :
    (𝔼 x, ∑ j, log (rho A (A x) j (x j))) ≤ log (Fintype.card M) := by
  have mass (m : M) : (𝔼 x : J → I, ∏ j, rho A m j (x j)) ≤ 1 := by
    rw [product_mean (rho A m)]
    exact prod_le_one (fun j _ => expect_nonneg fun i _ => rho_nn A m j i)
      (fun j _ => rho_mass A m j)
  have nn (m : M) (x : J → I) : 0 ≤ ∏ j, rho A m j (x j) :=
    prod_nonneg fun j _ => rho_nn A m j (x j)
  have pos (x : J → I) : 0 < ∏ j, rho A (A x) j (x j) :=
    prod_pos fun j _ => rho_pos A x j
  have bd := menu A (fun m x => ∏ j, rho A m j (x j)) nn mass pos
  exact le_trans (le_of_eq (expect_congr rfl (fun x _ =>
    (log_prod _ (fun j => rho A (A x) j (x j)) (fun j _ => (rho_pos A x j).ne')).symm))) bd

end Fibers

private theorem tangent {x : ℝ} (hx : 0 ≤ x) (z : ℝ) :
    x * (1 + z - log x) ≤ exp z := by
  rcases hx.eq_or_lt with h|h
  · subst x
    simp [(exp_pos z).le]
  have a := add_one_le_exp (z - log x)
  rw [exp_sub, exp_log h, le_div_iff₀ h] at a
  linarith

private theorem small_loss : exp (-1) + log 2 ≤ log 3 := by
  have he : 5/2 ≤ exp 1 := by
    have p := pow_le_pow_left₀ (show 0 ≤ (9:ℝ)/8 by norm_num)
      (show (9:ℝ)/8 ≤ exp (1/8) by linarith only [add_one_le_exp (1/8)]) 8
    rw [← exp_nat_mul, show (↑(8:ℕ):ℝ)*(1/8)=1 by norm_num] at p
    norm_num at p
    linarith
  have h := le_log_one_add_of_nonneg (by norm_num : (0:ℝ) ≤ 1/2)
  rw [show (1:ℝ)+1/2 = 3/2 by norm_num, log_div (by norm_num) (by norm_num)] at h
  rw [exp_neg]
  have r : (exp 1)⁻¹ ≤ 2/5 := by
    rw [inv_le_iff_one_le_mul₀ (exp_pos _)]
    linarith
  linarith

/-- t is the density inside one supplier cell relative to a fresh
uniform coordinate. Split its logarithmic charge between the positive
correlation and its complement. This handles zero density as well. -/
theorem split_cost {L t g : ℝ} (hL : 0 ≤ L) (ht : 0 ≤ t) (hg : g ≤ 1) :
    t * (L*g + (1 - log 3) - log t) ≤ (1 + exp L * g^2)/2 := by
  have base := tangent ht (-(log 2))
  rw [exp_neg, exp_log (by norm_num : (0:ℝ) < 2)] at base
  rcases le_or_gt g 0 with h|h
  · have a := mul_nonpos_of_nonneg_of_nonpos hL h
    have d : L*g + (1-log 3) - log t ≤ 1 + -log 2 - log t := by
      linarith only [a, small_loss, exp_pos (-1)]
    linarith only [mul_le_mul_of_nonneg_left d ht, base,
      mul_nonneg (exp_pos L).le (sq_nonneg g)]
  have tilt := tangent ht (L + log g - log 2)
  rw [exp_sub, exp_add, exp_log h, exp_log (by norm_num : (0:ℝ) < 2)] at tilt
  have loss : g * (-log g) + log 2 ≤ log 3 := by
    linarith only [tangent h.le (-1), small_loss]
  have nonneg : 0 ≤ 1-g := sub_nonneg.mpr hg
  linarith only [mul_le_mul_of_nonneg_left tilt h.le, mul_le_mul_of_nonneg_left base nonneg,
    mul_le_mul_of_nonneg_left loss ht, h]

section Chain
variable [DecidableEq J] [DecidableEq M] [Nonempty I] [Nonempty W]

omit [Fintype M] in
/-- One selected table, with a possibly very nonuniform index law. -/
private theorem local_bound (A : (J → I) → M) (B : M → J → (I → Bool) → W)
    (D : W → I → Bool) {L : ℝ} (hL : 0 ≤ L) (m : M) (j : J) :
    (𝔼 i, rho A m j i * (L * bias (B m j) D i + (1 - log 3) - log (rho A m j i))) ≤
      (1 + exp L * (2 * log (Fintype.card W) / Fintype.card I)) / 2 := by
  have hi : (0:ℝ) < Fintype.card I := by exact_mod_cast Fintype.card_pos
  let g := bias (B m j) D
  have avg : (𝔼 i, g i ^ 2) ≤ 2 * log (Fintype.card W) / Fintype.card I := by
    rw [Fintype.expect_eq_sum_div_card]
    exact div_le_div_of_nonneg_right (square_cost (B m j) D) hi.le
  calc
    _ ≤ 𝔼 i, (1 + exp L * g i^2) * (2:ℝ)⁻¹ := by
      refine expect_le_expect fun i _ => ?_
      rw [← div_eq_mul_inv]
      exact split_cost hL (rho_nn A m j i) (bias_le (B m j) D i)
    _ ≤ _ := by
      rw [← expect_mul, expect_add_distrib, Fintype.expect_const, ← mul_expect,
        ← div_eq_mul_inv]
      exact div_le_div_of_nonneg_right
        (add_le_add_left (mul_le_mul_of_nonneg_left avg (exp_pos L).le) 1) (by norm_num)

private theorem coordinate (A : (J → I) → M) (B : M → J → (I → Bool) → W)
    (D : W → I → Bool) {L : ℝ} (hL : 0 ≤ L) (j : J) :
    (𝔼 x, (L * bias (B (A x) j) D (x j) + (1 - log 3) - log (rho A (A x) j (x j)))) ≤
      (1 + exp L * (2 * log (Fintype.card W) / Fintype.card I)) / 2 := by
  rw [reindex A j (fun m i => L * bias (B m j) D i + (1 - log 3) - log (rho A m j i))]
  exact expect_le univ_nonempty (fun x _ => local_bound A B D hL (A x) j)

variable [Nonempty J] [Nonempty M]

/-- Fixed strategy on the matched-index test. The reader receives
only the second message and the index. -/
theorem many_rows (A : (J → I) → M) (B : M → J → (I → Bool) → W)
    (D : W → I → Bool)
    (good : (Fintype.card J:ℝ) / 3 ≤ 𝔼 x, ∑ j, bias (B (A x) j) D (x j)) :
    (Fintype.card I : ℝ) ≤ 54 * log (Fintype.card W) *
      exp (3 * (log (Fintype.card M) / Fintype.card J)) := by
  let t : ℝ := Fintype.card J
  let h : ℝ := Fintype.card I
  let a := log (Fintype.card M)
  let z := log (Fintype.card W)
  let L : ℝ := 3 * (a/t + log 3)
  have ht : 0 < t := by unfold t; exact_mod_cast Fintype.card_pos
  have hi : 0 < h := by unfold h; exact_mod_cast Fintype.card_pos
  have ha : 0 ≤ a := log_nonneg (by exact_mod_cast Fintype.card_pos (α:=M))
  have hL : 0 ≤ L := mul_nonneg (by norm_num)
    (add_nonneg (div_nonneg ha ht.le) (log_nonneg (by norm_num)))
  have hsum := sum_le_sum (s:=univ) (fun j _ => coordinate A B D hL j)
  rw [← expect_sum_comm, sum_const, card_univ, nsmul_eq_mul] at hsum
  simp_rw [sum_sub_distrib, sum_add_distrib, ← mul_sum, sum_const, card_univ,
    nsmul_eq_mul, expect_sub_distrib, expect_add_distrib, ← mul_expect,
    Fintype.expect_const] at hsum
  have le : t ≤ t * ((1 + exp L * (2*z/h))/2) := by
    have eq : L * (t/3) + t * (1-log 3) - a = t := by
      unfold L
      field_simp
      ring
    exact le_trans (eq.ge) (le_trans (sub_le_sub
      (add_le_add_right (mul_le_mul_of_nonneg_left good hL) (t*(1-log 3))) (first_cost A)) hsum)
  have d : 1 ≤ (1 + exp L * (2*z/h))/2 :=
    le_of_mul_le_mul_left ((mul_one t).le.trans le) ht
  have r : h ≤ exp L * (2*z) := by
    rw [← mul_div_assoc] at d
    exact (one_le_div hi).mp (by linarith only [d])
  have e : exp L = exp (3*(a/t)) * 27 := by
    unfold L
    rw [mul_add, exp_add]
    have eq : exp (3*log 3) = 27 := by
      rw [show (3:ℝ) = ↑(3:ℕ) by norm_num, exp_nat_mul, exp_log (by norm_num)]
      norm_num
    rw [eq]
  rw [e] at r
  change h ≤ 54*z*exp (3*(a/t))
  linarith only [r]

end Chain

def target (x : J → I) (j : J) (v : I → Bool) (i : I) : Bool :=
  if x j = i then v i else false

section Public

variable {R : Type} [Fintype R] [Nonempty R] [Nonempty I] [DecidableEq J]

def pointwise (w : R → ℝ) (A : R → (J → I) → M)
    (B : R → M → J → (I → Bool) → W) (D : R → W → I → Bool) : Prop :=
  ∀ x j v i, (2:ℝ) / 3 ≤
    ∑ r, if D r (B r (A r x) j v) i = target x j v i then w r else 0

omit [Fintype W] [Fintype M] in
/-- Correlate the last index with the supplier before averaging the
coins. No step conditions on an input chosen after the coins. -/
theorem select_seed (w : R → ℝ) (nn : ∀ r, 0 ≤ w r) (mass : ∑ r, w r = 1)
    (A : R → (J → I) → M) (B : R → M → J → (I → Bool) → W)
    (D : R → W → I → Bool) (valid : pointwise w A B D) :
    ∃ r, (Fintype.card J:ℝ)/3 ≤
      𝔼 x, ∑ j, bias (B r (A r x) j) (D r) (x j) := by
  have test (x : J → I) (j : J) (v : I → Bool) :
      (1:ℝ)/3 ≤ ∑ r, w r * sign (v (x j)) (D r (B r (A r x) j v) (x j)) := by
    have h := valid x j v (x j)
    simp only [target, if_true] at h
    refine le_trans (show (1:ℝ)/3 ≤
      2 * (∑ r, if D r (B r (A r x) j v) (x j) = v (x j) then w r else 0) -
      ∑ r, w r by linarith only [h, mass]) ?_
    rw [mul_sum, ← sum_sub_distrib]
    refine sum_le_sum fun r _ => ?_
    by_cases e : D r (B r (A r x) j v) (x j) = v (x j)
    · simp only [if_pos e, sign, if_pos e.symm, mul_one]; ring_nf; exact le_rfl
    · simp [sign, e, Ne.symm e]
  have localAvg (x : J → I) (j : J) :
      (1:ℝ)/3 ≤ ∑ r, w r * bias (B r (A r x) j) (D r) (x j) := by
    simp_rw [bias, mul_expect]
    rw [← expect_sum_comm]
    exact le_expect univ_nonempty fun v _ => test x j v
  let score (r : R) := 𝔼 x, ∑ j, bias (B r (A r x) j) (D r) (x j)
  have lower : (Fintype.card J:ℝ)/3 ≤ ∑ r, w r * score r := by
    simp_rw [score, mul_expect, mul_sum]
    rw [← expect_sum_comm]
    refine le_expect univ_nonempty fun x _ => ?_
    rw [sum_comm]
    exact (show (Fintype.card J:ℝ)/3 = ∑ _j : J, (1:ℝ)/3 by
      rw [sum_const, card_univ, nsmul_eq_mul]; ring).le.trans
        (sum_le_sum fun j _ => localAvg x j)
  obtain ⟨r, _, high⟩ := exists_max_image univ score univ_nonempty
  refine ⟨r, lower.trans ?_⟩
  have m := sum_le_sum (s:=univ) (fun z hz => mul_le_mul_of_nonneg_left (high z hz) (nn z))
  rwa [← sum_mul, mass, one_mul] at m

/-- Finite laws on deterministic strategies, arbitrary row count. -/
theorem public_many [Nonempty M] [Nonempty W] [Nonempty J] [DecidableEq M]
    (w : R → ℝ) (nn : ∀ r, 0 ≤ w r) (mass : ∑ r, w r = 1)
    (A : R → (J → I) → M) (B : R → M → J → (I → Bool) → W)
    (D : R → W → I → Bool) (valid : pointwise w A B D) :
    (Fintype.card I : ℝ) ≤ 54 * log (Fintype.card W) *
      exp (3 * (log (Fintype.card M) / Fintype.card J)) := by
  obtain ⟨r, h⟩ := select_seed w nn mass A B D valid
  exact many_rows (A r) (B r) (D r) h

/-- Finite laws on deterministic strategies, one row. -/
theorem public_one [Nonempty M] [Nonempty W]
    (w : R → ℝ) (nn : ∀ r, 0 ≤ w r) (mass : ∑ r, w r = 1)
    (A : R → (Unit → I) → M) (B : R → M → Unit → (I → Bool) → W)
    (D : R → W → I → Bool) (valid : pointwise w A B D) :
    (Fintype.card I : ℝ) ≤ 18 * Fintype.card M * log (Fintype.card W) := by
  obtain ⟨r, h⟩ := select_seed w nn mass A B D valid
  simp only [Fintype.card_unit, Nat.cast_one, Fintype.sum_unique] at h
  let e := Equiv.funUnique Unit I
  refine one_row (fun i => A r (e.symm i)) (fun m => B r m default) (D r) ?_
  refine h.trans_eq (Fintype.expect_equiv e _ _ ?_)
  intro x
  dsimp only
  rw [e.symm_apply_apply]
  rfl

/-- Count every bit, including any control bits, in the sent strings. -/
theorem bits_many [Nonempty J] {p q : ℕ}
    (w : R → ℝ) (nn : ∀ r, 0 ≤ w r) (mass : ∑ r, w r = 1)
    (A : R → (J → I) → (Fin p → Bool))
    (B : R → (Fin p → Bool) → J → (I → Bool) → (Fin q → Bool))
    (D : R → (Fin q → Bool) → I → Bool) (valid : pointwise w A B D) :
    (Fintype.card I : ℝ) * (2 : ℝ)^(-(3 * (p:ℝ)) / Fintype.card J) /
      (54 * log 2) ≤ q := by
  have h := public_many w nn mass A B D valid
  simp only [Fintype.card_fun, Fintype.card_fin, Fintype.card_bool,
    Nat.cast_pow, Nat.cast_ofNat, log_pow] at h
  have ht : (0:ℝ) < 54 * log 2 := by positivity
  rw [div_le_iff₀ ht, rpow_def_of_pos (by norm_num : (0:ℝ) < 2),
    show log 2 * (-(3 * (p:ℝ)) / Fintype.card J) =
      -(3 * (p * log 2 / Fintype.card J)) by ring, exp_neg, ← div_eq_mul_inv,
    div_le_iff₀ (exp_pos _)]
  linarith only [h]

theorem bits_one {p q : ℕ}
    (w : R → ℝ) (nn : ∀ r, 0 ≤ w r) (mass : ∑ r, w r = 1)
    (A : R → (Unit → I) → (Fin p → Bool))
    (B : R → (Fin p → Bool) → Unit → (I → Bool) → (Fin q → Bool))
    (D : R → (Fin q → Bool) → I → Bool) (valid : pointwise w A B D) :
    (Fintype.card I : ℝ) * (2 : ℝ)^(-(p:ℝ)) / (18 * log 2) ≤ q := by
  have h := public_one w nn mass A B D valid
  simp only [Fintype.card_fun, Fintype.card_fin, Fintype.card_bool,
    Nat.cast_pow, Nat.cast_ofNat, log_pow] at h
  have ht : (0:ℝ) < 18 * log 2 := by positivity
  rw [div_le_iff₀ ht, rpow_neg (by norm_num : (0:ℝ) ≤ 2), rpow_natCast,
    ← div_eq_mul_inv, div_le_iff₀ (by positivity)]
  linarith only [h]

end Public

#print axioms menu
#print axioms square_cost
#print axioms one_row
#print axioms first_cost
#print axioms split_cost
#print axioms many_rows
#print axioms select_seed
#print axioms public_many
#print axioms public_one
#print axioms bits_many
#print axioms bits_one

end TotalCheck
