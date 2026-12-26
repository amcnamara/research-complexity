import Std

/-!
Pointwise interface for live failures, exposed names, and the answer.
Gate implementations and graph restrictions are separate arguments.
-/
namespace LiveCuts

def oddCut (r i : Nat) (z : Prop) : Prop := i < r ∨ (i = r ∧ z)
def layer (w j : Nat) (value : Prop) : Prop := j < w ∨ (j ≤ w ∧ value)

/-- The local gate needs the source only at equality. -/
theorem readout {ι : Type} (weight : ι → Nat) (w : Nat) (f : Prop)
    (name value : ι → Prop)
    (source : ∀ j, w = weight j → (value j ↔ f))
    (no : ¬f → ∀ j, name j → w ≤ weight j)
    (yes : f → ∃ j, name j ∧ weight j ≤ w) :
    f ↔ ∃ j, name j ∧ layer w (weight j) (value j) := by
  constructor
  · intro h
    obtain ⟨j, nj, le⟩ := yes h
    refine ⟨j, nj, ?_⟩
    by_cases eq : w = weight j
    · exact .inr ⟨le, (source j eq).mpr h⟩
    · exact .inl (by omega)
  · rintro ⟨j, nj, hit⟩
    by_cases h : f
    · exact h
    have ub := no h j nj
    rcases hit with lower | ⟨lower, good⟩
    · omega
    · exact (source j (Nat.le_antisymm ub lower)).mp good

/-- The very same rank works for each answer cut. -/
theorem lift_readout {ι : Type} (r i : Nat) (f : Prop) (name localGate : ι → Prop)
    (exactAt : i = r → (f ↔ ∃ j, name j ∧ localGate j)) :
    oddCut r i f ↔ i < r ∨ ∃ j, oddCut r i (name j) ∧ localGate j := by
  constructor
  · rintro (lt | ⟨eq, h⟩)
    · exact .inl lt
    · obtain ⟨j, nj, gj⟩ := (exactAt eq).mp h
      exact .inr ⟨j, .inr ⟨eq, nj⟩, gj⟩
  · rintro (lt | ⟨j, hit, gj⟩)
    · exact .inl lt
    rcases hit with lt | ⟨eq, nj⟩
    · exact .inl lt
    · exact .inr ⟨eq, (exactAt eq).mpr ⟨j, nj, gj⟩⟩

/-- Even an arbitrary value after the first hit is harmless. -/
theorem prefix_failure (first d : Nat) (fail : Nat → Prop)
    (live : ∀ i, i ≤ first → (fail i ↔ i < first)) :
    (∀ i, i ≤ d → fail i) ↔ d < first := by
  constructor
  · intro all
    by_cases le : first ≤ d
    · have := (live first (Nat.le_refl _)).mp (all first le)
      omega
    · omega
  · intro lt i le
    exact (live i (by omega)).mpr (by omega)

/-- All reachable weights are either J or deeper. No contiguity is needed. -/
theorem pivot (depth : Nat → Nat) (feasible : Nat → Prop) (J e : Nat)
    (least : ∀ j, feasible j → e ≤ depth j)
    (attained : ∃ j, feasible j ∧ depth j = e)
    (gap : ∀ j, feasible j → j = J ∨ depth J < depth j) :
    depth J ≤ e ∧ (depth J < e ↔ ¬feasible J) := by
  obtain ⟨j, hj, eq⟩ := attained
  rcases gap j hj with same | lt
  · subst j
    exact ⟨by omega, fun h => by omega, fun h => (h hj).elim⟩
  · exact ⟨by omega, fun _ h => by have := least J h; omega, fun _ => by omega⟩

/-- The two premises are the locked and released cases of the large join.
The failure bit is read at the first depth, even if a higher weight wins. -/
theorem join_prefix (depth : Nat → Nat) (feasible : Nat → Prop) (J e : Nat)
    (least : ∀ j, feasible j → e ≤ depth j)
    (attained : ∃ j, feasible j ∧ depth j = e)
    (clique : Prop)
    (locked : clique → ∀ j, feasible j → depth J < depth j)
    (released : ¬clique → feasible J) :
    depth J < e ↔ clique := by
  obtain ⟨j, hj, eq⟩ := attained
  constructor
  · intro lt
    by_cases h : clique
    · exact h
    have := least J (released h)
    omega
  · intro h
    have := locked h j hj
    omega

/-- If a transcript statistic has room for at most K values, a rejecting
extension raising it for each fresh copy needs K at least one plus the count. -/
theorem charge {X : Type} (r : X → Nat) (ok : Nat → X → Prop) (a K : Nat)
    (bounded : ∀ x, r x < K)
    (start : ∃ x, ok 0 x)
    (rise : ∀ i, i < a → ∀ x, ok i x → ∃ y, ok (i + 1) y ∧ r x < r y) :
    a + 1 ≤ K := by
  have reach : ∀ i, i ≤ a → ∃ x, ok i x ∧ i ≤ r x := by
    intro i
    induction i with
    | zero =>
      intro _
      obtain ⟨x, hx⟩ := start
      exact ⟨x, hx, Nat.zero_le _⟩
    | succ i ih =>
      intro le
      obtain ⟨x, hx, lo⟩ := ih (by omega)
      obtain ⟨y, hy, lt⟩ := rise i le x hx
      exact ⟨y, hy, by omega⟩
  obtain ⟨x, _, lo⟩ := reach a (Nat.le_refl _)
  have := bounded x
  omega

#print axioms readout
#print axioms lift_readout
#print axioms prefix_failure
#print axioms pivot
#print axioms join_prefix
#print axioms charge

end LiveCuts
