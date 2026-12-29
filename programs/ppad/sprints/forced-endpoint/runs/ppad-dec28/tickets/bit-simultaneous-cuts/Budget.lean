import Mathlib.Data.Nat.Basic

namespace PlacedBudget

/-- Contract vertices with one incoming prefix edge. -/
inductive Tree
  | leaf
  | merge (left right : Tree)

def leaves : Tree → ℕ
  | .leaf => 1
  | .merge a b => leaves a + leaves b

def merges : Tree → ℕ
  | .leaf => 0
  | .merge a b => merges a + merges b + 1

/-- One transmission of polarity per child edge and an extra
    blocking gate at each bottom merge. -/
def charge : Tree → ℕ
  | .leaf => 0
  | .merge a b => charge a + charge b + 2 +
    (match a,b with | .leaf,.leaf => 1 | _,_ => 0)

theorem skeleton (t : Tree) :
    merges t + 1 = leaves t ∧
    2 * merges t + (match t with | .leaf => 0 | _ => 1) ≤ charge t := by
  induction t with
  | leaf => decide
  | merge a b ha hb =>
    obtain ⟨ha₁, ha₂⟩ := ha
    obtain ⟨hb₁, hb₂⟩ := hb
    simp only [leaves, merges, charge]
    cases a <;> cases b <;> simp only at * <;> omega

def component (t : Tree) : ℕ :=
  merges t + charge t + (match t with | .leaf => 1 | _ => 0)

theorem one (t : Tree) : 3 * leaves t ≤ component t + 2 := by
  obtain ⟨a, b⟩ := skeleton t
  cases t with
  | leaf => decide
  | merge x y =>
    simp only [component] at *
    omega

theorem forest (f : List Tree) :
    3 * (f.map leaves).sum ≤ (f.map component).sum + 2 * f.length := by
  induction f with
  | nil => decide
  | cons t ts ih =>
    have := one t
    simp only [List.map_cons, List.sum_cons, List.length_cons]
    omega

/-- In the larger graph a nonsink sends at least one edge and
    every split sends at least one extra. -/
theorem larger (s h q excess z : ℕ)
    (capacity : s + h + excess ≤ 2*h + q)
    (stops : z ≤ excess + q) :
    s + z ≤ h + 2*q := by omega

theorem successor (n r s h q z sent cost : ℕ)
    (telescoping : cost + 3*s ≥ 3*n + s + h + 3*sent)
    (exitBound : q ≤ sent + 1)
    (physical : s + z ≤ h + 2*q)
    (collision : s ≤ z + 2*r) :
    3*n ≤ cost + 2*r + 2 := by omega

theorem predecessor (n s h q sent cost : ℕ) (f : List Tree) (sub : s ≤ n)
    (telescoping : cost + 3*s ≥ 3*n + s + h + 3*sent)
    (exitBound : q ≤ sent + 1)
    (physical : s + f.length ≤ h + 2*q)
    (leavesLeft : s ≤ (f.map leaves).sum + 2)
    (paid : (f.map component).sum ≤ h) :
    8*n ≤ 3*cost + 10 := by
  have := forest f
  omega

theorem combined (n r bS bP cS cP : ℕ)
    (s : 3*n ≤ bS + 3*cS + 2*r + 2)
    (p : 8*n ≤ 3*(bP + 3*cP) + 10) :
    17*n ≤ 3*(bS + bP) + 9*(cS + cP) + 6*r + 16 := by omega

#print axioms skeleton
#print axioms one
#print axioms forest
#print axioms larger
#print axioms successor
#print axioms predecessor
#print axioms combined
end PlacedBudget
