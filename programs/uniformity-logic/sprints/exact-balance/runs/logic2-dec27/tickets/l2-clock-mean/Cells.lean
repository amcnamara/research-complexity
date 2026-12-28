import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MeanCells

-- An interval also encodes the capacity at that node.
structure Bounds where
  lo : ℕ
  hi : ℕ

inductive Tree where
  | leaf (range : Bounds)
  | fork (range : Bounds) (left right : Tree)

def admits (b : Bounds) (n : ℕ) : Prop := b.lo ≤ n ∧ n ≤ b.hi

def fits : Tree → ℕ → Prop
  | .leaf b, n => admits b n
  | .fork b l r, n =>
      admits b n ∧ ∃ x y, x + y = n ∧ fits l x ∧ fits r y

-- The flag matters. A reversed interval at one child must remain fatal
-- even when adding a broad interval at its sibling.
def up : Tree → Bounds × Prop
  | .leaf b => (b, True)
  | .fork b l r =>
    let (a, u) := up l
    let (c, v) := up r
    (⟨max b.lo (a.lo + c.lo), min b.hi (a.hi + c.hi)⟩,
      u ∧ v ∧ a.lo ≤ a.hi ∧ c.lo ≤ c.hi)

theorem split (a b c d n : ℕ) (l : a ≤ b) (r : c ≤ d)
    (low : a + c ≤ n) (high : n ≤ b + d) :
    let x := max a (n-d)
    x + (n-x) = n ∧ (a ≤ x ∧ x ≤ b) ∧ (c ≤ n-x ∧ n-x ≤ d) := by
  dsimp
  omega

theorem feasible (t : Tree) (n : ℕ) :
    fits t n ↔ (up t).2 ∧ admits (up t).1 n := by
  induction t generalizing n with
  | leaf b => simp [fits, up]
  | fork b l r il ir =>
    simp only [fits, il, ir, up]
    cases hl : up l with
    | mk a u =>
      cases hr : up r with
      | mk c v =>
        simp only [admits, max_le_iff, le_min_iff]
        constructor
        · rintro ⟨⟨hn,hn'⟩, x,y,e,⟨hu,hx⟩,hv,hy⟩
          exact ⟨⟨hu,hv,by omega,by omega⟩,⟨hn,by omega⟩,hn',by omega⟩
        · rintro ⟨⟨hu,hv,ha,hc⟩,⟨hn,hlo⟩,hn',hhi⟩
          obtain ⟨e,hx,hy⟩ := split _ _ _ _ _ ha hc hlo hhi
          exact ⟨⟨hn,hn'⟩,_,_,e,⟨hu,hx⟩,hv,hy⟩

-- Scale counts by the grid denominator q. Each complete cell costs at
-- most 3 times the whole population. A partial cell costs q times its size.
open Finset
theorem wordCut (s : Finset ℕ) (diff : ℕ → ℤ) (z pop B cap q : ℤ)
    (width : ∀ i ∈ s, |diff i| ≤ 3 * pop)
    (partialCell : |z| ≤ q * cap)
    (num : (s.card : ℤ) ≤ B) (nonneg : 0 ≤ pop)
    (size : B * cap = pop) (grid : q = 4 * B * B) :
    |(∑ i ∈ s, diff i) + z| ≤ 7 * B * pop := by
  calc
    _ ≤ (∑ i ∈ s, |diff i|) + |z| := by
        apply (abs_add_le _ _).trans
        exact add_le_add (abs_sum_le_sum_abs _ _) (le_refl _)
    _ ≤ (∑ _i ∈ s, 3 * pop) + q * cap :=
        add_le_add (sum_le_sum width) partialCell
    _ = (s.card : ℤ) * (3 * pop) + q * cap := by simp
    _ ≤ B * (3 * pop) + q * cap := by
        exact add_le_add (mul_le_mul_of_nonneg_right num (by omega)) (le_refl _)
    _ = _ := by rw [grid, ← size]; ring

-- Exact deadline and both comparisons at the ends of [N,2N).
theorem shell (r N t : ℕ) (lo : N ≤ r) (hi : r < 2*N) :
    (max (48*(r+1)+t) (4*t) ≤ 4*(32*N) ↔ t ≤ 32*N) ∧
    4*(32*N) < 128*(r+1)+t := by omega

-- A strictly increasing horizon cannot repeat even a single bad input
-- within one sign. Two signs are charged by two applications.
theorem charge (s block : Finset ℕ) (h : ℕ → ℕ) (loss : ℕ → ℕ)
    (inc : StrictMono h) (inside : ∀ r ∈ s, h r ∈ block) :
    ∑ r ∈ s, loss (h r) ≤ ∑ u ∈ block, loss u := by
  rw [← sum_image inc.injective.injOn]
  exact sum_le_sum_of_subset (image_subset_iff.mpr inside)

#print axioms feasible
#print axioms wordCut
#print axioms shell
#print axioms charge
end MeanCells
