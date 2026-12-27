import Mathlib.Data.List.Basic
import Mathlib.Algebra.BigOperators.Group.List.Defs

/-! Record the owners of selected appends in chronological order.
A deepest remaining frame contributes a contiguous sublist. Delete it
and repeat. The counts in Peel record switches within each deleted frame. -/

namespace NestedFrames

def turns : List Bool → ℕ
  | [] => 0
  | [_] => 0
  | a :: b :: xs => (if a = b then 0 else 1) + turns (b :: xs)

theorem boundary (x y : List Bool) :
    turns x + turns y ≤ turns (x ++ y) ∧
    turns (x ++ y) ≤ turns x + turns y + 1 := by
  induction x with
  | nil => simp [turns]
  | cons a xs ih =>
    cases xs with
    | nil =>
      cases y with
      | nil => simp [turns]
      | cons b ys =>
        simp only [List.cons_append, List.nil_append, turns]
        split <;> omega
    | cons b bs =>
      simp only [List.cons_append] at ih ⊢
      simp only [turns]
      omega

theorem delete (p w s : List Bool) :
    turns (p ++ s) + turns w ≤ turns (p ++ w ++ s) + 1 := by
  have h := (boundary p s).2
  have a := (boundary p w).1
  have b := (boundary (p ++ w) s).1
  omega

inductive Peel : List Bool → List ℕ → Prop where
  | single (w : List Bool) : Peel w [turns w]
  | next (p w s : List Bool) (cs : List ℕ) :
      Peel (p ++ s) cs → Peel (p ++ w ++ s) (turns w :: cs)

/-- One first switch per selected frame plus at most J-1 more. -/
theorem excess {w : List Bool} {cs : List ℕ} (h : Peel w cs)
    {J : ℕ} (visits : turns w ≤ J) : cs.sum + 1 ≤ J + cs.length := by
  suffices cs.sum + 1 ≤ turns w + cs.length by omega
  clear visits
  induction h with
  | single w => simp
  | next p w s cs _ ih =>
    have h := delete p w s
    simp only [List.sum_cons, List.length_cons]
    omega

#print axioms boundary
#print axioms delete
#print axioms excess
end NestedFrames
