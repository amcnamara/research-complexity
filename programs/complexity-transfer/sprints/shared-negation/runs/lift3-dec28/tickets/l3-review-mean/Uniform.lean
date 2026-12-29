import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Selecting one finite list from an advantage for every two marginals.
Scores here already include the weight adjustment and common scaling. -/

namespace MeanCheck
open Finset Real

variable {A X Y I : Type}

def Law [Fintype X] (p : X → ℝ) : Prop := (∀ x, 0 ≤ p x) ∧ ∑ x, p x = 1

private theorem reply [Fintype X] [Fintype Y] [Nonempty X] [Nonempty Y]
    (L : A → X → ℝ) (R : A → Y → ℝ) (r : ℝ)
    (adv : ∀ p q, Law p → Law q → ∃ a,
      r ≤ (∑ x, p x * L a x) - ∑ y, q y * R a y)
    (u : X × Y → ℝ) (hu : ∀ i, 0 < u i) :
    ∃ a, r * (∑ i, u i) ≤ ∑ i, u i * (L a i.1 - R a i.2) := by
  let s := ∑ i, u i
  have hs : 0 < s := sum_pos (fun i _ => hu i) univ_nonempty
  let p := fun x => (∑ y, u (x, y)) * s⁻¹
  let q := fun y => (∑ x, u (x, y)) * s⁻¹
  have mass : (∑ x, ∑ y, u (x,y)) = s := (Fintype.sum_prod_type u).symm
  have hp : Law p := by
    refine ⟨fun x => mul_nonneg (sum_nonneg fun y _ => (hu (x,y)).le)
      (inv_nonneg.mpr hs.le), ?_⟩
    unfold p
    rw [← sum_mul, mass, mul_inv_cancel₀ hs.ne']
  have hq : Law q := by
    refine ⟨fun y => mul_nonneg (sum_nonneg fun x _ => (hu (x,y)).le)
      (inv_nonneg.mpr hs.le), ?_⟩
    unfold q
    rw [← sum_mul, sum_comm, mass, mul_inv_cancel₀ hs.ne']
  obtain ⟨a, ha⟩ := adv p q hp hq
  refine ⟨a, (mul_le_mul_of_nonneg_right ha hs.le).trans_eq ?_⟩
  have clear (w z : ℝ) : w * s⁻¹ * z * s = w * z := by
    rw [show w * s⁻¹ * z * s = w * z * (s⁻¹ * s) by ring, inv_mul_cancel₀ hs.ne', mul_one]
  rw [sub_mul, sum_mul, sum_mul, Fintype.sum_prod_type]
  unfold p q
  simp_rw [clear, sum_mul, mul_sub, sum_sub_distrib]
  rw [sum_comm (f := fun y x => u (x, y) * R a y)]

private theorem exp_bound {r z : ℝ} (hr : 0 < r) (hr' : r ≤ 1)
    (hz : |z| ≤ 1) :
    exp (-(r/8) * z) ≤ 1 - r/8 * z + 2 * (r/8)^2 := by
  let e := r/8
  let t := e*z
  have he : 0 < e := by unfold e; linarith
  have hm : -e ≤ t := by nlinarith [(abs_le.mp hz).1, show t = e*z from rfl]
  have hp : t ≤ e := by nlinarith [(abs_le.mp hz).2, show t = e*z from rfl]
  have ht : 1/2 ≤ t + 1 := by linarith [show e = r/8 from rfl]
  rw [neg_mul, exp_neg]
  change (exp t)⁻¹ ≤ 1 - t + 2*e^2
  rw [← one_div]
  calc
    1 / exp t ≤ 1 / (t + 1) := one_div_le_one_div_of_le (by linarith) (add_one_le_exp t)
    _ ≤ _ := by
      apply (div_le_iff₀ (by linarith : 0 < t + 1)).mpr
      nlinarith [mul_nonneg (sub_nonneg.mpr hp) (sub_nonneg.mpr hm),
        mul_le_mul_of_nonneg_left ht (sq_nonneg e)]

private theorem step [Fintype I] {r : ℝ} (hr : 0 < r) (hr' : r ≤ 1)
    (u z : I → ℝ) (hu : ∀ i, 0 < u i) (hz : ∀ i, |z i| ≤ 1)
    (mean : r * (∑ i, u i) ≤ ∑ i, u i * z i) :
    ∑ i, u i * exp (-(r/8) * z i) ≤ (∑ i, u i) * exp (-(3*r^2/32)) := by
  calc
    _ ≤ ∑ i, u i * (1 - r/8 * z i + 2 * (r/8)^2) :=
      sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (exp_bound hr hr' (hz i)) (hu i).le
    _ = (∑ i, u i) * (1 + 2 * (r/8)^2) - (r/8) * (∑ i, u i * z i) := by
      rw [sum_mul, mul_sum, ← sum_sub_distrib]
      exact sum_congr rfl fun _ _ => by ring
    _ ≤ (∑ i, u i) * (-(3*r^2/32) + 1) := by
      linarith only [mul_le_mul_of_nonneg_left mean (by linarith : 0 ≤ r/8)]
    _ ≤ _ := mul_le_mul_of_nonneg_left (add_one_le_exp _) (sum_nonneg fun i _ => (hu i).le)

def total (z : A → I → ℝ) (as : List A) (i : I) : ℝ :=
  (as.map (fun a => z a i)).sum

private theorem potential [Fintype I] {r : ℝ} (hr : 0 < r) (hr' : r ≤ 1)
    (z : A → I → ℝ) (hz : ∀ a i, |z a i| ≤ 1)
    (play : ∀ u : I → ℝ, (∀ i, 0 < u i) →
      ∃ a, r * (∑ i, u i) ≤ ∑ i, u i * z a i) (n : ℕ) :
    ∃ as : List A, as.length = n ∧
      (∑ i, exp (-(r/8) * total z as i)) ≤
      (Fintype.card I : ℝ) * exp (n * (-(3*r^2/32))) := by
  induction n with
  | zero => exact ⟨[], by simp [total]⟩
  | succ n ih =>
    obtain ⟨as, len, pot⟩ := ih
    let u := fun i => exp (-(r/8) * total z as i)
    have hu : ∀ i, 0 < u i := fun i => exp_pos _
    obtain ⟨a, ha⟩ := play u hu
    refine ⟨a :: as, by simp [len], ?_⟩
    calc
      _ = ∑ i, u i * exp (-(r/8) * z a i) := by
        refine sum_congr rfl fun i _ => ?_
        rw [show total z (a :: as) i = z a i + total z as i by simp [total],
          add_comm, mul_add, exp_add]
      _ ≤ _ := (step hr hr' u (z a) hu (hz a) ha).trans (by
        rw [Nat.cast_succ, add_mul, one_mul, exp_add, ← mul_assoc]
        exact mul_le_mul_of_nonneg_right pot (exp_pos _).le)

/-- A positive margin against every pair of marginal laws gives a single
list, losing less than half the margin, simultaneously for all pairs. -/
theorem uniform_list [Fintype X] [Fintype Y] [Nonempty X] [Nonempty Y]
    (L : A → X → ℝ) (R : A → Y → ℝ) (r : ℝ) (hr : 0 < r) (hr' : r ≤ 1)
    (bounded : ∀ a x y, |L a x - R a y| ≤ 1)
    (adv : ∀ p q, Law p → Law q → ∃ a,
      r ≤ (∑ x, p x * L a x) - ∑ y, q y * R a y)
    (n : ℕ) (enough : (Fintype.card (X × Y) : ℝ) < exp (n * (r^2 / 32))) :
    ∃ as : List A, as.length = n ∧ ∀ x y,
      (n : ℝ) * (r/2) < total (fun a i => L a i.1 - R a i.2) as (x, y) := by
  let z := fun (a : A) (i : X × Y) => L a i.1 - R a i.2
  obtain ⟨as, len, pot⟩ := potential hr hr' z (fun a i => bounded a i.1 i.2)
    (reply L R r adv) n
  refine ⟨as, len, ?_⟩
  intro x y
  have h : exp (-(r/8) * total z as (x, y)) < exp (-(r/8) * (n * (r/2))) := by
    calc
      _ ≤ ∑ i, exp (-(r/8) * total z as i) :=
        single_le_sum (f := fun i => exp (-(r/8) * total z as i))
          (fun _ _ => (exp_pos _).le) (mem_univ _)
      _ ≤ _ := pot
      _ < exp (n * (r^2/32)) * exp (n * (-(3*r^2/32))) :=
        mul_lt_mul_of_pos_right enough (exp_pos _)
      _ = _ := by rw [← exp_add]; congr 1; ring
  by_contra hbad
  exact not_le_of_gt (exp_lt_exp.mp h)
    (mul_le_mul_of_nonpos_left (le_of_not_gt hbad) (by linarith : -(r/8) ≤ 0))

#print axioms uniform_list

end MeanCheck
