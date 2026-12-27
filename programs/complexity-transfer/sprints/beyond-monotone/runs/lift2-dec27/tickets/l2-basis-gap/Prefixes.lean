import Std.Tactic

/-!
Logical core of price.md, conditional on the two prefix events and the
linear algebra estimates on a fixed word. No probability, graph or gate
model is formalized here.
-/

namespace BasisGap

/-- AND of the test outputs up to p, with no condition on test 0. -/
def through (test : Nat → Prop) (p : Nat) : Prop :=
  ∀ i, 1 ≤ i → i ≤ p → test i

/-- The test is unconstrained strictly after the first dependent prefix. -/
theorem through_iff (test : Nat → Prop) (a first p : Nat)
    (positive : 1 ≤ first)
    (indep : ∀ i, 1 ≤ i → i < first → i ≤ a → test i)
    (fail : first ≤ a → ¬ test first)
    (hp : p ≤ a) : through test p ↔ p < first := by
  constructor
  · intro ok
    by_cases h : p < first
    · exact h
    · have bad := ok first positive (by omega)
      exact (fail (by omega) bad).elim
  · intro lt i lo hi
    exact indep i lo (by omega) (by omega)

/-- a is the bottom weight, x is the actual weight, r the enabled rank
    and m the dimension of the total span. -/
def guard (a g x m r p : Nat) : Prop :=
  p = a ∨ m ≤ p + g ∨ a - p ≤ x - r

/-- Dual threshold for a nonconstant guard. Threshold j is expressed by
    an equation to avoid encoding a nonpositive threshold as a Nat. -/
theorem dual_guard (a g x m n r p j : Nat)
    (pa : p < a)
    (large : p + g < m) (nullity : x - r ≤ n - m)
    (threshold : j + m + a = n + p + 1) :
    j ≤ n - a - g ∧
    (guard a g x m r p ↔ ¬ j ≤ n - m - (x - r)) := by
  unfold guard
  omega

/-- When the rank threshold would be nonpositive the guard is false. -/
theorem vacuous (a g x m n r p : Nat) (pa : p < a)
    (large : p + g < m) (mn : m ≤ n) (nullity : x - r ≤ n - m)
    (threshold : n + p + 1 ≤ m + a) : ¬ guard a g x m r p := by
  unfold guard
  omega

variable {ListId Variant : Type}

/-- Variant includes the original list and all shifts. -/
def trial (test : ListId → Variant → Nat → Prop)
    (a g x m r : Nat) : Prop :=
  ∃ p, 1 ≤ p ∧ p ≤ a ∧ guard a g x m r p ∧
    ∃ l, ∀ v, through (test l v) p

/-- One witness at min(r,a) suffices on a true word. On a false word
    only one failed prefix per list at or below max(1,r-g) is needed.
    In particular failures of different lists can use different variants. -/
theorem trial_exact (test : ListId → Variant → Nat → Prop)
    (first : ListId → Variant → Nat) (a g x m r : Nat) (target : Prop)
    (window : 1 ≤ a ∧ a ≤ x ∧ x ≤ a + g)
    (bound : r ≤ m ∧ r ≤ x)
    (pos : ∀ l v, 1 ≤ first l v)
    (indep : ∀ l v i, 1 ≤ i → i < first l v → i ≤ a → test l v i)
    (fail : ∀ l v, first l v ≤ a → ¬ test l v (first l v))
    (yes : target → 1 ≤ r ∧ ∃ l, ∀ v, min r a < first l v)
    (no : ¬ target → max 1 (r - g) ≤ a →
      ∀ l, ∃ v, first l v ≤ max 1 (r - g)) :
    trial test a g x m r ↔ target := by
  constructor
  · rintro ⟨p, hp, pa, grd, l, hl⟩
    by_cases ok : target
    · exact ok
    · unfold guard at grd
      have low : max 1 (r - g) ≤ p := by omega
      obtain ⟨v, bad⟩ := no ok (by omega) l
      have good := (through_iff _ a _ p (pos l v) (indep l v)
        (fail l v) pa).mp (hl v)
      omega
  · intro ok
    obtain ⟨hr, l, works⟩ := yes ok
    refine ⟨min r a, by omega, by omega, ?_, l, ?_⟩
    · unfold guard
      omega
    · intro v
      exact (through_iff _ a _ _ (pos l v) (indep l v)
        (fail l v) (by omega)).mpr (works v)

/-- Strict threshold gap with 1/128 tolerance. Counts are integral.
    hit counts certified basis trials and bad counts uncertified negatives. -/
theorem threshold_gap (d hit bad actualYes actualNo : Nat)
    (hd : 0 < d) (yes : 35*d ≤ 128*hit) (no : 128*bad ≤ 33*d)
    (witness : hit ≤ actualYes) (escape : actualNo ≤ bad) :
    17*d ≤ 64*actualYes ∧ 64*actualNo < 17*d := by omega

#print axioms through_iff
#print axioms dual_guard
#print axioms vacuous
#print axioms trial_exact
#print axioms threshold_gap

end BasisGap
