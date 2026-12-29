import Std

/-! Binary weights on a graph with vertices named by natural numbers.
The edge list may even have repeated edges and loops. -/
namespace LocalLoops

abbrev Edges := List (Nat × Nat)

def independent (e : Edges) (u : List Nat) : Prop :=
  ∀ a ∈ e, a.1 ∈ u → a.2 ∈ u → False

def penalty (e : Edges) (u : List Nat) : Nat :=
  (e.filter fun a => decide (a.1 ∈ u ∧ a.2 ∈ u)).length

theorem zeroPenalty (e : Edges) (u : List Nat) :
    penalty e u = 0 ↔ independent e u := by
  simp [penalty, independent, List.filter_eq_nil_iff]

/-- Starting with any distinct list of selected, weighted vertices,
find an independent sublist as a set, losing at most the number
of edges induced on the original (possibly larger) support. -/
theorem repair (e : Edges) (u w : List Nat) (distinct : w.Nodup) (sub : w ⊆ u) :
    ∃ i : List Nat, i.Nodup ∧ i ⊆ w ∧ independent e i ∧
      w.length ≤ i.length + penalty e u := by
  induction e with
  | nil => exact ⟨w, distinct, List.Subset.refl _, by simp [independent], by simp [penalty]⟩
  | cons a e ih =>
    obtain ⟨i, nd, iw, good, score⟩ := ih
    by_cases h : a.1 ∈ i ∧ a.2 ∈ i
    · have hu : a.1 ∈ u ∧ a.2 ∈ u := ⟨sub (iw h.1), sub (iw h.2)⟩
      have loss : (i.erase a.1).length = i.length - 1 := List.length_erase_of_mem h.1
      have cost : penalty (a :: e) u = penalty e u + 1 := by
        simp [penalty, List.filter_cons, hu]
      have part : i.erase a.1 ⊆ i := List.erase_subset
      refine ⟨i.erase a.1, nd.erase _, fun _ h' => iw (part h'), ?_, ?_⟩
      · intro b hb h₁ h₂
        rcases List.mem_cons.mp hb with rfl | he
        · exact nd.not_mem_erase h₁
        · exact good _ he (part h₁) (part h₂)
      · omega
    · have cost : penalty e u ≤ penalty (a :: e) u := by
        unfold penalty
        rw [List.filter_cons]
        split <;> simp
      refine ⟨i, nd, iw, ?_, by omega⟩
      intro b hb h₁ h₂
      rcases List.mem_cons.mp hb with rfl | he
      · exact h ⟨h₁, h₂⟩
      · exact good _ he h₁ h₂

/-- The feasible vertex domain is a list. Any common bound on weighted
independent sets bounds the signed score on every response, and conversely. -/
theorem sameBounds (e : Edges) (v : List Nat) (weight : Nat → Bool) (b : Nat) :
    (∀ i : List Nat, i.Nodup → i ⊆ v → independent e i →
      (i.filter weight).length ≤ b) ↔
    (∀ u : List Nat, u.Nodup → u ⊆ v →
      (u.filter weight).length ≤ b + penalty e u) := by
  constructor
  · intro bound u nd sub
    have hu : u.filter weight ⊆ u := fun _ h => (List.mem_filter.mp h).1
    obtain ⟨i, hi, iw, good, score⟩ :=
      repair e u (u.filter weight) (nd.filter _) hu
    have allWeighted : i.filter weight = i := by
      apply List.filter_eq_self.mpr
      exact fun _ h => (List.mem_filter.mp (iw h)).2
    have le := bound i hi (fun _ h => sub (hu (iw h))) good
    rw [allWeighted] at le
    omega
  · intro bound i nd sub good
    have le := bound i nd sub
    rwa [(zeroPenalty e i).mpr good, Nat.add_zero] at le

#print axioms zeroPenalty
#print axioms repair
#print axioms sameBounds
end LocalLoops
