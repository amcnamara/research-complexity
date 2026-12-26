import Std

/- Positive tests on adjacent graphic nullities and scalar decoding.
   Predicates model individual wires at one input. The graph and gate
   constructions supplying the hypotheses are separate. -/
namespace NullityCheck

/-- The deletion test is required only when the reduced rank equals a.
    At that rank it must test the ORIGINAL feasibility predicate. -/
def substitute (a r : Nat) (test : Prop) : Prop :=
  a + 1 ≤ r ∨ (a ≤ r ∧ test)

def window (a t : Nat) (p : Prop) : Prop :=
  a + 2 ≤ t ∨ (a ≤ t ∧ p)

theorem adjacent {I : Type} {a t : Nat} (p : Prop) (cyclic : I → Prop)
    (r : I → Nat) (test : I → Prop) (run : (I → Prop) → Prop)
    (cycle : ∀ i, cyclic i ↔ r i < t)
    (exact : ∀ i, r i = a → (test i ↔ p))
    (positive : ∀ u v, (∀ i, u i → v i) → run u → run v)
    (correct : run (fun i => ¬ cyclic i) ↔ p) :
    window a t (run (fun i => substitute a (r i) (test i))) ↔ window a t p := by
  by_cases above : a + 2 ≤ t
  · simp [window, above]
  by_cases below : a ≤ t
  · simp only [window, above, below, false_or, true_and]
    constructor
    · intro accepted
      apply Classical.byContradiction
      intro no
      apply no
      apply correct.mp
      refine positive _ _ ?_ accepted
      intro i hi onCycle
      have h := (cycle i).mp onCycle
      rcases hi with h' | ⟨h', ti⟩
      · omega
      · exact no ((exact i (by omega)).mp ti)
    · intro yes
      refine positive _ _ ?_ (correct.mpr yes)
      intro i absent
      have h : ¬ r i < t := mt (cycle i).mpr absent
      by_cases eq : r i = a
      · exact Or.inr ⟨by omega, (exact i eq).mpr yes⟩
      · exact Or.inl (by omega)
  · simp [window, above, below]

/-- A rank boundary uses the feasible *negative* query at one level.
    The zeroth boundary is always active. -/
def boundary (t : Nat) (p f : Prop) (j : Nat) : Prop :=
  j = 0 ∨ 2 * j + 1 ≤ t ∨ (2 * j ≤ t ∧ p ∧ ¬ f)

/-- A single-level positive query is masked by a two-level PM test. -/
def accept (t : Nat) (p f : Prop) (j : Nat) : Prop :=
  window (2*j+1) t p ∧ (2*j+2 ≤ t ∨ (2*j+1 ≤ t ∧ p ∧ f))

theorem boundary_nested (t : Nat) (p f : Prop) {i j : Nat} (ij : i < j)
    (h : boundary t p f j) : boundary t p f i := by
  right
  left
  rcases h with h | h | ⟨h, _⟩ <;> omega

theorem block {t j : Nat} {p f : Prop} (zero : t = 0 → ¬ f)
    (lo : boundary t p f j) (hi : ¬ boundary t p f (j+1)) :
    accept t p f j ↔ p ∧ f := by
  have top : t < 2*j+3 := by
    apply Classical.byContradiction
    intro h
    exact hi (Or.inr (Or.inl (by omega)))
  constructor
  · rintro ⟨left, right⟩
    rcases left with ht | ⟨_, hp⟩
    · omega
    refine ⟨hp, ?_⟩
    rcases right with h | ⟨_, _, hf⟩
    · apply Classical.byContradiction
      intro hf
      exact hi (Or.inr (Or.inr ⟨by omega, hp, hf⟩))
    · exact hf
  · rintro ⟨hp, hf⟩
    have h : 2*j+1 ≤ t := by
      rcases lo with eq | h | ⟨_, _, hn⟩
      · have ht : t ≠ 0 := fun e => zero e hf
        omega
      · exact h
      · exact (hn hf).elim
    exact ⟨Or.inr ⟨h, hp⟩, Or.inr ⟨h, hp, hf⟩⟩

theorem bracket (b : Nat → Prop) (k : Nat) (start : b 0) (stop : ¬ b k) :
    ∃ j < k, b j ∧ ¬ b (j+1) := by
  induction k with
  | zero => exact (stop start).elim
  | succ k ih =>
    by_cases h : b k
    · exact ⟨k, Nat.lt_succ_self _, h, stop⟩
    · obtain ⟨j, hlt, hb⟩ := ih h
      exact ⟨j, by omega, hb⟩

/-- K = ceil(T/2) blocks suffice, even when the zero word itself
    accepts on some address. Only feasibility at a query value of
    zero at the very top could spoil the last boundary. -/
theorem scalar {t T : Nat} {p f base : Prop} (pos : 0 < T) (le : t ≤ T)
    (zero : t = 0 → ¬ f) (full : t = T → p → f)
    (base_le : base → f) (off : ¬ p → f → base) :
    (base ∨ ∃ j < (T+1)/2,
      boundary t p f j ∧ ¬ boundary t p f (j+1) ∧ accept t p f j) ↔ f := by
  have stop : ¬ boundary t p f ((T+1)/2) := by
    rintro (h | h | ⟨h, hp, hf⟩)
    · omega
    · omega
    · exact hf (full (by omega) hp)
  constructor
  · rintro (hb | ⟨_, _, lo, hi, yes⟩)
    · exact base_le hb
    · exact ((block zero lo hi).mp yes).2
  · intro hf
    by_cases hp : p
    · obtain ⟨j, hj, lo, hi⟩ :=
        bracket (boundary t p f) _ (Or.inl rfl) stop
      exact Or.inr ⟨j, hj, lo, hi, (block zero lo hi).mpr ⟨hp, hf⟩⟩
    · exact Or.inl (off hp hf)

#print axioms adjacent
#print axioms boundary_nested
#print axioms block
#print axioms scalar
end NullityCheck
