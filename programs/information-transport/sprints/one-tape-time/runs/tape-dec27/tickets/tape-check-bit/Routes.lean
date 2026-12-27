import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Count routes for all even lengths. Every string of d binary choices
   occurs once in the sums, including strings with the same endpoint. -/
namespace BitReview
open Finset
variable {α : Type} [DecidableEq α]

def diff (a b : α) : ℕ := if a = b then 0 else 1

theorem chain (a b c : α) : diff a c ≤ diff a b + diff b c := by
  by_cases h : a = b
  · simp [diff,h]
  by_cases k : b = c
  · simp [diff,k]
  simp [diff,h,k]
  split <;> decide

theorem rotate (f : ℕ → ℕ) (m a : ℕ) :
    (∑ j ∈ range m, f ((a+j)%m)) = ∑ j ∈ range m, f j := by
  induction a with
  | zero =>
    apply sum_congr rfl
    intro j hj
    rw [zero_add, Nat.mod_eq_of_lt (mem_range.mp hj)]
  | succ a ih =>
    let g (j : ℕ) := f ((a+j)%m)
    have ends : g m = g 0 := by simp [g]
    have first := sum_range_succ' g m
    have last := sum_range_succ g m
    have eq : (∑ j ∈ range m, g (j+1)) = ∑ j ∈ range m, g j := by omega
    rw [← ih, ← show (∑ j ∈ range m, g (j+1)) =
        ∑ j ∈ range m, f ((a+j)%m) from eq]
    apply sum_congr rfl
    intro j _
    simp only [g, Nat.succ_eq_add_one, show a+1+j = a+(j+1) by omega]

theorem pairs (f : ℕ → ℕ) (h : ℕ) :
    (∑ i ∈ range (2*h), f i) = ∑ j ∈ range h, (f (2*j) + f (2*j+1)) := by
  induction h with
  | zero => simp
  | succ h ih =>
    rw [show 2*(h+1) = 2*h+1+1 by omega, sum_range_succ, sum_range_succ, ih,
        sum_range_succ, add_assoc]

theorem halves (f : ℕ → ℕ) (h : ℕ) :
    (∑ i ∈ range (2*h), f i) = ∑ j ∈ range h, (f j + f (h+j)) := by
  rw [two_mul, sum_range_add, sum_add_distrib]

def cost (A : ℕ → α) (m t i : ℕ) : ℕ :=
  ∑ u ∈ range t, diff (A i) (A ((t*i+u)%m))

/-- Take either leading bit, then follow a shorter route. -/
theorem splitCost (A : ℕ → α) (m t i e : ℕ) (start : (2*i)%m = e%m) :
    cost A m (2*t) i ≤ cost A m t e + cost A m t (e+1) +
      t * (diff (A i) (A e) + diff (A i) (A (e+1))) := by
  have same : (2*t*i)%m = (t*e)%m := by
    rw [show 2*t*i = t*(2*i) by ring, ← Nat.mul_mod_mod t (2*i), start,
        Nat.mul_mod_mod]
  have target (u : ℕ) : (2*t*i+u)%m = (t*e+u)%m := by
    rw [← Nat.mod_add_mod (2*t*i), same, Nat.mod_add_mod]
  have target' (u : ℕ) : (2*t*i+(t+u))%m = (t*(e+1)+u)%m := by
    rw [target, show t*e+(t+u) = t*(e+1)+u by ring]
  let f (j u : ℕ) := diff (A j) (A ((t*j+u)%m))
  have point (u : ℕ) :
      diff (A i) (A ((2*t*i+u)%m)) + diff (A i) (A ((2*t*i+(t+u))%m)) ≤
      (f e u + f (e+1) u) + (diff (A i) (A e) + diff (A i) (A (e+1))) := by
    rw [target, target']
    unfold f
    have s := chain (A i) (A e) (A ((t*e+u)%m))
    have p := chain (A i) (A (e+1)) (A ((t*(e+1)+u)%m))
    omega
  have bound := sum_le_sum (s := range t) (fun u _ => point u)
  simp only [sum_add_distrib, sum_const, card_range, nsmul_eq_mul, Nat.cast_id] at bound
  unfold cost
  conv_lhs => arg 1; rw [two_mul]
  rw [sum_range_add]
  rw [mul_add t (diff (A i) (A e))]
  exact bound

/-- One summand of F₀ + F₁ + R, grouped by a pair of targets. -/
def charge (A B : ℕ → α) (h j : ℕ) : ℕ :=
  (diff (A (2*j)) (B (2*j)) + diff (A (2*j+1)) (B (2*j+1))) +
  (diff (A j) (B (2*j)) + diff (A (h+j)) (B (2*j+1))) +
  diff (A (2*j)) (A (2*j+1))

theorem edge (x y a b u v : α) :
    diff x a + diff x b + (diff y a + diff y b) ≤
    2 * ((diff a u + diff b v) + (diff x u + diff y v) + diff a b) := by
  have symm (z w : α) : diff z w = diff w z := by simp [diff, eq_comm]
  have xa := chain x u a
  have yb := chain y v b
  have xb := chain x a b
  have ya := chain y b a
  rw [symm u a] at xa
  rw [symm v b] at yb
  rw [symm b a] at ya
  omega

theorem oneLevel (A B : ℕ → α) (h t : ℕ) :
    (∑ i ∈ range (2*h), cost A (2*h) (2*t) i) ≤
      2 * (∑ i ∈ range (2*h), cost A (2*h) t i) +
      2*t * (∑ j ∈ range h, charge A B h j) := by
  rw [halves, pairs, mul_sum, mul_sum, ← sum_add_distrib]
  apply sum_le_sum
  intro j _
  have q : (2*(h+j))%(2*h) = (2*j)%(2*h) := by
    rw [show 2*(h+j) = 2*j+2*h by ring, Nat.add_mod_right]
  have a := splitCost A (2*h) t j (2*j) rfl
  have b := splitCost A (2*h) t (h+j) (2*j) q
  have e := Nat.mul_le_mul_left t
    (edge (A j) (A (h+j)) (A (2*j)) (A (2*j+1)) (B (2*j)) (B (2*j+1)))
  unfold charge
  linarith only [a,b,e]

theorem total (A B : ℕ → α) (h d : ℕ) :
    (∑ i ∈ range (2*h), cost A (2*h) (2^d) i) ≤
    2^d*d * (∑ j ∈ range h, charge A B h j) := by
  induction d with
  | zero =>
    have z : ∀ i ∈ range (2*h), cost A (2*h) (2^0) i = 0 := by
      intro i hi
      simp [cost, Nat.mod_eq_of_lt (mem_range.mp hi), diff]
    rw [sum_eq_zero z]
    exact Nat.zero_le _
  | succ d ih =>
    rw [pow_succ']
    have step := oneLevel A B h (2^d)
    linarith only [step,ih]

/-- If 2^d ≥ m, every pair has a route. The bound includes all repeats. -/
theorem routes (A B : ℕ → α) (h d : ℕ) (enough : 2*h ≤ 2^d) :
    (∑ i ∈ range (2*h), ∑ j ∈ range (2*h), diff (A i) (A j)) ≤
    2^d*d * (∑ j ∈ range h, charge A B h j) := by
  refine le_trans ?_ (total A B h d)
  apply sum_le_sum
  intro i _
  rw [← rotate (fun j => diff (A i) (A j)) (2*h) (2^d*i)]
  exact sum_le_sum_of_subset (range_mono enough)

def straight (A B : ℕ → α) (h : ℕ) :=
  ∑ i ∈ range (2*h), diff (A i) (B i)
def shuffle (A B : ℕ → α) (h : ℕ) :=
  ∑ i ∈ range h, (diff (A i) (B (2*i)) + diff (A (h+i)) (B (2*i+1)))
def neighbors (A : ℕ → α) (h : ℕ) :=
  ∑ i ∈ range h, diff (A (2*i)) (A (2*i+1))

/-- Each starting label has at least a 1/k fraction of other labels. -/
theorem spread (A B : ℕ → α) (h d k : ℕ) (pos : 0 < 2*h)
    (enough : 2*h ≤ 2^d) (small : 2^d ≤ 2*(2*h))
    (balance : ∀ i ∈ range (2*h),
      2*h ≤ k * ∑ j ∈ range (2*h), diff (A i) (A j)) :
    2*h ≤ 2*k*d * (straight A B h + shuffle A B h + neighbors A h) := by
  have price : (∑ j ∈ range h, charge A B h j) =
      straight A B h + shuffle A B h + neighbors A h := by
    unfold straight shuffle neighbors charge
    rw [pairs]
    simp only [sum_add_distrib]
  have paid := routes A B h d enough
  rw [price] at paid
  have lb := sum_le_sum balance
  rw [sum_const, card_range, nsmul_eq_mul, Nat.cast_id, ← mul_sum] at lb
  have bound := lb.trans (Nat.mul_le_mul_left k paid)
  have lim := Nat.mul_le_mul_right (straight A B h + shuffle A B h + neighbors A h)
    (Nat.mul_le_mul_right d small)
  apply Nat.le_of_mul_le_mul_left _ pos
  linarith only [bound,Nat.mul_le_mul_left k lim]

/-- The first case is the tile condition in the source. -/
theorem light (A B : ℕ → α) (h d : ℕ) (pos : 0 < 2*h)
    (enough : 2*h ≤ 2^d) (small : 2^d ≤ 2*(2*h))
    (balance : ∀ i ∈ range (2*h),
      2*h ≤ 2 * ∑ j ∈ range (2*h), diff (A i) (A j)) :
    2*h ≤ 4*d * (straight A B h + shuffle A B h + neighbors A h) :=
  spread A B h d 2 pos enough small balance

/-- The second case permits a 1/4 to 3/4 bisection. -/
theorem cut (A B : ℕ → α) (h d : ℕ) (pos : 0 < 2*h)
    (enough : 2*h ≤ 2^d) (small : 2^d ≤ 2*(2*h))
    (balance : ∀ i ∈ range (2*h),
      2*h ≤ 4 * ∑ j ∈ range (2*h), diff (A i) (A j))
    (few : 16*d * neighbors A h ≤ 2*h) :
    2*h ≤ 32*d * straight A B h ∨ 2*h ≤ 32*d * shuffle A B h := by
  have bound := spread A B h d 4 pos enough small balance
  by_cases s : 2*h ≤ 32*d * straight A B h
  · exact Or.inl s
  right
  linarith only [s,bound,few]
end BitReview

#print axioms BitReview.routes
#print axioms BitReview.light
#print axioms BitReview.cut
