import Mathlib.Data.Fintype.Basic

namespace Distributed

variable {I F K : Type} [Fintype I] [DecidableEq I]

/-- The AND of an array of masked clauses. -/
def pool (s x : I → Bool) : Bool := decide (∀ i, s i = true ∨ x i = true)

def switches (j : I) (i : I) : Bool := decide (i ≠ j)

/-- The selector gates use the bits directly. This formula describes
the restriction assigning a single low selector. -/
theorem select (j : I) (x : I → Bool) :
    pool (switches j) x = x j := by
  have iff : (∀ i, i ≠ j ∨ x i = true) ↔ x j = true := by
    constructor
    · exact fun h => (h j).resolve_left (fun ne => ne rfl)
    · intro h i
      by_cases hi : i = j
      · exact Or.inr (hi.symm ▸ h)
      · exact Or.inl hi
  simp [pool, switches, iff]

omit [DecidableEq I] in
theorem bypass (x : I → Bool) : pool (fun _ => true) x = true := by
  simp [pool]

/-- All fields read the same array of payload sites. Any choice of
distinct kept sources can supply arbitrary independent field words.
Unchosen payloads may be specified in advance, including discarded
high inputs and independent settings of available tags. -/
theorem simultaneous (kept : I → Prop) (src : F → I)
    (distinct : Function.Injective src) (alive : ∀ f, kept (src f))
    (words : F → K → Bool) (other : I → K → Bool) :
    ∃ x : I → K → Bool,
      (∀ i, (∀ f, src f ≠ i) → x i = other i) ∧
      (∀ i, ¬ kept i → x i = other i ∧ ∀ f, switches (src f) i = true) ∧
      (∀ f j, pool (switches (src f)) (fun i => x i j) = words f j) := by
  classical
  let x (i : I) := if h : ∃ f, src f = i then words h.choose else other i
  have out (i : I) (hi : ∀ f, src f ≠ i) : x i = other i := by
    have miss : ¬ ∃ f, src f = i := fun ⟨f, hf⟩ => hi f hf
    exact dite_eq_right miss
  refine ⟨x, out, ?_, ?_⟩
  · intro i hn
    have hi : ∀ f, src f ≠ i := by
      intro f e
      exact hn (e ▸ alive f)
    exact ⟨out i hi, fun f => decide_eq_true (Ne.symm (hi f))⟩
  · intro f j
    have mem : ∃ w, src w = src f := ⟨f, rfl⟩
    have same : mem.choose = f := distinct mem.choose_spec
    rw [select]
    simp only [x, dite_eq_left mem, same]

/-- If a field separates two tags on the actual vector, replacing any
collection of gates by independent inputs cannot identify the outputs. -/
theorem distinctOutputs {Z V : Type} (g : Z → V)
    (P Q : Z → V → Bool) (z : Z)
    (yes : P z (g z) = true) (no : Q z (g z) = false) : P ≠ Q := by
  intro e
  rw [e, no] at yes
  contradiction

#print axioms select
#print axioms bypass
#print axioms simultaneous
#print axioms distinctOutputs

end Distributed
