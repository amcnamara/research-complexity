import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.Ring.Pow
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/- Extract a single list by averaging each step over a real finite law.
   Cost may be unbounded as a function of input length on rare draws. -/
noncomputable section
namespace Law
open Finset

variable {A X : Type} [Fintype A] [Fintype X]

theorem pick (p cost : A → ℝ) (pos : ∀ i, 0 ≤ p i)
    (mass : ∑ i, p i = 1) {h : ℝ} (mean : ∑ i, p i * cost i ≤ h) :
    ∃ i, cost i ≤ h := by
  classical
  have somepos : ∃ i, 0 < p i := by
    by_contra! all
    have : ∑ i, p i ≤ 0 := sum_nonpos fun i _ => all i
    linarith
  obtain ⟨j, hj⟩ := somepos
  by_contra! bad
  have lt : ∑ i, p i * h < ∑ i, p i * cost i :=
    sum_lt_sum (fun i _ => mul_le_mul_of_nonneg_left (bad i).le (pos i))
      ⟨j, mem_univ _, mul_lt_mul_of_pos_left (bad j) hj⟩
  rw [← sum_mul, mass, one_mul] at lt
  exact (not_lt.mpr mean) lt

-- The sum over X covers all data. The same list pays for all of them.
theorem list_bound (p g : A → ℝ) (F : X → A → ℝ) (q M : ℝ)
    (pos : ∀ i, 0 ≤ p i) (mass : ∑ i, p i = 1)
    (price : ∑ i, p i * g i ≤ M) (hq : 0 ≤ q)
    (nonneg : ∀ x i, 0 ≤ F x i)
    (decay : ∀ x, ∑ i, p i * F x i ≤ q)
    (m : Nat) (w : X → ℝ) (hw : ∀ x, 0 ≤ w x) :
    ∃ l : List A, l.length = m ∧
      (∑ x, w x * (l.map (F x)).prod) + (l.map g).sum ≤
        q^m * (∑ x, w x) + m*M := by
  induction m generalizing w with
  | zero => exact ⟨[], by simp⟩
  | succ m ih =>
    let next (i : A) (x : X) := w x * F x i
    have step : ∑ i, p i * (∑ x, next i x) ≤ q * ∑ x, w x := by
      simp only [next, mul_sum]
      rw [sum_comm]
      refine sum_le_sum fun x _ => ?_
      simp_rw [mul_left_comm (p _) (w x)]
      rw [← mul_sum, mul_comm q]
      exact mul_le_mul_of_nonneg_left (decay x) (hw x)
    let fee (i : A) := q^m * (∑ x, next i x) + g i
    have mean : ∑ i, p i * fee i ≤ q^(m+1) * (∑ x, w x) + M := by
      simp only [fee, mul_add, sum_add_distrib]
      refine add_le_add ?_ price
      simp_rw [mul_left_comm (p _) (q^m)]
      rw [← mul_sum, pow_succ, mul_assoc]
      exact mul_le_mul_of_nonneg_left step (pow_nonneg hq _)
    obtain ⟨i, h⟩ := pick p fee pos mass mean
    obtain ⟨l, len, total⟩ := ih (next i) (fun x => mul_nonneg (hw x) (nonneg x i))
    refine ⟨i::l, by simp [len], ?_⟩
    simp only [List.map_cons, List.prod_cons, List.sum_cons, Nat.cast_succ]
    unfold fee at h
    unfold next at total h
    simp only [← mul_assoc]
    linarith

-- One correct vote has factor (1+4*t^2)/(1+t), an error has
-- factor (1+4*t^2)*(1+t). Here t=1/B, success ≥ 1/2+4t.
theorem shrink (p t : ℝ) (ht : 0 < t) (hsmall : t ≤ 1/8)
    (win : 1/2+4*t ≤ p) :
    (1+4*t^2) * (p/(1+t) + (1-p)*(1+t)) ≤ 1-t^2 := by
  have hp : p * (2*t+t^2) ≥ (1/2+4*t) * (2*t+t^2) :=
    mul_le_mul_of_nonneg_right win (by positivity)
  have h : p/(1+t) + (1-p)*(1+t) ≤ 1-6*t^2 := by
    rw [← le_sub_iff_add_le, div_le_iff₀ (by positivity : 0 < 1+t)]
    nlinarith [mul_le_mul_of_nonneg_right hsmall (sq_nonneg t)]
  exact (mul_le_mul_of_nonneg_left h (by positivity : 0 ≤ 1+4*t^2)).trans (by
    nlinarith [sq_nonneg (t^2)])

-- Quantitative controls for m=(n+2) B^2 and T=m/B.
theorem budget {t : ℝ} (ht : 0 < t) (hsmall : t ≤ 1/8)
    (B n : Nat) (scale : B * t = (1 : ℝ)) :
    (1-t^2)^((B*B)*(n+2)) * 2^n ≤ (1/4 : ℝ) := by
  have positive : 0 ≤ 1-t^2 := by nlinarith
  have up : 2 ≤ (1+t^2)^(B*B) := by
    apply le_trans _ (one_add_mul_le_pow (by nlinarith : -2 ≤ t^2) _)
    rw [Nat.cast_mul, show (B : ℝ)*B*t^2 = ((B : ℝ)*t)^2 by ring, scale]
    norm_num
  have half : (1-t^2)^(B*B)*2 ≤ 1 := by
    apply le_trans (mul_le_mul_of_nonneg_left up (pow_nonneg positive (B*B)))
    rw [← mul_pow]
    exact pow_le_one₀ (mul_nonneg positive (by positivity)) (by nlinarith [sq_nonneg (t^2)])
  have p : ((1-t^2)^(B*B)*2)^(n+2) ≤ 1 := pow_le_one₀ (mul_nonneg (pow_nonneg positive (B*B)) (by norm_num)) half
  rw [mul_pow, ← pow_mul, pow_add (2 : ℝ)] at p
  linarith

theorem expensive {t : ℝ} (ht : 0 < t) (hsmall : t ≤ 1/8)
    (B T m S : Nat) (scale : B * t = (1 : ℝ)) (length : m = B*T)
    (poor : 2*S ≤ m+2*T) :
    (1+t)^(2*S) ≤ (1+4*t^2)^m * (1+t)^m := by
  have up : (1+t)^2 ≤ (1+4*t^2)^B := by
    apply le_trans _ (one_add_mul_le_pow (by nlinarith : -2 ≤ 4*t^2) _)
    rw [show (B : ℝ)*(4*t^2) = 4*((B : ℝ)*t)*t by ring, scale]
    nlinarith
  calc
    _ ≤ (1+t)^(m+2*T) := pow_le_pow_right₀ (by linarith) poor
    _ = ((1+t)^2)^T * (1+t)^m := by rw [pow_add, mul_comm, pow_mul]
    _ ≤ _ := by
      rw [length, pow_mul (1+4*t^2)]
      exact mul_le_mul_of_nonneg_right (pow_le_pow_left₀ (by positivity) up _) (by positivity)

-- Product identity for an actual list, allowing repetition.
def factor (t : ℝ) (good : Bool) : ℝ :=
  if good then (1+4*t^2)/(1+t) else (1+4*t^2)*(1+t)

omit [Fintype A] in
theorem score (t : ℝ) (ht : 0 < t) (ok : A → Bool) (l : List A) :
    (l.map (fun i => factor t (ok i))).prod * (1+t)^(2*(l.filter ok).length) =
    (1+4*t^2)^l.length * (1+t)^l.length := by
  induction l with
  | nil => simp
  | cons a l ih =>
    cases h : ok a
    · simp only [List.filter_cons, h, Bool.false_eq_true, ↓reduceIte, List.map_cons,
        List.prod_cons, List.length_cons, pow_succ]
      unfold factor at *
      simp only [Bool.false_eq_true, ↓reduceIte]
      linear_combination (1+4*t^2)*(1+t)*ih
    · simp only [List.filter_cons, h, ↓reduceIte, List.map_cons,
        List.prod_cons, List.length_cons, Nat.mul_add, Nat.mul_one, pow_add, pow_succ]
      unfold factor at *
      simp only [↓reduceIte]
      have ne : 1+t ≠ 0 := by positivity
      field_simp
      linear_combination (1+4*t^2)*(1+t)^2*ih

omit [Fintype X] in
theorem average (p : A → ℝ) (ok : A → Bool) (mass : ∑ i, p i = 1)
    (t : ℝ) (ht : 0 < t) (hsmall : t ≤ 1/8)
    (win : 1/2+4*t ≤ ∑ i, p i * (if ok i then 1 else 0)) :
    ∑ i, p i * factor t (ok i) ≤ 1-t^2 := by
  let s (i : A) : ℝ := if ok i then 1 else 0
  apply le_trans _ (shrink (∑ i, p i * s i) t ht hsmall win)
  have z : 1 - ∑ i, p i * s i = ∑ i, (p i - p i * s i) := by
    rw [sum_sub_distrib, mass]
  rw [z, div_eq_mul_inv, sum_mul, sum_mul, ← sum_add_distrib, mul_sum]
  exact le_of_eq (sum_congr rfl (fun i _ => by
    unfold factor s
    split <;> ring))

-- Here g is normalized gate cost. The winning votes at every x live in
-- one list, whose total normalized gate cost is strictly below one.
theorem extract (p g : A → ℝ) (ok : X → A → Bool)
    (t M : ℝ) (n B T m : Nat) (ht : 0 < t) (hsmall : t ≤ 1/8)
    (scale : B * t = (1 : ℝ)) (length : m = B*T) (big : m = B*B*(n+2))
    (count : (∑ _ : X, (1 : ℝ)) = 2^n)
    (pos : ∀ i, 0 ≤ p i) (mass : ∑ i, p i = 1) (ng : ∀ i, 0 ≤ g i)
    (price : ∑ i, p i * g i ≤ M) (small : m*M ≤ (1/4 : ℝ))
    (win : ∀ x, 1/2+4*t ≤ ∑ i, p i * (if ok x i then 1 else 0)) :
    ∃ l : List A, l.length = m ∧ (l.map g).sum < 1 ∧
        ∀ x, m + 2*T < 2 * (l.filter (ok x)).length := by
  classical
  let F (x : X) (i : A) := factor t (ok x i)
  have hn (x : X) (i : A) : 0 ≤ F x i := by
    unfold F factor
    split <;> positivity
  have q : 0 ≤ 1-t^2 := by nlinarith
  obtain ⟨l, len, total⟩ := list_bound p g F (1-t^2) M pos mass price q hn
    (fun x => average p (ok x) mass t ht hsmall (win x)) m (fun _ => 1) (by simp)
  rw [count] at total
  simp only [one_mul] at total
  have oh := budget ht hsmall B n scale
  rw [← big] at oh
  have nprod (x : X) : 0 ≤ (l.map (F x)).prod := by
    suffices ∀ ls : List A, 0 ≤ (ls.map (F x)).prod from this l
    intro ls
    induction ls with
    | nil => simp
    | cons i ls ih =>
      rw [List.map_cons, List.prod_cons]
      exact mul_nonneg (hn x i) ih
  have ns : 0 ≤ ∑ x, (l.map (F x)).prod := sum_nonneg (fun x _ => nprod x)
  have ngs : 0 ≤ (l.map g).sum := by
    apply List.sum_nonneg
    intro a ha
    obtain ⟨i, _, rfl⟩ := List.mem_map.mp ha
    exact ng i
  refine ⟨l, len, by linarith, fun x => ?_⟩
  have hx : (l.map (F x)).prod ≤ ∑ y, (l.map (F y)).prod :=
    single_le_sum (fun y _ => nprod y) (mem_univ x)
  have low : (l.map (F x)).prod < 1 := by linarith
  apply Nat.lt_of_not_ge
  intro poor
  have h := expensive ht hsmall B T m (l.filter (ok x)).length scale length poor
  have eq := score t ht (ok x) l
  rw [len] at eq
  rw [← eq] at h
  have strict := mul_lt_mul_of_pos_right low (by positivity :
    0 < (1+t)^(2*(l.filter (ok x)).length))
  rw [one_mul] at strict
  exact (not_lt.mpr h) strict

end Law
#print axioms Law.pick
#print axioms Law.list_bound
#print axioms Law.shrink
#print axioms Law.budget
#print axioms Law.expensive
#print axioms Law.score
#print axioms Law.average
#print axioms Law.extract
