import VisibleLabels
import Mathlib.Data.Fintype.Card

/-!
An extra hypothesis on the observations in VisibleLabels. Count the points of
the entire finite domain at which a Boolean observation is true.
-/
namespace ObservationSupport

open Finset VisibleLabels
open scoped Classical

variable {X A : Type} [Fintype X] (G : Renamings X)

def ones (q : X → Bool) : Finset X :=
  univ.filter fun z => q z = true

noncomputable def orbitPoints (x : X) : Finset X :=
  univ.filter fun z => (orbit G).r x z

def Allowed (k : ℕ) (q : X → Bool) : Prop :=
  (∀ g, G.allowed g → ∀ z, q (g z) = q z) ∧ (ones q).card ≤ k

private theorem mem_points {x z : X} :
    z ∈ orbitPoints G x ↔ (orbit G).r x z := by
  simp only [orbitPoints, mem_filter, mem_univ, true_and]

/-- Marking one point costs its whole orbit, even if the comparison
    concerns just two labels. -/
theorem orbit_lower_bound {x : X} {k : ℕ} {q : X → Bool}
    (hq : Allowed G k q) (hx : q x = true) :
    (orbitPoints G x).card ≤ k := by
  have sub : orbitPoints G x ⊆ ones q := by
    intro z hz
    obtain ⟨g, hg, rfl⟩ := (mem_points G).mp hz
    exact mem_filter.mpr ⟨mem_univ _, (hq.1 g hg x).trans hx⟩
  exact (card_le_card sub).trans hq.2

private theorem indicator {x y : X} {k : ℕ} (h : ¬ (orbit G).r x y)
    (small : (orbitPoints G x).card ≤ k) :
    ∃ q, Allowed G k q ∧ q x ≠ q y := by
  let q := fun z => decide ((orbit G).r x z)
  have exactSet : ones q = orbitPoints G x := by
    ext z
    simp only [ones, mem_filter, mem_univ, true_and, q, decide_eq_true_eq, mem_points]
  refine ⟨q, ⟨?_, ?_⟩, ?_⟩
  · intro g hg z
    have step : (orbit G).r z (g z) := ⟨g, hg, rfl⟩
    have same : (orbit G).r x (g z) ↔ (orbit G).r x z :=
      ⟨fun h' => (orbit G).iseqv.trans h' ((orbit G).iseqv.symm step),
       fun h' => (orbit G).iseqv.trans h' step⟩
    simp only [q, same]
  · rw [exactSet]
    exact small
  · simp [q, (orbit G).iseqv.refl x, h]

/-- For distinct orbits, the smaller orbit size is the exact minimum.
    Points in the same orbit can never be separated. -/
theorem separation_iff (k : ℕ) (x y : X) :
    (∃ q, Allowed G k q ∧ q x ≠ q y) ↔
      ¬ (orbit G).r x y ∧
        min (orbitPoints G x).card (orbitPoints G y).card ≤ k := by
  constructor
  · rintro ⟨q, hq, hne⟩
    constructor
    · rintro ⟨g, hg, rfl⟩
      exact hne (hq.1 g hg x).symm
    · apply min_le_iff.mpr
      rcases Bool.eq_false_or_eq_true (q x) with hx | hx
      · exact Or.inl (orbit_lower_bound G hq hx)
      · have hy : q y = true :=
          Bool.eq_true_of_not_eq_false (fun e => hne (hx.trans e.symm))
        exact Or.inr (orbit_lower_bound G hq hy)
  · rintro ⟨h, small⟩
    rcases min_le_iff.mp small with h₁ | h₂
    · exact indicator G h h₁
    · obtain ⟨q, hq, hne⟩ := indicator G
        (show ¬ (orbit G).r y x from fun e => h ((orbit G).iseqv.symm e)) h₂
      exact ⟨q, hq, Ne.symm hne⟩

/-- An orbit small enough to be marked must exhaust its projection fiber
    if all allowed observations agree there. Larger orbits can be invisible. -/
theorem fibers_iff (k : ℕ) (p : X → A)
    (preserves : ∀ g, G.allowed g → ∀ x, p (g x) = p x) :
    (∀ x y, p x = p y → ∀ q, Allowed G k q → q x = q y) ↔
      ∀ x, (orbitPoints G x).card ≤ k → ∀ y, p x = p y ↔ (orbit G).r x y := by
  constructor
  · intro agree x small y
    constructor
    · intro hp
      by_contra h
      obtain ⟨q, hq, hne⟩ := indicator G h small
      exact hne (agree x y hp q hq)
    · rintro ⟨g, hg, rfl⟩
      exact (preserves g hg x).symm
  · intro whole x y hp q hq
    by_contra hne
    obtain ⟨h, small⟩ := (separation_iff G k x y).mp ⟨q, hq, hne⟩
    rcases min_le_iff.mp small with h₁ | h₂
    · exact h ((whole x h₁ y).mp hp)
    · exact h ((orbit G).iseqv.symm ((whole y h₂ x).mp hp.symm))

/-- Without a binding cap, Boolean observations give exactly the reviewed
    agreement relation for invariant observations with arbitrary targets. -/
theorem full_budget_iff (x y : X) :
    (∀ q, Allowed G (Fintype.card X) q → q x = q y) ↔
      AgreeInvariant G x y := by
  constructor
  · intro agree
    apply (VisibleLabels.invariant_iff G x y).mpr
    by_contra h
    obtain ⟨q, hq, hne⟩ := indicator G (x := x) (y := y) h (card_le_univ _)
    exact hne (agree q hq)
  · exact fun h q hq => h Bool q hq.1

#print axioms orbit_lower_bound
#print axioms separation_iff
#print axioms fibers_iff
#print axioms full_budget_iff

end ObservationSupport
