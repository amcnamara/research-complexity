import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Ring

namespace LiveMixing

open Finset

/-- On a set of coordinates outside the exposed supports, at least r
edges have a marked pivot. Some candidate therefore has many new pivots.
Indices excluded by the marking convention have an empty pivot set. -/
theorem many {J I : Type} [Fintype I] [Nonempty I]
    (piv : I → Finset J) (edges : Finset J) (r : ℕ)
    (mass : r ≤ edges.card)
    (covered : ∀ j ∈ edges, ∃ i, j ∈ piv i) :
    ∃ i, r ≤ Fintype.card I * (piv i).card := by
  classical
  obtain ⟨i, _, biggest⟩ := exists_max_image univ (fun i => (piv i).card) univ_nonempty
  have sub : edges ⊆ univ.biUnion piv := by
    intro j hj
    obtain ⟨i, hi⟩ := covered j hj
    exact mem_biUnion.mpr ⟨i, mem_univ i, hi⟩
  refine ⟨i, ?_⟩
  calc
    r ≤ edges.card := mass
    _ ≤ (univ.biUnion piv).card := card_le_card sub
    _ ≤ ∑ j, (piv j).card := card_biUnion_le
    _ ≤ ∑ _j : I, (piv i).card := sum_le_sum biggest
    _ = _ := by simp

/-- E w l is the event surviving the heavy pivot tests in list l, prepended
one at a time. The one-step estimate is a count relative to that exact
earlier event. The set bad need not be measurable from those earlier bits. -/
theorem repeated {X I W : Type} [Fintype I] [Fintype W]
    (E : W → List I → Finset X) (bad : Finset X) (word : X → W)
    (t R B N : ℕ)
    (start : ∀ x ∈ bad, x ∈ E (word x) [])
    (size : ∀ w, (E w []).card ≤ N)
    (step : ∀ w l, l.length < t → ∀ i,
      R * (E w (i :: l)).card ≤ B * (E w l).card)
    (next : ∀ x ∈ bad, ∀ l, l.length < t → x ∈ E (word x) l →
      ∃ i, x ∈ E (word x) (i :: l)) :
    R ^ t * bad.card ≤ Fintype.card W * ((Fintype.card I * B) ^ t * N) := by
  classical
  have grow (w : W) (l : List I) (s : Finset X) (h : ∀ x ∈ s, x ∈ bad ∧ word x = w)
      (sub : s ⊆ E w l) (q : ℕ) (room : q + l.length ≤ t) :
      R ^ q * s.card ≤ (Fintype.card I * B) ^ q * (E w l).card := by
    induction q generalizing l s with
    | zero => simpa using card_le_card sub
    | succ q ih =>
      let F (i : I) := s ∩ E w (i :: l)
      have lt : l.length < t := by omega
      have union : s ⊆ univ.biUnion F := by
        intro x hx
        obtain ⟨ok, same⟩ := h x hx
        have extend := next x ok l lt
        rw [same] at extend
        obtain ⟨i, hy⟩ := extend (sub hx)
        exact mem_biUnion.mpr ⟨i, mem_univ i, mem_inter.mpr ⟨hx, hy⟩⟩
      have each (i : I) :
          R ^ (q+1) * (F i).card ≤ (Fintype.card I * B) ^ q * (B * (E w l).card) := by
        have small : ∀ x ∈ F i, x ∈ bad ∧ word x = w :=
          fun x hx => h x (mem_inter.mp hx).1
        have recur := ih (i :: l) (F i) small (inter_subset_right)
          (by simp only [List.length_cons]; omega)
        calc
          _ = R * (R ^ q * (F i).card) := by ring
          _ ≤ R * ((Fintype.card I * B) ^ q * (E w (i :: l)).card) :=
            Nat.mul_le_mul_left R recur
          _ = (Fintype.card I * B) ^ q * (R * (E w (i :: l)).card) := by ring
          _ ≤ _ := Nat.mul_le_mul_left _ (step w l lt i)
      calc
        _ ≤ R ^ (q+1) * (∑ i, (F i).card) :=
          Nat.mul_le_mul_left _ ((card_le_card union).trans card_biUnion_le)
        _ = ∑ i, R ^ (q+1) * (F i).card := mul_sum _ _ _
        _ ≤ ∑ _i : I, (Fintype.card I * B) ^ q * (B * (E w l).card) :=
          sum_le_sum fun i _ => each i
        _ = _ := by simp; ring
  let S (w : W) := bad.filter (fun x => word x = w)
  have union : bad ⊆ univ.biUnion S := by
    intro x hx
    exact mem_biUnion.mpr ⟨word x, mem_univ _, mem_filter.mpr ⟨hx, rfl⟩⟩
  have part (w : W) : R ^ t * (S w).card ≤ (Fintype.card I * B) ^ t * N := by
    have h : ∀ x ∈ S w, x ∈ bad ∧ word x = w := fun _ hx => mem_filter.mp hx
    have sub : S w ⊆ E w [] := by
      intro x hx
      obtain ⟨ok, he⟩ := h x hx
      rw [← he]
      exact start x ok
    exact (grow w [] (S w) h sub t (by simp)).trans (Nat.mul_le_mul_left _ (size w))
  calc
    _ ≤ R ^ t * ∑ w, (S w).card :=
      Nat.mul_le_mul_left _ ((card_le_card union).trans card_biUnion_le)
    _ = ∑ w, R ^ t * (S w).card := mul_sum _ _ _
    _ ≤ ∑ _w : W, (Fintype.card I * B) ^ t * N := sum_le_sum fun w _ => part w
    _ = _ := by simp

/-- Any clamped change within the switch interval is a pivot of the switch,
even if the two endpoints of the interval first differed elsewhere. -/
theorem refineEdge {X V : Type} [Preorder X] [PartialOrder V]
    (f : X → V) (mono : Monotone f) {a x y b : X}
    (ax : a ≤ x) (xy : x ≤ y) (yb : y ≤ b) (change : f x ≠ f y) : f a ≠ f b := by
  intro eq
  apply change
  exact le_antisymm (mono xy) ((mono yb).trans (eq.symm.le.trans (mono ax)))

#print axioms many
#print axioms repeated
#print axioms refineEdge

end LiveMixing
