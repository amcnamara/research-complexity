import UnitClauseCount

/- A necessary condition for a single common list on a set of sign words.
   Named coordinates and agreement are those of the published unit-clause control. -/
namespace CommonEntry

open Finset UnitClauseCount

variable {n r : ℕ}

/-- Positions on which the words do not all agree. -/
def varying (F : Finset (Word n)) : Finset (Fin n) :=
  univ.filter fun i => ∃ x ∈ F, ∃ y ∈ F, x i ≠ y i

theorem variation_bound {F : Finset (Word n)} (hne : F.Nonempty)
    {l : List (Entry n)} (hlen : l.length ≤ 1)
    (hu : ∀ p ∈ l, unset p ≤ r)
    (hc : ∀ x ∈ F, ∃ p ∈ l, Agrees p x) :
    (varying F).card ≤ r := by
  obtain ⟨x₀, hx₀⟩ := hne
  cases l with
  | nil =>
    have h := hc x₀ hx₀
    simp at h
  | cons p tail =>
    have ht : tail = [] := by simpa using hlen
    subst tail
    have hp (x) (hx : x ∈ F) : Agrees p x := by simpa using hc x hx
    have hs : varying F ⊆ univ.filter (fun i => p i = none) := by
      intro i hi
      obtain ⟨_, x, hx, y, hy, hxy⟩ := mem_filter.mp hi
      refine mem_filter.mpr ⟨mem_univ i, ?_⟩
      by_contra fixed
      have a := (hp x hx i).resolve_left fixed
      have b := (hp y hy i).resolve_left fixed
      exact hxy (Option.some.inj (a.trans b.symm))
    exact (card_le_card hs).trans (hu p (by simp))

/-- The four even-parity words. -/
def evenSigns : Finset (Word 3) :=
  {![false, false, false], ![false, true, true],
   ![true, false, true], ![true, true, false]}

def oddSigns : Finset (Word 3) :=
  {![true, true, true], ![true, false, false],
   ![false, true, false], ![false, false, true]}

def distance (x y : Word n) : ℕ :=
  (univ.filter fun i => x i ≠ y i).card

set_option maxRecDepth 4096 in
/-- Four signs sharing a fixed first coordinate pass the variation test. -/
theorem face_control :
    let F : Finset (Word 3) := univ.filter fun x => x 0 = false
    F.card = 2 ^ 2 ∧ (∀ x ∈ F, ∀ y ∈ F, distance x y ≤ 2) ∧
      (varying F).card = 2 := by
  decide

set_option maxRecDepth 4096 in
theorem parity_control :
    evenSigns ∪ oddSigns = univ ∧ Disjoint evenSigns oddSigns ∧
    (∀ F ∈ [evenSigns, oddSigns], F.card = 2 ^ 2 ∧
      (∀ x ∈ F, ∀ y ∈ F, distance x y ≤ 2) ∧ (varying F).card = 3) := by
  decide

/-- Even one of the two fibers forces failure. Only literal equality
    of final lists on that fiber is assumed. -/
theorem failure_on_even {L : Table 3} {l : List (Entry 3)}
    (same : ∀ x ∈ evenSigns, L x = l)
    (hlen : l.length ≤ 1) (hu : ∀ p ∈ l, unset p ≤ 2) :
    ¬ Success L := by
  intro hs
  have hc (x) (hx : x ∈ evenSigns) : ∃ p ∈ l, Agrees p x := by
    rw [← same x hx]
    exact hs x
  have bound := variation_bound (F := evenSigns) (by decide) hlen hu hc
  have three := (parity_control.2.2 evenSigns (by simp)).2.2
  rw [three] at bound
  exact (by decide : ¬ (3 ≤ 2)) bound

#print axioms variation_bound
#print axioms face_control
#print axioms parity_control
#print axioms failure_on_even

end CommonEntry
