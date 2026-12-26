import Std

/-!
Quotas over a list of disjoint block counts.  A requirement is indexed
by a vector of upper caps whose total falls short of the quota.
-/
namespace Alternation

inductive fits : List Nat → List Nat → Prop where
  | nil : fits [] []
  | cons {x y : Nat} {a b : List Nat} : x ≤ y → fits a b → fits (x::a) (y::b)

theorem reflexive (x : List Nat) : fits x x := by
  induction x with
  | nil => exact .nil
  | cons _ _ ih => exact .cons (by omega) ih

theorem totals {x y : List Nat} (h : fits x y) : x.sum ≤ y.sum := by
  induction h with
  | nil => simp
  | cons h _ ih =>
    simp only [List.sum_cons]
    exact Nat.add_le_add h ih

theorem quota {x sizes : List Nat} (hx : fits x sizes) (p : Nat) :
    p ≤ x.sum ↔ ∀ caps, fits caps sizes → caps.sum < p → ¬ fits x caps := by
  constructor
  · intro h caps _ low test
    have := totals test
    omega
  · intro h
    exact Nat.le_of_not_gt (fun a => h x hx a (reflexive x))

theorem split {x sizes : List Nat} (hx : fits x sizes) (p : Nat) :
    p ≤ x.sum ↔ ∃ a, fits a sizes ∧ p ≤ a.sum ∧ fits a x := by
  constructor
  · exact fun h => ⟨x, hx, h, reflexive x⟩
  · rintro ⟨a,_,b,c⟩
    exact Nat.le_trans b (totals c)

/-- If a bit is lost at a tight weight, an identically retained
alternative cannot serve that requirement. Reselection can. -/
theorem reselect (p other fresh : Nat) (tight : p = other + 1)
    (gain : 1 ≤ fresh) :
    ¬ p ≤ other ∧ p ≤ other + fresh := by
  omega

#print axioms quota
#print axioms split
#print axioms reselect
end Alternation
