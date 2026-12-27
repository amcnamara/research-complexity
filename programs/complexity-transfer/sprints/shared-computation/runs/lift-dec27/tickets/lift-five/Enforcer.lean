import Std

namespace Enforcer

/-- false-only, true-only, or one address for each value -/
inductive Table where
| lo | hi | mix
open Table

def n : Table → Bool → Nat
  | lo, false => 2
  | hi, true => 2
  | mix, _ => 1
  | _, _ => 0

def pair (a b : Nat) := (a == 2) && (b == 2)

/-- Counts of the six sets of zero tuples in equation (5), before
    repairs. The first disjunction allows constant true t. The second
    detects an active repair. All other tests are direct split witnesses. -/
def check (t a b c d : Table) : Bool :=
  let i := n t false * n a false * n b true
  let j := n a false * n b false * n c true
  let k := n b false * n c false * n d true
  let l := n b false * n c false * n d false
  let u := n t false * n a true * n d true
  let v := n t false * n a true * n d false
  n t false == 0 ||
    (j != 0 && k != 0 && l != 0) ||
    i >= 4 || j >= 4 || k >= 4 || l >= 4 || u >= 4 || v >= 4 ||
    pair i u || pair i v || pair j u || pair j v ||
    pair i j || pair i k || pair i l ||
    pair j k || pair j l ||
    pair k l || pair k v || pair u l || pair u v ||
    ((i == 2 || j == 2) && u == 1 && v == 1) ||
    ((u == 2 || v == 2) && i == 1 && j == 1)

def each (p : Table → Bool) : Bool := p lo && p hi && p mix

theorem every (p : Table → Bool) (h : each p = true) (x : Table) :
    p x = true := by
  simp only [each,Bool.and_eq_true] at h
  cases x with
  | lo => exact h.1.1
  | hi => exact h.1.2
  | mix => exact h.2

set_option maxRecDepth 4000 in
set_option maxHeartbeats 2000000 in
theorem profiles (t a b c d : Table) : check t a b c d = true := by
  have h : (each fun w => each fun x => each fun y => each fun z =>
      each (check w x y z)) = true := by decide
  exact every _ (every _ (every _ (every _ (every _ h t) a) b) c) d

#print axioms profiles
end Enforcer
