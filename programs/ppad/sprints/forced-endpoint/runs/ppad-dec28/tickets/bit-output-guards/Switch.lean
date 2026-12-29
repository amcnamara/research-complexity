import Mathlib.Data.Nat.Basic

namespace OutputSwitch

/- On both tests the first merge supplies the same binary signal up to
   fixed signs. The suffix may implement a different unary map per test. -/
theorem conflict (merge : Bool → Bool → Bool) (left right : Bool → Bool)
    (isOr : ∀ a b, left (merge a b) = (a || b))
    (isAnd : ∀ a b, right (merge a b) = (a && b)) : False := by
  have h₁ : merge false false ≠ merge false true := by
    intro e
    have h := congrArg left e
    simp [isOr] at h
  have h₂ : merge false true ≠ merge true true := by
    intro e
    have h := congrArg right e
    simp [isAnd] at h
  have h₃ : merge false false ≠ merge true true := by
    intro e
    have h := congrArg left e
    simp [isOr] at h
  cases a : merge false false <;> cases b : merge false true <;>
    cases c : merge true true <;> simp_all

inductive Tree : ℕ → Type
| leaf : Bool → Tree 0
| join {d} : Tree d → Tree d → Tree (d+1)

def anyLeaf : {d : ℕ} → Tree d → Bool
  | _, .leaf b => b
  | _, .join l r => anyLeaf l || anyLeaf r

def frozen : {d : ℕ} → Tree d → Bool
  | _, .leaf b => b
  | d+1, .join l r =>
    if d % 2 = 0 then !(frozen l || frozen r) else !(frozen l && frozen r)

theorem alternating {d : ℕ} (t : Tree d) :
    frozen t = if d % 2 = 0 then anyLeaf t else !(anyLeaf t) := by
  induction t with
  | leaf b => rfl
  | @join d l r il ir =>
    simp only [anyLeaf, frozen, il, ir]
    by_cases e : d % 2 = 0
    · have h : (d+1) % 2 ≠ 0 := by omega
      simp [h,e]
    · have h : (d+1) % 2 = 0 := by omega
      cases a : anyLeaf l <;> cases b : anyLeaf r <;> simp [e,h]

/-- The switch uses the same signal twice and the inversion is exact.
    The frozen flag models a prefix on a common-error row. -/
def clock (done j : Bool) : Bool :=
  let u := j && !j
  if done then !u else u

theorem select (done j row col bank : Bool)
    (before : done = false → row = bank)
    (after : done = true → col = bank) :
    (if clock done j then col else row) = bank := by
  cases done <;> cases j <;> simp_all [clock]

#print axioms conflict
#print axioms alternating
#print axioms select
end OutputSwitch
