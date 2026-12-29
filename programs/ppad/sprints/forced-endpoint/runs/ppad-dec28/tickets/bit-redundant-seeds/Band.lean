import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The same-name estimate in labels.md. The two triangular blocks across
a cut only use rows and columns in the specified band. -/
namespace Band
open Finset
open scoped Classical
noncomputable section

variable {R T : Type} [Fintype R] [Fintype T]

def dot (a b : R → ℝ) := ∑ i, a i * b i
def act (M : R → R → ℝ) (b : R → ℝ) (i : R) := ∑ j, M i j * b j
def form (a : R → ℝ) (M : R → R → ℝ) (b : R → ℝ) := dot a (act M b)

def select (S : R → Prop) (b : R → ℝ) (i : R) : ℝ := if S i then b i else 0

def contract (M : R → R → ℝ) : Prop :=
  ∀ b, dot (act M b) (act M b) ≤ dot b b

theorem small (a b : R → ℝ) (M : R → R → ℝ) (h : contract M) :
    2 * |form a M b| ≤ dot a a + dot b b := by
  have l : 2 * form a M b ≤ dot a a + dot (act M b) (act M b) := by
    unfold form dot
    rw [mul_sum, ← sum_add_distrib]
    exact sum_le_sum fun i _ => by nlinarith only [sq_nonneg (a i - act M b i)]
  have u : -(2 * form a M b) ≤ dot a a + dot (act M b) (act M b) := by
    unfold form dot
    rw [mul_sum, ← sum_add_distrib, ← sum_neg_distrib]
    exact sum_le_sum fun i _ => by nlinarith only [sq_nonneg (a i + act M b i)]
  rcases le_total 0 (form a M b) with hl | hl
  · rw [abs_of_nonneg hl]
    exact l.trans (add_le_add_left (h b) _)
  · rw [abs_of_nonpos hl, mul_neg]
    exact u.trans (add_le_add_left (h b) _)

theorem split (a b : R → ℝ) (M : R → R → ℝ) (sym : ∀ i j, M i j = M j i)
    (ha : ∀ i, act M a i = a i) (hb : ∀ i, act M b i = 0)
    (cut : R → Prop) :
    dot (select cut a) b =
    form (select (fun i => ¬cut i) a) M (select cut b) -
    form (select cut a) M (select (fun i => ¬cut i) b) := by
  have x : dot (select cut a) b = form a M (select cut b) := by
    unfold form dot act
    simp_rw [mul_sum]
    rw [sum_comm]
    refine sum_congr rfl fun i _ => ?_
    rw [show (∑ j, a j * (M j i * select cut b i)) = act M a i * select cut b i by
      unfold act
      rw [sum_mul]
      exact sum_congr rfl fun j _ => by rw [sym i j]; ring, ha]
    unfold select
    split <;> ring
  have z : form (select cut a) M b = 0 := by simp [form, dot, hb]
  rw [x, ← sub_zero (form a M (select cut b)), ← z]
  unfold form dot act
  simp_rw [mul_sum]
  rw [← sum_sub_distrib, ← sum_sub_distrib]
  refine sum_congr rfl fun i _ => ?_
  rw [← sum_sub_distrib, ← sum_sub_distrib]
  refine sum_congr rfl fun j _ => ?_
  by_cases hi : cut i <;> by_cases hj : cut j <;> simp [select, hi, hj]

def band (deg : R → ℕ) (l t : ℕ) (i : R) := t < deg i + l ∧ deg i ≤ t + l

theorem crop (a b : R → ℝ) (M : R → R → ℝ) (cut inBand : R → Prop)
    (cross : ∀ i j, cut i → ¬cut j → M i j ≠ 0 → inBand i ∧ inBand j) :
    form (select cut a) M (select (fun i => ¬cut i) b) =
    form (select (fun i => inBand i ∧ cut i) a) M
      (select (fun i => inBand i ∧ ¬cut i) b) := by
  unfold form dot act
  simp_rw [mul_sum]
  refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
  by_cases hi : cut i
  · by_cases hj : cut j
    · simp [select, hj]
    by_cases hn : M i j = 0
    · simp [hn]
    obtain ⟨bi,bj⟩ := cross i j hi hj hn
    simp [select, hi, hj, bi, bj]
  · simp [select, hi]

theorem apart (a : R → ℝ) (cut S : R → Prop) :
    dot (select (fun i => S i ∧ cut i) a) (select (fun i => S i ∧ cut i) a) +
    dot (select (fun i => S i ∧ ¬cut i) a) (select (fun i => S i ∧ ¬cut i) a) =
    dot (select S a) (select S a) := by
  unfold dot
  rw [← sum_add_distrib]
  refine sum_congr rfl fun i _ => ?_
  by_cases h : cut i <;> simp [select, h]

theorem one (a b : R → ℝ) (M : R → R → ℝ) (sym : ∀ i j, M i j = M j i)
    (ha : ∀ i, act M a i = a i) (hb : ∀ i, act M b i = 0) (h : contract M)
    (deg : R → ℕ) (l t : ℕ)
    (narrow : ∀ i j, M i j ≠ 0 → deg i ≤ deg j + l) :
    2 * |dot (select (fun i => deg i ≤ t) a) b| ≤
    dot (select (band deg l t) a) (select (band deg l t) a) +
    dot (select (band deg l t) b) (select (band deg l t) b) := by
  let S := band deg l t
  let c (i : R) := deg i ≤ t
  have d1 : ∀ i j, c i → ¬c j → M i j ≠ 0 → S i ∧ S j := by
    intro i j hi hj nz
    have := narrow j i (by rwa [sym])
    unfold S band c at *
    omega
  have d2 : ∀ i j, (¬c i) → ¬(¬c j) → M i j ≠ 0 → S i ∧ S j := by
    intro i j hi hj nz
    have := narrow i j nz
    unfold S band c at *
    omega
  have rev := crop a b M (fun i => ¬c i) S d2
  simp only [not_not] at rev
  rw [split a b M sym ha hb c, rev, crop a b M c S d1]
  have lhs := small (select (fun i => S i ∧ ¬c i) a)
    (select (fun i => S i ∧ c i) b) M h
  have rhs := small (select (fun i => S i ∧ c i) a)
    (select (fun i => S i ∧ ¬c i) b) M h
  refine le_trans (mul_le_mul_of_nonneg_left (abs_sub _ _) (by norm_num : (0:ℝ) ≤ 2)) ?_
  rw [mul_add]
  refine (add_le_add lhs rhs).trans_eq ?_
  change _ = dot (select S a) (select S a) + dot (select S b) (select S b)
  rw [← apart a c S, ← apart b c S]
  ring

theorem average (a : R → ℝ) (w : T → ℝ) (cover : T → R → Prop)
    (K : R → Prop) (δ : ℝ)
    (piece : ∀ t i, cover t i → K i)
    (budget : ∀ i, (∑ t, if cover t i then w t else 0) ≤ δ) :
    (∑ t, w t * dot (select (cover t) a) (select (cover t) a)) ≤
    δ * dot (select K a) (select K a) := by
  unfold dot
  simp_rw [mul_sum]
  rw [sum_comm]
  refine sum_le_sum fun i _ => ?_
  by_cases h : K i
  · calc
      _ = (∑ t, if cover t i then w t else 0) * (a i * a i) := by
        rw [sum_mul]
        refine sum_congr rfl fun t _ => ?_
        by_cases hc : cover t i <;> simp [select, hc]
      _ ≤ _ := by
        simpa [select, h] using mul_le_mul_of_nonneg_right (budget i) (mul_self_nonneg (a i))
  · have k (t) : ¬cover t i := fun hc => h (piece t i hc)
    simp [select, h, k]

theorem result (a b : R → ℝ) (M : R → R → ℝ) (sym : ∀ i j, M i j = M j i)
    (ha : ∀ i, act M a i = a i) (hb : ∀ i, act M b i = 0) (h : contract M)
    (deg : R → ℕ) (l d : ℕ) (cut : T → ℕ) (top : ∀ u, cut u ≤ d)
    (narrow : ∀ i j, M i j ≠ 0 → deg i ≤ deg j + l)
    (w : T → ℝ) (pos : ∀ u, 0 ≤ w u) (δ : ℝ)
    (budget : ∀ i, (∑ u, if band deg l (cut u) i then w u else 0) ≤ δ) :
    2 * |∑ u, w u * dot (select (fun i => deg i ≤ cut u) a) b| ≤
    δ * (dot (select (fun i => deg i ≤ d+l) a) (select (fun i => deg i ≤ d+l) a) +
         dot (select (fun i => deg i ≤ d+l) b) (select (fun i => deg i ≤ d+l) b)) := by
  let C (u) := band deg l (cut u)
  let K (i) := deg i ≤ d+l
  have sub : ∀ u i, C u i → K i := fun u _ hi => hi.2.trans (Nat.add_le_add_right (top u) _)
  refine (mul_le_mul_of_nonneg_left (abs_sum_le_sum_abs _ _) (by norm_num : (0:ℝ) ≤ 2)).trans ?_
  rw [mul_sum, mul_add]
  refine le_trans ?_ (add_le_add (average a w C K δ sub budget)
     (average b w C K δ sub budget))
  rw [← sum_add_distrib]
  refine sum_le_sum fun u _ => ?_
  rw [abs_mul, abs_of_nonneg (pos u), mul_left_comm, ← mul_add]
  exact mul_le_mul_of_nonneg_left (one a b M sym ha hb h deg l (cut u) narrow) (pos u)

#print axioms result
#print axioms small
#print axioms split
#print axioms crop
#print axioms apart
#print axioms one
#print axioms average
end
end Band
