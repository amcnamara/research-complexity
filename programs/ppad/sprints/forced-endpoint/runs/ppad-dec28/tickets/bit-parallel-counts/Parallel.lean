import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ParallelCounts
open Finset

/-- For a positive score magnitude z these are the two weights in (1)
of lists.md with exponent two and a finite set of scale values. -/
def good (A : Finset ℤ) (z : ℤ) : ℤ := ∏ a ∈ A, (a + z)^2
def bad  (A : Finset ℤ) (z : ℤ) : ℤ := ∏ a ∈ A, (a - z)^2

theorem good_pos {A : Finset ℤ} {z : ℤ} (hz : 0 < z)
    (h : ∀ a ∈ A, 0 ≤ a) : 0 < good A z := by
  unfold good
  exact prod_pos fun a ha => pow_pos (add_pos_of_nonneg_of_pos (h a ha) hz) _

theorem bad_nonneg (A : Finset ℤ) (z : ℤ) : 0 ≤ bad A z :=
  prod_nonneg fun a _ => sq_nonneg (a - z)

theorem scale {a z : ℤ} (h1 : a ≤ z) (h2 : z ≤ 2*a) :
    9 * (a-z)^2 ≤ (a+z)^2 := by
  have hm : 0 ≤ (2*a-z)*(2*z-a) := mul_nonneg (by linarith) (by linarith)
  nlinarith

theorem ratio (A : Finset ℤ) (z a : ℤ) (ha : a ∈ A)
    (h : ∀ b ∈ A, 0 ≤ b) (h1 : a ≤ z) (h2 : z ≤ 2*a) :
    9 * bad A z ≤ good A z := by
  have hz : 0 ≤ z := (h a ha).trans h1
  have rem : bad (A.erase a) z ≤ good (A.erase a) z := by
    unfold bad good
    apply prod_le_prod (fun b _ => sq_nonneg _)
    intro b hb
    have hmul := mul_nonneg (h b (mem_of_mem_erase hb)) hz
    nlinarith
  unfold bad good
  rw [← prod_erase_mul A (fun b => (b-z)^2) ha,
      ← prod_erase_mul A (fun b => (b+z)^2) ha, mul_left_comm]
  exact mul_le_mul rem (scale h1 h2) (by nlinarith [sq_nonneg (a-z)])
    (prod_nonneg fun b _ => sq_nonneg _)

/-- Even if every other branch is adversarial, the correctly oriented
value is positive. The first term is the correct branch. -/
theorem dominate {a b c d : ℤ} (ha : 0 < a)
    (hc : 0 < c) (hd : 0 ≤ d) (h1 : 9*b ≤ a) (h2 : 9*d ≤ c) :
    0 < a*c - b*c - a*d - b*d := by
  have p := mul_pos ha hc
  have u := mul_le_mul_of_nonneg_right h1 hc.le
  have v := mul_le_mul_of_nonneg_left h2 ha.le
  have w := mul_le_mul h1 h2 (by linarith) ha.le
  linarith

theorem two (A B : Finset ℤ) (x y a b : ℤ)
    (ha : a ∈ A) (hb : b ∈ B) (hx : 0 < x) (hy : 0 < y)
    (hA : ∀ u ∈ A, 0 ≤ u) (hB : ∀ u ∈ B, 0 ≤ u)
    (h1 : a ≤ x) (h2 : x ≤ 2*a) (h3 : b ≤ y) (h4 : y ≤ 2*b) :
    0 < good A x * good B y - bad A x * good B y -
      good A x * bad B y - bad A x * bad B y :=
  dominate (good_pos hx hA) (good_pos hy hB)
    (bad_nonneg _ _) (ratio A x a ha hA h1 h2) (ratio B y b hb hB h3 h4)

/-- The exceptional entry is oriented to (+,+). -/
def miss (f target : Bool) : ℕ := if f = target then 0 else 1

theorem split (s t : Bool) :
    miss s (s && t) + miss t (s && t) + miss (s == t) (s && t) =
      if (s && t) then 0 else 1 := by
  cases s <;> cases t <;> decide

theorem three_errors {α : Type} (X : Finset α) (s t : α → Bool)
    (a b c : ℕ)
    (h1 : a ≤ ∑ x ∈ X, miss (s x) (s x && t x))
    (h2 : b ≤ ∑ x ∈ X, miss (t x) (s x && t x))
    (h3 : c ≤ ∑ x ∈ X, miss (s x == t x) (s x && t x)) :
    a+b+c ≤ ∑ x ∈ X, if (s x && t x) then 0 else 1 := by
  simp_rw [← split, sum_add_distrib]
  exact Nat.add_le_add (Nat.add_le_add h1 h2) h3

/-- The two coefficient updates in the period-four upper bound. -/
theorem step (a b : ℤ) : (-a-b)^2 + (a-b)^2 = 2*(a^2 + b^2) := by
  ring

theorem phase (a b : ℤ) (h : a^2+b^2 = 1) :
    (a+b)^2 = 1 ∧ (a-b)^2 = 1 := by
  have ha : -1 ≤ a ∧ a ≤ 1 := by
    constructor <;> nlinarith [sq_nonneg b]
  have hb : -1 ≤ b ∧ b ≤ 1 := by
    constructor <;> nlinarith [sq_nonneg a]
  have ha' : a = -1 ∨ a = 0 ∨ a = 1 := by omega
  have hb' : b = -1 ∨ b = 0 ∨ b = 1 := by omega
  rcases ha' with rfl|rfl|rfl <;> rcases hb' with rfl|rfl|rfl <;> norm_num at *

/-- One incidence for each large unit contained in a restriction.
    Repeated supports are allowed by taking units as the left index. -/
theorem covering {α β : Type} (units : Finset α) (cubes : Finset β)
    (hit : α → β → ℕ) (B : ℕ)
    (req : ∀ y ∈ cubes, 1 ≤ ∑ x ∈ units, hit x y)
    (cap : ∀ x ∈ units, (∑ y ∈ cubes, hit x y) ≤ B) :
    cubes.card ≤ units.card * B := by
  calc
    cubes.card = ∑ _ ∈ cubes, (1:ℕ) := by simp
    _ ≤ ∑ y ∈ cubes, ∑ x ∈ units, hit x y := sum_le_sum req
    _ = ∑ x ∈ units, ∑ y ∈ cubes, hit x y := sum_comm
    _ ≤ ∑ _ ∈ units, B := sum_le_sum cap
    _ = units.card * B := by simp

/-- Cross-multiplied version of the payment for spoiled restrictions.
    d counts all tops, m sums their activity, and z counts good tops.
    b includes losses on the setup and decoder paths. -/
theorem payment (d m z b L v w : ℕ)
    (spoils : (w-v) * d ≤ (w-v) * (z+b) + v*m)
    (goodTops : L*z ≤ m) :
    (w-v)*d*L ≤ ((w-v)+v*L)*m + (w-v)*b*L := by
  have h1 := Nat.mul_le_mul_right L spoils
  have h2 := Nat.mul_le_mul_left (w-v) goodTops
  linarith

#print axioms good_pos
#print axioms bad_nonneg
#print axioms scale
#print axioms ratio
#print axioms dominate
#print axioms two
#print axioms split
#print axioms three_errors
#print axioms step
#print axioms phase
#print axioms covering
#print axioms payment
end ParallelCounts
