import Std

/-!
For the two-group construction take the second group to be a singleton.
The first group is a chain of prefix disjunctions. Accumulate collisions
along the same chain. The unused final activity and initial identity
operations have no physical gates.
-/

namespace PinChain

def ones : List Bool → Nat
  | [] => 0
  | b :: l => b.toNat + ones l

def seen (p : List Bool) := decide (0 < ones p)
def clash (p : List Bool) := decide (1 < ones p)

/-- Carry activity and presence of a collision for an already read prefix. -/
def scan : List Bool → Bool → Bool → Bool
  | [], _, c => !c
  | b :: l, a, c => scan l (a || b) (c || (a && b))

def guard (x : List Bool) := scan x false false

theorem scan_spec (l : List Bool) (a c : Bool) :
    scan l a c = true ↔ c = false ∧ a.toNat + ones l ≤ 1 := by
  induction l generalizing a c with
  | nil => cases a <;> cases c <;> decide
  | cons b l ih =>
    rw [scan, ih]
    cases a <;> cases b <;> cases c <;> simp [ones] <;> omega

@[simp] theorem weight (x : List Bool) :
    guard x = true ↔ ones x ≤ 1 := by
  simp [guard, scan_spec]

@[simp] theorem append_ones (p r : List Bool) : ones (p ++ r) = ones p + ones r := by
  induction p with
  | nil => simp [ones]
  | cons b p ih => simp [ones, ih, Nat.add_assoc]

@[simp] theorem zeros (n : Nat) : ones (List.replicate n false) = 0 := by
  induction n with
  | zero => rfl
  | succ n ih => simp [List.replicate_succ, ones, ih]

theorem cut (p r : List Bool) :
    guard (p ++ r) = scan r (seen p) (clash p) := by
  apply Bool.eq_iff_iff.mpr
  rw [weight, append_ones, scan_spec]
  by_cases pos : 0 < ones p <;> simp [clash, seen, pos] <;> omega

/-- k counts excess positions in the prefix, r those after the test site. -/
inductive Site where
  | activity (k r : Nat)   -- prefix k+2, then at least one further input
  | pair (k r : Nat)       -- prefix k+1, AND with the next input
  | aggregate (k r : Nat)  -- collision OR after k+3 inputs
  | invert (k : Nat)       -- final NOT on k+2 inputs

def Site.size : Site → Nat
  | .activity k r => k + 2 + (r+1)
  | .pair k r => k + 1 + (r+1)
  | .aggregate k r => k + 3 + r
  | .invert k => k + 2

def splitAt (l : List Bool) (n : Nat) (f : List Bool → List Bool → Bool) :=
  f (l.take n) (l.drop n)

private theorem atCut (p r : List Bool) (n : Nat) (e : p.length = n)
    (f : List Bool → List Bool → Bool) : splitAt (p ++ r) n f = f p r := by
  subst n
  simp [splitAt]

/-- Replace just the output at the named site. The pinned activity is used
both for the next collision and for computing the following activity. -/
def Site.pin (s : Site) (v : Bool) (x : List Bool) : Bool :=
  match s with
  | .activity k _ => splitAt x (k+2) fun p r => scan r v (clash p)
  | .pair k _ => splitAt x (k+1) fun p r =>
      match r with
      | [] => false  -- impossible at s.size
      | b :: t => scan t (seen p || b) (clash p || v)
  | .aggregate k _ => splitAt x (k+3) fun p r => scan r (seen p) v
  | .invert _ => v

private theorem differ (a b : Bool)
    (h : (a = true ↔ ¬ b = true)) : a ≠ b := by
  cases a <;> cases b <;> simp_all

/-- Both polarities of every paid site have witnesses of weight at most two. -/
theorem detects (s : Site) (v : Bool) :
    ∃ x, x.length = s.size ∧ ones x ≤ 2 ∧ s.pin v x ≠ guard x := by
  cases s with
  | activity k r =>
    let p := (!v) :: List.replicate (k+1) false
    let t := true :: List.replicate r false
    have len : p.length = k+2 := by simp [p]
    refine ⟨p ++ t, by simp [Site.size, len, t], ?_, ?_⟩
    · cases v <;> simp [p, t, ones]
    apply differ
    rw [Site.pin, atCut p t _ len]
    cases v <;> simp [weight, scan_spec, clash, p, t, ones]
  | pair k r =>
    let p := (!v) :: List.replicate k false
    let t := (!v) :: List.replicate r false
    have len : p.length = k+1 := by simp [p]
    refine ⟨p ++ t, by simp [Site.size, len, t], ?_, ?_⟩
    · cases v <;> simp [p, t, ones]
    apply differ
    rw [Site.pin, atCut p t _ len]
    cases v <;> simp [weight, scan_spec, seen, clash, p, t, ones]
  | aggregate k r =>
    let p := (!v) :: (!v) :: List.replicate (k+1) false
    let t := List.replicate r false
    have len : p.length = k+3 := by simp [p]
    refine ⟨p ++ t, by simp [Site.size, len, t], ?_, ?_⟩
    · cases v <;> simp [p, t, ones]
    apply differ
    rw [Site.pin, atCut p t _ len]
    cases v <;> simp [weight, scan_spec, seen, p, t, ones]
  | invert k =>
    refine ⟨v :: v :: List.replicate k false, by simp [Site.size], ?_, ?_⟩
    · cases v <;> simp [ones]
    apply differ
    cases v <;> simp [Site.pin, weight, ones]

#print axioms cut
#print axioms detects

end PinChain
