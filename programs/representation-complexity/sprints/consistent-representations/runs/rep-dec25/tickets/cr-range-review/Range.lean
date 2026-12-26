import Mathlib.Algebra.BigOperators.Group.List.Basic
import Mathlib.Data.Nat.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! The all-vertices case. An empty child is an absent branch.
A node with no children is a single vertex, whether observed or not. -/
namespace RangeReview

inductive Tree where
  | nil : Tree
  | node : Tree → Tree → Tree

open Tree

def size : Tree → ℕ
  | nil => 0
  | node l r => size l + size r + 1

/-- Cutting a present edge produces the detached branch and what remains. -/
inductive Cut : Tree → Tree → Tree → Prop where
  | left {l r} (pos : 0 < size l) : Cut (node l r) l (node nil r)
  | right {l r} (pos : 0 < size r) : Cut (node l r) r (node l nil)
  | belowLeft {l r x y} (h : Cut l x y) : Cut (node l r) x (node y r)
  | belowRight {l r x y} (h : Cut r x y) : Cut (node l r) x (node l y)

/-- This predicate witnesses a binary tree of successive cuts. -/
inductive Plan (b : ℕ) : ℕ → Tree → Prop where
  | stop {h t} (small : size t ≤ b) : Plan b h t
  | step {h t u v} (edge : Cut t u v) (a : Plan b h u) (c : Plan b h v) :
      Plan b (h+1) t

theorem more {b h : ℕ} {t : Tree} (p : Plan b h t) : Plan b (h+1) t := by
  induction p with
  | stop small => exact .stop small
  | step edge _ _ i j => exact .step edge i j

inductive Context where
  | hole
  | left : Context → Tree → Context
  | right : Tree → Context → Context

def plug : Context → Tree → Tree
  | .hole, t => t
  | .left c r, t => node (plug c t) r
  | .right l c, t => node l (plug c t)

theorem push (c : Context) {t x y : Tree} (e : Cut t x y) :
    Cut (plug c t) x (plug c y) := by
  induction c with
  | hole => exact e
  | left c r ih => exact Cut.belowLeft ih
  | right l c ih => exact Cut.belowRight ih

theorem mass (c : Context) (t : Tree) :
    size (plug c t) = size (plug c nil) + size t := by
  induction c with
  | hole => simp [plug, size]
  | left c r ih => simp only [plug, size, ih]; omega
  | right l c ih => simp only [plug, size, ih]; omega

/-- Descend until both children fit under the first threshold. -/
theorem expose {t : Tree} {a : ℕ} (large : a < size t) :
    ∃ (c : Context) (l r : Tree), t = plug c (node l r) ∧
      a < size (node l r) ∧ size l ≤ a ∧ size r ≤ a := by
  induction t with
  | nil => simp [size] at large
  | node l r il ir =>
    by_cases hl : a < size l
    · obtain ⟨c,u,v,eq,h⟩ := il hl
      exact ⟨.left c r, u, v, by rw [eq]; rfl, h⟩
    by_cases hr : a < size r
    · obtain ⟨c,u,v,eq,h⟩ := ir hr
      exact ⟨.right l c, u, v, by rw [eq]; rfl, h⟩
    exact ⟨.hole, l, r, rfl, large, Nat.le_of_not_lt hl, Nat.le_of_not_lt hr⟩

def cap (b : ℕ) : ℕ → ℕ
  | 0 => b
  | 1 => b
  | h+2 => cap b (h+1) + cap b h

theorem capStep (b h : ℕ) : cap b h ≤ cap b (h+1) := by
  cases h with
  | zero => simp [cap]
  | succ k => rw [cap.eq_3 b k]; omega

/-- For arbitrary rooted binary pieces, including unary nodes at old cuts,
cap b h vertices suffice for depth at most h and terminal size at most b. -/
theorem bounded (b h : ℕ) (t : Tree) (small : size t ≤ cap b h) :
    Plan b h t := by
  induction h using Nat.strong_induction_on generalizing t with
  | h h ih =>
    match h with
    | 0 => exact .stop (by simpa [cap] using small)
    | 1 => exact .stop (by simpa [cap] using small)
    | k+2 =>
      rw [cap.eq_3 b k] at small
      have one := ih (k+1) (by omega)
      have two := ih k (by omega)
      have mono := capStep b k
      by_cases s : size t ≤ cap b (k+1)
      · exact more (one t s)
      obtain ⟨c,l,r,eq,large,hl,hr⟩ := expose (Nat.lt_of_not_ge s)
      subst t
      rw [mass, size] at small
      rw [size] at large
      by_cases left : 0 < size l ∧ size (plug c nil) + size r + 1 ≤ cap b (k+1)
      · exact .step (push c (.left left.1)) (one l hl)
          (one _ (by rw [mass]; simp only [size]; omega))
      by_cases right : 0 < size r ∧ size (plug c nil) + size l + 1 ≤ cap b (k+1)
      · exact .step (push c (.right right.1)) (one r hr)
          (one _ (by rw [mass]; simp only [size]; omega))
      have lp : 0 < size l := by omega
      have rp : 0 < size r := by omega
      exact .step (push c (.left lp)) (one l hl)
        (.step (push c (.right rp)) (two r (by omega))
          (two _ (by rw [mass]; simp only [size]; omega)))

/-- The characteristic root turns the integer recurrence into the depth scale. -/
theorem grows (b h : ℕ) {p : ℝ} (hp : p^2 = p+1) (ub : p ≤ 2) :
    (b : ℝ)*p^h ≤ cap b (h+1) := by
  induction h using Nat.strong_induction_on with
  | h h ih =>
    match h with
    | 0 => simp [cap]
    | 1 =>
      rw [cap.eq_3 b 0]
      simp only [cap, Nat.cast_add, pow_one]
      linarith only [mul_le_mul_of_nonneg_left ub (Nat.cast_nonneg (α := ℝ) b)]
    | k+2 =>
      have l := ih k (by omega)
      have r := ih (k+1) (by omega)
      rw [cap.eq_3 b (k+1), Nat.cast_add, pow_add, hp]
      rw [pow_succ] at r
      linarith only [l, r]

/-- Path sites are original internal vertices with their remaining leaves.
The list order follows the path, independently of the old root. -/
inductive Blocks (b : ℕ) : ℕ → List ℕ → Prop where
  | stop {h : ℕ} {xs : List ℕ} (s : xs.sum ≤ b) : Blocks b h xs
  | step {h : ℕ} {xs ys : List ℕ} (x : 0 < xs.sum) (y : 0 < ys.sum)
      (l : Blocks b h xs) (r : Blocks b h ys) : Blocks b (h+1) (xs ++ ys)

theorem moreBlocks {b h : ℕ} {xs : List ℕ} (p : Blocks b h xs) : Blocks b (h+1) xs := by
  induction p with
  | stop small => exact .stop small
  | step x y _ _ i j => exact .step x y i j

/-- At the first prefix to reach the requested mass, overshoot is at most two. -/
theorem cross (xs : List ℕ) (w : ∀ x ∈ xs, x ≤ 3) (z : ℕ)
    (pos : 0 < z) (reach : z ≤ xs.sum) :
    ∃ l r : List ℕ, xs = l ++ r ∧ z ≤ l.sum ∧ l.sum ≤ z+2 := by
  induction xs generalizing z with
  | nil => simp at reach; omega
  | cons a xs ih =>
    simp only [List.sum_cons] at reach
    by_cases small : z ≤ a
    · refine ⟨[a], xs, rfl, ?_, ?_⟩
      · simpa using small
      · have h := w a (by simp)
        simp only [List.sum_cons, List.sum_nil]
        omega
    obtain ⟨l,r,e,s,t⟩ := ih (fun x h => w x (List.mem_cons_of_mem a h)) (z-a)
      (by omega) (by omega)
    refine ⟨a::l,r,by simp [e], ?_, ?_⟩ <;> rw [List.sum_cons] <;> omega

theorem path (u h : ℕ) (xs : List ℕ) (w : ∀ x ∈ xs, x ≤ 3)
    (fit : xs.sum ≤ 2 + u*2^h) : Blocks (2+u) h xs := by
  induction h generalizing xs with
  | zero => exact .stop (by simpa using fit)
  | succ h ih =>
    by_cases small : xs.sum ≤ 2+u
    · exact .stop small
    by_cases low : xs.sum ≤ 2+u*2^h
    · exact moreBlocks (ih xs w low)
    rw [pow_succ, ← Nat.mul_assoc] at fit
    obtain ⟨l,r,eq,s,t⟩ := cross xs w (xs.sum - (2+u*2^h)) (by omega) (by omega)
    subst xs
    rw [List.sum_append] at s t fit low
    exact .step (by omega) (by omega)
      (ih l (fun x m => w x (List.mem_append.mpr (.inl m))) (by omega))
      (ih r (fun x m => w x (List.mem_append.mpr (.inr m))) (by omega))

end RangeReview

#print axioms RangeReview.bounded
#print axioms RangeReview.grows
#print axioms RangeReview.path
