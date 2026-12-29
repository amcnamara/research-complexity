import Mathlib.Data.Nat.Basic

namespace DenseLevels

def orig (a b c d : Bool) := (a && b) || (c && d)
def cross (a b c d : Bool) := (a || c) && (b || d)

/-- The four original path settings and both constant settings. -/
theorem paths (f : Bool → Bool → Bool → Bool → Bool)
    (hf : f = orig ∨ f = cross) (v : Bool) :
    f v true false false = v ∧ f true v false false = v ∧
    f false false v true = v ∧ f false false true v = v ∧ f v v v v = v := by
  rcases hf with rfl | rfl <;> cases v <;> decide

/- One plain bottom OR on two raw literals. Each additional stage
   consists of two plain ORs on computed signals and a plain AND. -/
inductive Block : ℕ → Type
| raw : Bool → Bool → Block 0
| step {n} : Block n → Block n → Block n → Block n → Block (n+1)

def someBit : {n : ℕ} → Block n → Bool
  | _, .raw x y => x || y
  | _, .step a b c d => (someBit a || someBit b) || (someBit c || someBit d)

def frozen : {n : ℕ} → Block n → Bool
  | _, .raw x y => x || y
  | _, .step a b c d =>
    !(!((frozen a) || (frozen c)) && !((frozen b) || (frozen d)))

theorem aggregate {n : ℕ} (t : Block n) : frozen t = someBit t := by
  induction t with
  | raw => rfl
  | step a b c d ia ib ic id =>
    simp only [frozen, someBit, ia, ib, ic, id]
    cases ha : someBit a <;> cases hb : someBit b <;>
      cases hc : someBit c <;> cases hd : someBit d <;> decide

def copyGate (done v : Bool) := if done then !(v || v) else (v || v)

theorem ordinaryTop (v w : Bool) :
    (copyGate false v && copyGate false w) = (v && w) := by
  cases v <;> cases w <;> decide

theorem frozenTop {n : ℕ} (a b : Block n) :
    (!(copyGate true (frozen a) && copyGate true (frozen b))) =
      (someBit a || someBit b) := by
  rw [aggregate, aggregate]
  cases ha : someBit a <;> cases hb : someBit b <;> decide

/-- A pair of unrestricted lower signals can invalidate general equality. -/
example : orig true false false true ≠ cross true false false true := by decide

#print axioms paths
#print axioms aggregate
#print axioms ordinaryTop
#print axioms frozenTop
end DenseLevels
