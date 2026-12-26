import Mathlib.Data.Set.Basic

/-!
A marker string rules out both opposite markers and data outside its chosen
negative. Acceptance means hitting every such set and seeing selector one.
The marker and data sets exclude the selector, tracked by a separate bit.
-/
namespace Sandwich.Cover

variable {I Z J : Type}

def hits (s f : Set I) : Prop := ∃ i ∈ s, i ∈ f

def clears (F : Z → Set I) (s : Set I) : Prop := ∀ z, hits s (F z)

def uniqueMiss (F : Z → Set I) (c : Set I) : Prop :=
  ∀ z w, ¬hits c (F z) → ¬hits c (F w) → z = w

/-- The other invocation supplies at least one bit of every marker pair. -/
theorem uniqueOfComplete (mark : J → Bool → I) (F : (J → Bool) → Set I)
    (opp : ∀ z i, mark i (!(z i)) ∈ F z)
    (c : Set I) (full : ∀ i, ∃ b, mark i b ∈ c) : uniqueMiss F c := by
  intro z w hz hw
  have forced (v : J → Bool) (miss : ¬hits c (F v)) (i : J) (b : Bool)
      (seen : mark i b ∈ c) : v i = b := by
    by_contra ne
    have eq : b = !(v i) := by cases h : v i <;> cases b <;> simp_all
    exact miss ⟨mark i b, seen, eq.symm ▸ opp v i⟩
  funext i
  obtain ⟨b, seen⟩ := full i
  exact (forced z hz i b seen).trans (forced w hw i b seen).symm

def row (s : Set I) : Option I → Prop
  | none => True
  | some i => i ∈ s

def column (F : Z → Set I) (c : Set I) : Option I → Prop
  | none => clears F c
  | some i => ¬clears F c ∧ ∀ z, ¬hits c (F z) → i ∈ F z

theorem factors (F : Z → Set I) (s c : Set I) (hu : uniqueMiss F c) :
    clears F (s ∪ c) ↔ ∃ t, row s t ∧ column F c t := by
  classical
  constructor
  · intro ok
    by_cases hc : clears F c
    · exact ⟨none, trivial, hc⟩
    obtain ⟨z, hz⟩ := not_forall.mp hc
    obtain ⟨i, inside | outside, hi⟩ := ok z
    · refine ⟨some i, inside, hc, fun w hw => ?_⟩
      exact hu z w hz hw ▸ hi
    · exact (hz ⟨i, outside, hi⟩).elim
  · rintro ⟨_ | i, hr, hc⟩ z
    · obtain ⟨j, hj, hit⟩ := (show clears F c from hc) z
      exact ⟨j, Or.inr hj, hit⟩
    · by_cases h : hits c (F z)
      · obtain ⟨j, hj, hit⟩ := h
        exact ⟨j, Or.inr hj, hit⟩
      · exact ⟨i, Or.inl hr, hc.2 z h⟩

/-- Each choice of a Boolean and one optional label gives a rectangle.
The selector can occur inside, outside or on both sides. -/
theorem selectorCover (F : Z → Set I) (s c : Set I) (hu : uniqueMiss F c)
    (us uc : Prop) :
    ((us ∨ uc) ∧ clears F (s ∪ c)) ↔
      ∃ (b : Bool) (t : Option I),
        ((b = true → us) ∧ row s t) ∧ ((b = false → uc) ∧ column F c t) := by
  rw [factors F s c hu]
  constructor
  · rintro ⟨hs | hc, t, hr, hcol⟩
    · exact ⟨true, t, ⟨fun _ => hs, hr⟩, ⟨by simp, hcol⟩⟩
    · exact ⟨false, t, ⟨by simp, hr⟩, ⟨fun _ => hc, hcol⟩⟩
  · rintro ⟨b, t, ⟨hs, hr⟩, ⟨hc, hcol⟩⟩
    refine ⟨?_, t, hr, hcol⟩
    cases b
    · exact Or.inr (hc rfl)
    · exact Or.inl (hs rfl)

/-- Once the first proof c is fixed, any one present label can be supplied
by the second proof. If no forbidden set is hit yet for a unique index,
one such label suffices. The selector is already supplied by c. -/
theorem secondProof (F : Z → Set I) (x c : Set I) (hc : c ⊆ x)
    (hu : uniqueMiss F c) (enabled : Set I → Prop) (first : enabled c)
    (available : ∀ i ∈ x, ∃ s, enabled s ∧ s ⊆ x ∧ i ∈ s) :
    clears F x ↔ ∃ s, enabled s ∧ s ⊆ x ∧ clears F (s ∪ c) := by
  constructor
  · intro good
    have ok : clears F (x ∪ c) := by
      intro z
      obtain ⟨i, hx, hi⟩ := good z
      exact ⟨i, Or.inl hx, hi⟩
    obtain ⟨_ | i, hr, hcol⟩ := (factors F x c hu).mp ok
    · exact ⟨c, first, hc, (factors F c c hu).mpr ⟨none, trivial, hcol⟩⟩
    · obtain ⟨s, he, hs, hi⟩ := available i hr
      exact ⟨s, he, hs, (factors F s c hu).mpr ⟨some i, hi, hcol⟩⟩
  · rintro ⟨s, _, hs, good⟩ z
    obtain ⟨i, hi, hit⟩ := good z
    exact ⟨i, hi.elim (fun h => hs h) (fun h => hc h), hit⟩

#print axioms secondProof
#print axioms uniqueOfComplete
#print axioms factors
#print axioms selectorCover

end Sandwich.Cover
