import Mathlib.Algebra.BigOperators.Group.List.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-! First missing copy. The seed value can itself be a complemented bit.
The path charge keeps the complete prefix, so later recoveries are harmless. -/
namespace SignChain
variable {R : Type*} [CommRing R]

def firstBreak (p : R) : List R → R
  | [] => 0
  | q :: qs => p*(1-q) + p*firstBreak q qs

theorem partition (p : R) (qs : List R) :
    firstBreak p qs + p * qs.prod = p := by
  induction qs generalizing p with
  | nil => simp [firstBreak]
  | cons q qs ih =>
    simp only [firstBreak, List.prod_cons]
    rw [add_assoc, ← mul_add, ih q]
    ring

/-- The input equality is unconditional. The common prefix is inserted once,
rather than paying a separate break on every use of a long chain. -/
theorem common (p w : R) (qs : List R) (hw : w = 1) :
    firstBreak p qs + p * qs.prod * w = p := by
  rw [hw, mul_one, partition]

theorem concatenate (xs ys : List R) :
    firstBreak 1 (xs ++ ys) = firstBreak 1 xs + xs.prod * firstBreak 1 ys := by
  have a := partition (1 : R) (xs ++ ys)
  have b := partition (1 : R) xs
  have c := partition (1 : R) ys
  rw [List.prod_append] at a
  rw [eq_sub_of_add_eq a, eq_sub_of_add_eq b, eq_sub_of_add_eq c]
  ring

/-- Flipping a suffix violates exactly the edge entering the suffix. -/
def copy (j i : ℕ) : Bool := decide (i < j)

theorem privateEdge (i j : ℕ) :
    (copy j i = true ∧ copy j (i+1) = false) ↔ i+1 = j := by
  simp only [copy, decide_eq_true_eq, decide_eq_false_iff_not]
  omega

/-- All old violations die under a suffix flip if falsification can only
decrease outside the old private clause and one of its tests is removed. -/
theorem suffix {I : Type*} (before after : I → Prop) (c : I)
    (privateAt : ∀ i, before i ↔ i = c) (repair : ¬ after c)
    (monotone : ∀ i, after i → before i) : ∀ i, ¬ after i := by
  intro i h
  have e : i = c := (privateAt i).mp (monotone i h)
  exact repair (e ▸ h)

/-- Count copies, six-clause enforcers and fresh deficit inputs together. -/
theorem incidence (v m e f n : ℕ)
    (copies : e + 2*v = 3*m)
    (deficit : f + 3*(m+7*e) = 4*(v+6*e))
    (bits : n = v + 6*e + 2*f) :
    n + 15*v = 30*m ∧ 4*n = 3*(m + 7*e + 3*f) := by
  constructor <;> omega

#print axioms partition
#print axioms common
#print axioms concatenate
#print axioms privateEdge
#print axioms suffix
#print axioms incidence
end SignChain
