import Std

/- Each item is (vote imbalance, component order). Reordering retains
   the actual pairs, even when different orders have the same imbalance. -/
namespace SplitArithmetic
abbrev Item := Int × Nat
local instance : BEq Item := instBEqOfDecidableEq

def balance (xs : List Item) := (xs.map Prod.fst).sum

theorem unchanged {xs ys : List Item} (h : xs.Perm ys) :
    balance xs = balance ys := by
  unfold balance
  induction h with
  | nil => rfl
  | cons a _ ih => simp [ih]
  | swap a b tail => simp only [List.map_cons, List.sum_cons]; omega
  | trans _ _ ih jk => exact ih.trans jk

theorem signs (xs : List Item) :
    (0 < balance xs → ∃ a ∈ xs, 0 < a.1) ∧
    (balance xs < 0 → ∃ a ∈ xs, a.1 < 0) := by
  induction xs with
  | nil => simp [balance]
  | cons a tail ih =>
    have eq : balance (a :: tail) = a.1 + balance tail := by simp [balance]
    constructor
    · intro pos
      by_cases h : 0 < a.1
      · exact ⟨a, by simp, h⟩
      obtain ⟨x, hx, ok⟩ := ih.1 (by omega)
      exact ⟨x, List.mem_cons_of_mem _ hx, ok⟩
    · intro neg
      by_cases h : a.1 < 0
      · exact ⟨a, by simp, h⟩
      obtain ⟨x, hx, ok⟩ := ih.2 (by omega)
      exact ⟨x, List.mem_cons_of_mem _ hx, ok⟩

def fits (W target z : Int) :=
  min 0 target - W ≤ z ∧ z ≤ max 0 target + W

def route (W target : Int) : Int → List Item → Prop
  | z, [] => z = target
  | z, x :: xs => fits W target (z+x.1) ∧ route W target (z+x.1) xs

theorem reorder (W target z : Int) (xs : List Item) (fuel : Nat)
    (remaining : xs.length ≤ fuel) (here : fits W target z)
    (total : z + balance xs = target)
    (small : ∀ x ∈ xs, -W ≤ x.1 ∧ x.1 ≤ W) :
    ∃ ys, xs.Perm ys ∧ route W target z ys := by
  induction fuel generalizing xs z with
  | zero =>
    have h : xs = [] := List.eq_nil_of_length_eq_zero (by omega)
    subst xs
    exact ⟨[], .nil, by simpa [balance, route] using total⟩
  | succ fuel ih =>
    by_cases nil : xs = []
    · subst xs
      exact ⟨[], .nil, by simpa [balance, route] using total⟩
    have choose : ∃ x ∈ xs, (z < target → 0 < x.1) ∧ (target < z → x.1 < 0) := by
      rcases Int.lt_trichotomy z target with h | h | h
      · obtain ⟨x, mem, pos⟩ := (signs xs).1 (by omega)
        exact ⟨x, mem, by omega⟩
      · cases xs with
        | nil => contradiction
        | cons x tail => exact ⟨x, by simp, by omega⟩
      · obtain ⟨x, mem, neg⟩ := (signs xs).2 (by omega)
        exact ⟨x, mem, by omega⟩
    obtain ⟨x, mem, up, down⟩ := choose
    have perm := List.perm_cons_erase mem
    have rest : (xs.erase x).length ≤ fuel := by
      rw [List.length_erase_of_mem mem]
      omega
    have next : fits W target (z+x.1) := by
      have size := small x mem
      unfold fits at *
      omega
    have eq : balance xs = x.1 + balance (xs.erase x) := by
      simpa [balance] using unchanged perm
    obtain ⟨ys, hp, path⟩ := ih (z+x.1) (xs.erase x) rest next (by omega)
      (fun y h => small y (List.mem_of_mem_erase h))
    exact ⟨x :: ys, perm.trans (.cons x hp), next, path⟩

#print axioms unchanged
#print axioms signs
#print axioms reorder
end SplitArithmetic
