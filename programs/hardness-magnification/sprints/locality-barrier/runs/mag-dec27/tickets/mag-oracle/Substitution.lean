import Std

/-!
An observation is a Boolean function on an arbitrary domain, which can already
encode a promise or the reachable states of a previous part of a circuit.
The local step admits any number of new signals from one list of old pins.
No gate-evaluation algorithm or particular circuit basis is required.
-/

namespace ObservationCost
variable {X : Type}

abbrev Bit (X : Type) := X → Bool
abbrev State (X : Type) := Bit X → Prop

def Available (S : State X) (L : List (Bit X)) : Prop :=
  ∀ g ∈ L, S g

/-- Equal observations imply equal answers. The decoder is unrestricted. -/
def Determines (L : List (Bit X)) (f : Bit X) : Prop :=
  ∀ x y : X, (∀ g ∈ L, g x = g y) → f x = f y

/-- Every test of available observations has height at most length plus k. -/
def Bound (v : Bit X → Nat) (S : State X) (k : Nat) : Prop :=
  ∀ (L : List (Bit X)) (f : Bit X), Available S L → Determines L f →
    v f ≤ L.length + k

/-- Any test in T can be determined in S with at most r more observations. -/
def Transfer (S T : State X) (r : Nat) : Prop :=
  ∀ (L : List (Bit X)) (f : Bit X), Available T L → Determines L f →
    ∃ R : List (Bit X), Available S R ∧ Determines R f ∧ R.length ≤ L.length + r

theorem Transfer.lift {S T : State X} {r : Nat} (h : Transfer S T r)
    {v : Bit X → Nat} {k : Nat} (hv : Bound v S k) : Bound v T (k + r) := by
  intro L f hl hf
  obtain ⟨R, hr, hrf, len⟩ := h L f hl hf
  have := hv R f hr hrf
  omega

/-- The converse uses just one height, concentrated on the test at issue. -/
theorem transfer_iff (S T : State X) (r : Nat) :
    Transfer S T r ↔ ∀ (v : Bit X → Nat) (k : Nat), Bound v S k → Bound v T (k + r) := by
  classical
  constructor
  · exact fun h _ _ hv => h.lift hv
  intro all L f hl hf
  apply Classical.byContradiction
  intro bad
  let v : Bit X → Nat := fun g => if g = f then L.length + r + 1 else 0
  have h : Bound v S 0 := by
    intro R g hg hrg
    by_cases eq : g = f
    · subst g
      have hlen : ¬R.length ≤ L.length + r := fun le => bad ⟨R, hg, hrg, le⟩
      simp only [v, if_pos rfl]
      omega
    · simp [v, eq]
  have contra := all v 0 h L f hl hf
  simp only [v, if_pos rfl] at contra
  omega

/-- Charge one common pin list once. Repetitions, arbitrary fan-out, deletion,
    and simultaneous correlated outputs are all permitted. -/
theorem batch {S T : State X} (pins : List (Bit X)) (hp : Available S pins)
    (step : ∀ g, T g → S g ∨ Determines pins g) :
    Transfer S T (pins.length - 1) := by
  classical
  intro L f hl hf
  by_cases same : Available S L
  · exact ⟨L, same, hf, Nat.le_add_right _ _⟩
  let kept := L.filter (fun g => decide (S g))
  have mem (g : Bit X) : g ∈ kept ↔ g ∈ L ∧ S g := by simp [kept]
  have shorter : kept.length < L.length := by
    apply List.length_filter_lt_length_iff_exists.mpr
    apply Classical.byContradiction
    intro no
    apply same
    intro g hg
    apply Classical.byContradiction
    intro h
    exact no ⟨g, hg, by simp [h]⟩
  refine ⟨kept ++ pins, ?_, ?_, ?_⟩
  · intro g hg
    rcases List.mem_append.mp hg with hk | ha
    · exact ((mem g).mp hk).2
    · exact hp g ha
  · intro x y hxy
    apply hf x y
    intro g hg
    rcases step g (hl g hg) with old | localBit
    · exact hxy g (List.mem_append_left _ ((mem g).mpr ⟨hg, old⟩))
    · exact localBit x y (fun a ha => hxy a (List.mem_append_right _ ha))
  · rw [List.length_append]
    omega

theorem Transfer.trans {R S T : State X} {a b : Nat}
    (first : Transfer R S a) (second : Transfer S T b) : Transfer R T (a + b) := by
  intro L f hl hf
  obtain ⟨M, hm, hmf, n⟩ := second L f hl hf
  obtain ⟨P, hp, hpf, m⟩ := first M f hm hmf
  exact ⟨P, hp, hpf, by omega⟩

/-- No such increase exceeds the cost of substituting the entire raw input,
    even if the state T includes arbitrary auxiliary functions. -/
theorem all_states {S : State X} (raw : List (Bit X)) (hr : Available S raw)
    (sep : ∀ x y : X, (∀ g ∈ raw, g x = g y) → x = y) (T : State X) :
    Transfer S T (raw.length - 1) := by
  apply batch raw hr
  intro g _
  exact Or.inr (fun x y h => congrArg g (sep x y h))

#print axioms transfer_iff
#print axioms batch
#print axioms Transfer.trans
#print axioms all_states
end ObservationCost
