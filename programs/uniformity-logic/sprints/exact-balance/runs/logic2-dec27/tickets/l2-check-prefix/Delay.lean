import Std

/- A stage's search is assumed to terminate with actual step count t and
   horizon x.  We work with its observable report after n steps.  No cost
   of implementing this report is established by the following lemmas. -/
namespace PrefixReview

def boundary (a t x : Nat) : Nat := max a (max (t+1) (x+1))

def report (n t x : Nat) : Option (Nat × Nat) :=
  if t ≤ n then some (t, x) else none

def advance (n a : Nat) (seen : Option (Nat × Nat)) : Option Nat :=
  if n < a then none else
  match seen with
  | none => none
  | some (t, x) =>
    if t < n ∧ x < n then some (boundary a t x) else none

theorem cutoff (n a t x : Nat) :
    advance n a (report n t x) =
      if boundary a t x ≤ n then some (boundary a t x) else none := by
  by_cases ok : boundary a t x ≤ n
  · have : a ≤ n ∧ t < n ∧ x < n := by unfold boundary at ok; omega
    simp [advance, report, Nat.not_lt.mpr this.1, this.2.1,
      Nat.le_of_lt this.2.1, this.2.2, ok]
  · rw [if_neg ok]
    by_cases big : n < a
    · simp [advance, big]
    by_cases done : t ≤ n
    · have out : ¬(t < n ∧ x < n) := by unfold boundary at ok; omega
      simp [advance, report, big, done, out]
    · simp [advance, report, big, done]

theorem contained (r a t x z : Nat) (lo : r ≤ z) (hi : z ≤ x) :
    r ≤ z ∧ z < boundary a t x := by
  unfold boundary
  omega

def locate (jump : Nat → Option Nat) (s : Nat) : Nat → Nat
  | 0 => s
  | f+1 => match jump s with
    | none => s
    | some _ => locate jump (s+1) f

/-- Given enough stages and correct truncated steps, no hidden future
    boundary needs to be computed. -/
theorem located (r : Nat → Nat) (jump : Nat → Option Nat) (n : Nat)
    (exactStep : ∀ i, jump i = if r (i+1) ≤ n then some (r (i+1)) else none)
    (s f : Nat) (lo : r s ≤ n) (hi : n < r (s+f+1)) :
    r (locate jump s f) ≤ n ∧ n < r (locate jump s f + 1) := by
  induction f generalizing s with
  | zero => exact ⟨lo, hi⟩
  | succ f ih =>
    rw [locate, exactStep]
    by_cases q : r (s+1) ≤ n
    · rw [if_pos q]
      have eq : s + f.succ + 1 = s + 1 + f + 1 := by omega
      rw [eq] at hi
      exact ih (s+1) q hi
    · rw [if_neg q]
      exact ⟨lo, Nat.lt_of_not_le q⟩

/-- At a right endpoint v with v ≥ k*u, the fraction of bad exponents
    up to v is at least (k-1)/(2*k) when k and v are positive. -/
theorem density (u v bad k : Nat) (many : v+1 ≤ 2*bad + u) (ratio : k*u ≤ v) :
    (k-1)*v ≤ 2*k*bad := by
  have h := Nat.mul_le_mul_left k many
  rw [Nat.mul_add, Nat.mul_add, Nat.mul_one, ← Nat.mul_assoc k 2 bad,
      Nat.mul_comm k 2] at h
  rw [Nat.sub_mul, Nat.one_mul]
  omega

/-- Raw arguments with arbitrary, even different offsets in the two
    windows.  Here d is the bin width divided by four. -/
theorem spacing (S : Nat → Nat) (b g l : Nat)
    (gap : ∀ z, b ≤ z → z < b + l → S z + g ≤ S (z+1)) :
    S b + l*g ≤ S (b+l) := by
  induction l with
  | zero => simp
  | succ l ih =>
    have prev := ih (fun z hz hn => gap z hz (by omega))
    have step := gap (b+l) (by omega) (by omega)
    rw [Nat.succ_mul, Nat.add_succ, ← Nat.add_assoc]
    exact Nat.le_trans (Nat.add_le_add_right prev g) step

theorem insideWindows (S : Nat → Nat) (b d g i j : Nat)
    (gap : ∀ z, b ≤ z → z < b + 8*d → S z + g ≤ S (z+1))
    (left : i < d*g) (right : j < d*g) :
    S b + i < S (b+d) ∧ S (b+4*d) + j < S (b+4*d+d) := by
  have l := spacing S b g d (fun z h k => gap z h (by omega))
  have r := spacing S (b+4*d) g d (fun z h k => gap z (by omega) (by omega))
  omega

/-- Signed errors u and v in the two windows.  A false positive may tie.
    A false negative must strictly cross the threshold. -/
theorem pairCost (u v gap d : Int)
    (wrong : (gap = 0 ∧ 2*d ≤ gap + v - u) ∨
             (4*d ≤ gap ∧ gap + v - u < 2*d)) :
    2*d ≤ (u.natAbs : Int) + v.natAbs ∧
    (d ≤ (u.natAbs : Int) ∨ d ≤ (v.natAbs : Int)) := by
  omega

#print axioms pairCost
#print axioms cutoff
#print axioms contained
#print axioms located
#print axioms density
#print axioms spacing
#print axioms insideWindows

end PrefixReview
