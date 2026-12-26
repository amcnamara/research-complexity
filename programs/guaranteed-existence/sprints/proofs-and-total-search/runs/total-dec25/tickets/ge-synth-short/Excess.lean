import Mathlib.Algebra.BigOperators.Group.List.Basic
import Mathlib.Tactic.Ring

/-! Local algebra of the ordered collision construction. -/
namespace OrderedExcess

def noneOn (xs : List ℤ) : ℤ := ((xs.map fun x => 1 - x).prod)

def first : List ℤ → ℤ
  | [] => 0
  | x :: xs => x + (1-x)*first xs

theorem split (xs : List ℤ) : first xs = 1 - noneOn xs := by
  induction xs with
  | nil => simp [first, noneOn]
  | cons x xs ih =>
    simp only [first, ih, noneOn, List.map_cons, List.prod_cons]
    ring

/-- Different earlier orders may be used for each later position. -/
theorem reorder (xs ys : List ℤ) (p : xs.Perm ys) : first xs = first ys := by
  rw [split, split]
  unfold noneOn
  rw [(p.map (fun x => 1 - x)).prod_eq]

/-- Charge a later mark if the earlier list is nonempty on the input. -/
theorem step (x : ℤ) (xs ys : List ℤ) (p : xs.Perm ys) :
    (xs.sum - first xs) + x * first ys =
      (x :: xs).sum - first (x :: xs) := by
  rw [← reorder xs ys p, List.sum_cons, first]
  ring

/-- Splitting a bare pair at a fresh bit works on all assignments. -/
theorem pad (a b z : ℤ) : a*b = a*b*z + a*b*(1-z) := by ring

/-- Both signs of the excess identity, once row and column sums are known. -/
theorem surplus (m n w p q : ℤ) :
    (m-p) + (w-q) - (w-p) = (m-n) + (n-q) := by ring

end OrderedExcess

#print axioms OrderedExcess.split
#print axioms OrderedExcess.reorder
#print axioms OrderedExcess.step
#print axioms OrderedExcess.pad
#print axioms OrderedExcess.surplus
