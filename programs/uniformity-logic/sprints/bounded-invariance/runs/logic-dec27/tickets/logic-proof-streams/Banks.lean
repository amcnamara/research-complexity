import Std

namespace MedianCut

structure Bank where
  early : Bool
  fixed : Nat

-- A required positive edge occurs either before the cut or after it.
-- If both sets contain free keys that edge cannot be placed.
theorem twoSides {X Y : Type} (fx : X → Prop) (fy : Y → Prop)
    (before : X → Y → Prop) (left : ∀ x y, before x y → fy y)
    (right : ∀ x y, ¬before x y → fx x) :
    (∀ x, fx x) ∨ (∀ y, fy y) := by
  classical
  by_cases h : ∀ x, fx x
  · exact Or.inl h
  refine Or.inr fun y => Classical.byContradiction (fun bad => h ?_)
  exact fun x => right x y (fun p => bad (left x y p))

def Edge (a : Nat) (x y : Bank) : Prop :=
  x.early ≠ y.early → a ≤ 2*x.fixed ∨ a ≤ 2*y.fixed

def ok (a : Nat) : List Bank → Prop
  | [] | [_] => True
  | x :: y :: xs => Edge a x y ∧ ok a (y::xs)

def cost : List Bank → Nat
  | [] | [_] => 0
  | x :: y :: xs =>
      (if x.early = y.early then 0 else 1) + cost (y::xs)

def first : List Bank → Nat
  | [] => 0
  | x :: _ => x.fixed

-- Each bank can pay at most two charges.
theorem charge (a : Nat) (xs : List Bank) (h : ok a xs) :
    a * cost xs + 2 * first xs ≤ 4 * (xs.map Bank.fixed).sum := by
  induction xs with
  | nil => simp [cost, first]
  | cons x xs ih =>
    cases xs with
    | nil => simp [cost, first] <;> omega
    | cons y ys =>
      rw [ok] at h
      specialize ih h.2
      rw [first] at ih
      rw [cost, first, List.map_cons, List.sum_cons, Nat.mul_add]
      split
      · rw [Nat.mul_zero]
        omega
      · rename_i ne
        rw [Nat.mul_one]
        have e := h.1 ne
        omega

theorem join (xs ys : List Bank) :
    cost xs + cost ys ≤ cost (xs ++ ys) := by
  induction xs with
  | nil => simp [cost]
  | cons x xs ih =>
    cases xs with
    | nil =>
      cases ys with
      | nil => simp [cost]
      | cons y ys =>
        simp only [List.cons_append, List.nil_append, cost]
        omega
    | cons y ys =>
      rw [cost, List.cons_append, List.cons_append, cost]
      rw [List.cons_append] at ih
      omega

theorem constant (xs : List Bank) (z : cost xs = 0) (x y : Bank)
    (hx : x ∈ xs) (hy : y ∈ xs) : x.early = y.early := by
  induction xs generalizing x y with
  | nil => simp at hx
  | cons u us ih =>
    cases us with
    | nil =>
      simp only [List.mem_singleton] at hx hy
      rw [hx, hy]
    | cons v vs =>
      rw [cost] at z
      have eq : u.early = v.early := by split at z <;> first | assumption | omega
      have same := fun b hb => ih (by omega) b v hb (by simp)
      rcases List.mem_cons.mp hx with rfl | h₁ <;>
        rcases List.mem_cons.mp hy with rfl | h₂
      · rfl
      · exact eq.trans (same y h₂).symm
      · exact (same x h₁).trans eq.symm
      · exact (same x h₁).trans (same y h₂).symm

def count (b : Bool) (xs : List Bank) :=
  (xs.filter (fun x => x.early == b)).length

-- Having enough medians of one color forces a whole round of that color.
theorem round (b : Bool) (rs : List (List Bank)) (g : Nat)
    (width : ∀ r ∈ rs, r.length = g)
    (many : g * cost rs.flatten < count b rs.flatten) :
    ∃ r ∈ rs, ∀ x ∈ r, x.early = b := by
  induction rs with
  | nil => simp [count] at many
  | cons r rs ih =>
    by_cases full : ∀ x ∈ r, x.early = b
    · exact ⟨r, by simp, full⟩
    have localCost : count b r ≤ g * cost r := by
      by_cases empty : count b r = 0
      · omega
      have pos : 1 ≤ cost r := by
        apply Nat.pos_of_ne_zero
        intro z
        apply full
        intro x hx
        unfold count at empty
        have nonempty := List.exists_mem_of_length_pos (Nat.pos_of_ne_zero empty)
        obtain ⟨y, hy⟩ := nonempty
        obtain ⟨mem, e⟩ := List.mem_filter.mp hy
        exact (constant r z x y hx mem).trans (by simpa using e)
      have h : count b r ≤ r.length := List.length_filter_le _ _
      rw [width r (by simp)] at h
      exact Nat.le_trans h (by simpa using Nat.mul_le_mul_left g pos)
    have both := Nat.mul_le_mul_left g (join r rs.flatten)
    rw [Nat.mul_add] at both
    rw [List.flatten_cons] at many
    have add : count b (r ++ rs.flatten) = count b r + count b rs.flatten := by
      simp [count]
    rw [add] at many
    obtain ⟨s, mem, all⟩ := ih (fun s hs => width s (by simp [hs])) (by omega)
    exact ⟨s, by simp [mem], all⟩

#print axioms twoSides
#print axioms charge
#print axioms round
end MedianCut
