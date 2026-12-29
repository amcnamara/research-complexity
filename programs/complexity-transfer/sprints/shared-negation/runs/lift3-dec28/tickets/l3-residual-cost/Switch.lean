import Mathlib.Data.Nat.Basic

/-! Local response semantics and the necessary change of diagnostic
    state in a one-call completion. -/
namespace Switch

/-- A locked endpoint enforces the old permission predicate. An unlocked
endpoint can absorb a unit. -/
theorem global (works loose : Prop) :
    (∃ u d : Prop, (u ↔ ¬ d) ∧ (u → works) ∧ (d → loose)) ↔
      works ∨ loose := by
  classical
  constructor
  · rintro ⟨u, d, au, hu, hd⟩
    by_cases hb : d
    · exact Or.inr (hd hb)
    · exact Or.inl (hu (au.mpr hb))
  · rintro (hw | hl)
    · exact ⟨True, False, by simp, fun _ => hw, False.elim⟩
    · exact ⟨False, True, by simp, False.elim, fun _ => hl⟩

/-- An activation carried along a finite path with one forced zero
is zero everywhere. The step hypotheses encode the local equalities. -/
theorem path (x : ℕ → Bool) (n t : ℕ)
    (step : ∀ i, i < n → x i = x (i+1))
    (bound : t ≤ n) (hole : x t = false) : x 0 = false := by
  induction t with
  | zero => exact hole
  | succ t ih =>
    apply ih (by omega)
    exact (step t bound).trans hole

/-- A dummy invocation exposes two observable bits. Use the residual if
pick is true. The actual answer must coincide with the dummy readout when
the chosen reply already equals its dummy value. -/
def compatible (pick readout leftOK rightOK : Bool) : Prop :=
  let allOK := leftOK && rightOK
  let residual := leftOK && !allOK
  ((pick = true ∧ residual = false) ∨ (pick = false ∧ allOK = false)) →
     readout = leftOK

/-- Given the two observed bits at full success, failure of one of the
two kinds of block always rules out keeping both bits. -/
theorem forced (pick readout : Bool) (top : compatible pick readout true true) :
    ¬ compatible pick readout (!readout) readout := by
  revert top
  cases pick <;> cases readout <;> simp [compatible]

/-- The adverse block is chosen once at the current positive completion.
If the circuit remained at its top code on every positive, comparison
with this code would decide that block. -/
theorem nextDrop {X : Type} (pos : X → Prop) (code : X → ℕ) (cap : ℕ)
    (upper : ∀ x, code x ≤ cap)
    (miss : ∀ x, ¬ pos x → code x ≠ cap)
    (hard : ¬ ∀ x, pos x ↔ cap ≤ code x) :
    ∃ x, pos x ∧ code x < cap := by
  by_contra no
  apply hard
  intro x
  constructor
  · intro yes
    by_contra bad
    exact no ⟨x, yes, by omega⟩
  · intro ge
    by_contra bad
    exact miss x bad (Nat.le_antisymm (upper x) ge)

/-- Count the simultaneous positive completions after successive drops. -/
theorem count (codes : ℕ → ℕ) (m limit : ℕ) (start : codes 0 < limit)
    (drop : ∀ i, i < m → codes (i+1) < codes i) : m+1 ≤ limit := by
  have h : ∀ i, i ≤ m → codes i + i ≤ codes 0 := by
    intro i
    induction i with
    | zero => simp
    | succ i ih =>
      intro b
      have := ih (by omega)
      have d := drop i b
      omega
  have := h m (by omega)
  omega

#print axioms global
#print axioms path
#print axioms forced
#print axioms nextDrop
#print axioms count
end Switch
