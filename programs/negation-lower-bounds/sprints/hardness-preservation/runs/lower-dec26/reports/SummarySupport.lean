import Std

namespace SummarySupport

/-- In a split at a pivot, all affected sites still alive after this step
    double their contribution to the potential. The masses below are scaled
    by a common denominator. -/
theorem pivot (left right point outside unit : Nat) (small : 2 * point ≤ unit) :
    2 * (left + right + point + outside) ≤
      2 * (2 * max left right + outside) + unit := by
  have hl := Nat.le_max_left left right
  have hr := Nat.le_max_right left right
  omega

/-- If one third of the sites survive in expectation and |free| ≤ |sites|,
    at least a fifth of outcomes retain at least a sixth. -/
theorem retain (visits good allSites below : Nat)
    (average : good + below = visits)
    (mean : allSites ≤ 3 * visits)
    (bad : 6 * below ≤ allSites - good)
    (bounded : good ≤ allSites) : allSites ≤ 5 * good := by
  omega

/-- The lower part of a chain is contained in a false subcube. The upper
    part is contained in a true subcube. Monotonicity covers every point,
    including points off the chain. -/
theorem split {S : Type} (f : (S → Bool) → Prop)
    (mono : ∀ x y, (∀ i, x i = true → y i = true) → f x → f y)
    (lo hi : S → Bool) (hl : ¬ f lo) (hh : f hi) :
    (∀ x, (∀ i, lo i = false → x i = false) → ¬ f x) ∧
    (∀ y, (∀ i, hi i = true → y i = true) → f y) := by
  constructor
  · intro x h hx
    apply hl
    apply mono x lo _ hx
    intro i he
    cases b : lo i with
    | false => simp [h i b] at he
    | true => rfl
  · exact fun y h => mono hi y h hh

end SummarySupport
#print axioms SummarySupport.pivot
#print axioms SummarySupport.retain
#print axioms SummarySupport.split
