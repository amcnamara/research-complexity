import Mathlib.Data.Finset.Max
import Mathlib.Data.Fintype.Powerset
import Mathlib.Tactic.Linarith

/-! A single stable exceptional set for all block starts.
The sampler and the edge guarantees are hypotheses here. -/
namespace JointPaths

/-- At fixed equations, name and good label, successful partial observations
from unrelated routes necessarily refer to the same pair. -/
theorem attach {V I A : Type*} (row : V → Prop) (obs : I → V → A)
    (unique : ∀ x y, row x → row y → x = y)
    (present : ∃ x, row x) (flag : I → A → Prop)
    (valid : ∀ i a, flag i a → ∃ y, row y ∧ obs i y = a) :
    ∃ x, row x ∧ ∀ i a, flag i a → obs i x = a := by
  obtain ⟨x,hx⟩ := present
  refine ⟨x,hx,?_⟩
  intro i a h
  obtain ⟨y,hy,e⟩ := valid i a h
  rw [unique x y hx hy,e]

variable {I : Type*} [Fintype I]

/-- The map need only preserve the size bound on small sets.
Iterating through many renewals costs no further exceptions. -/
theorem stable (f : Finset I → Finset I) (s : ℕ) (mono : Monotone f)
    (bound : ∀ A, 4*A.card ≤ s → 4*(f A).card ≤ s) :
    ∃ A, 4*A.card ≤ s ∧ f A = A := by
  classical
  let good (A : Finset I) := 4*A.card ≤ s ∧ A ⊆ f A
  let X := Finset.univ.filter good
  have ne : X.Nonempty := ⟨∅, Finset.mem_filter.mpr ⟨Finset.mem_univ _, by simp [good]⟩⟩
  obtain ⟨A,hA,largest⟩ := X.exists_max_image Finset.card ne
  have a : good A := (Finset.mem_filter.mp hA).2
  have b : good (f A) := ⟨bound A a.1,mono a.2⟩
  have stay : f A ∈ X := Finset.mem_filter.mpr ⟨Finset.mem_univ _,b⟩
  exact ⟨A,a.1,(Finset.eq_of_subset_of_card_le a.2 (largest _ stay)).symm⟩

/-- Scale (29) charges paths through unavailable vertices and the failed edges.
The second premise counts pairs by destination, the third by the first fault. -/
theorem exposure (s B p h D marked : ℕ) (hs : 0 < s)
    (scale : 256*B*(h+1)*p ≤ s^2)
    (dest : D*s ≤ 4*marked)
    (paths : marked ≤ (3*B*(h+1)+B)*p) : 16*D ≤ s := by
  apply Nat.le_of_mul_le_mul_right _ hs
  nlinarith [Nat.zero_le (B*h*p)]

theorem budget (fault bad s : ℕ)
    (base : 16*fault ≤ s) (new : 16*bad ≤ s) :
    4*(fault+bad) ≤ s := by omega

/-- A stable set with fewer than a quarter of paths lost to transit
outside it permits the original distance bound at every protected receiver. -/
theorem reliable [DecidableEq I] (s : ℕ) (lost : Finset I → I → Finset I)
    (f : Finset I → Finset I) (mono : Monotone f)
    (bound : ∀ A, 4*A.card ≤ s → 4*(f A).card ≤ s)
    (outside : ∀ A i, i ∉ f A → 4*(lost A i).card < s) :
    ∃ A, 4*A.card ≤ s ∧ f A = A ∧ ∀ i ∉ A, (A ∪ lost A i).card < s := by
  obtain ⟨A,ha,eq⟩ := stable f s mono bound
  refine ⟨A,ha,eq,?_⟩
  intro i hi
  have := outside A i (eq.symm ▸ hi)
  have := Finset.card_union_le A (lost A i)
  omega

#print axioms attach
#print axioms stable
#print axioms exposure
#print axioms budget
#print axioms reliable
end JointPaths
