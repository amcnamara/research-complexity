import Std

namespace AdaptiveHistories

/-- A name is a physical wire in a topological numbering. The two arguments
    to 'used' and 'cross' are the donor and the color of the supplier.
    'sound' refers to the retained nodes only, after checking their raw
    leaves and their local gate rules on the proposed mixed input. -/
theorem combine
    (used cross : Bool → Bool → Nat → Prop) (valid : Nat → Prop)
    (supplier : ∀ d c i, cross d c i → used d c i)
    (record : ∀ d e c i, cross d c i → cross e c i)
    (sound : ∀ c i, used c c i →
      (∀ j, j < i → used c c j → valid j) →
      (∀ j, j < i → cross c (!c) j → valid j) → valid i) :
    ∀ i c, used c c i → valid i := by
  intro i
  induction i using Nat.strongRecOn with
  | ind i ih =>
    intro c hc
    apply sound c i hc
    · exact fun j hj hu => ih j hj c hu
    · intro j hj hr
      exact ih j hj (!c) (supplier (!c) (!c) j (record c (!c) (!c) j hr))

/-- 'pos' marks high bits needed by retained positive proofs. 'zero'
    marks low bits we certify. The inputs low on W only require that
    all their incoming zero bits stay low on Y. High proofs on Y
    require just the earlier high bits used inside those proofs. -/
theorem active
    (pos zero old actual : Nat → Prop)
    (dep : Nat → Nat → Prop)
    (small large : Nat → (Nat → Prop) → Prop)
    (main : (Nat → Prop) → Prop)
    (positive : ∀ i, pos i → old i)
    (closed : ∀ i, pos i → ∀ j, j < i → dep i j → ¬ old j → zero j)
    (onW : ∀ i, old i ↔ ¬ large i old)
    (onY : ∀ i, actual i ↔ ¬ small i actual)
    (below : ∀ i, (∀ j, j < i → dep i j → actual j → old j) →
      small i actual → large i old)
    (inputProof : ∀ i, zero i → (∀ j, j < i → pos j → actual j) → small i actual)
    (mainProof : (∀ i, pos i → actual i) → main actual) :
    (∀ i, pos i → actual i) ∧ (∀ i, zero i → ¬ actual i) ∧ main actual := by
  have ok (i : Nat) : (pos i → actual i) ∧ (zero i → ¬ actual i) := by
    induction i using Nat.strongRecOn with
    | ind i ih =>
      constructor
      · intro hp
        apply (onY i).mpr
        intro high
        apply (onW i).mp (positive i hp)
        refine below i ?_ high
        intro j hj hd ha
        apply Classical.byContradiction
        intro bad
        exact (ih j hj).2 (closed i hp j hj hd bad) ha
      · intro hz ha
        exact (onY i).mp ha (inputProof i hz (fun j hj => (ih j hj).1))
  have high := fun i => (ok i).1
  exact ⟨high, fun i => (ok i).2, mainProof high⟩

/-- Only the first history is needed, independently of the size of the
    second one. No port on which the second base was enlarged may be
    used by a retained blue leaf unless it is present for another reason. -/
theorem history {Port : Type} (base extraA extraB red blue : Port → Prop)
    (first : ∀ i, red i → base i ∨ extraA i)
    (second : ∀ i, blue i → base i ∨ extraB i)
    (clean : ∀ i, blue i → extraB i → base i ∨ extraA i) :
    ∀ i, red i ∨ blue i → base i ∨ extraA i := by
  intro i h
  cases h with
  | inl r => exact first i r
  | inr b =>
    cases second i b with
    | inl e => exact Or.inl e
    | inr e => exact clean i b e

#print axioms combine
#print axioms active
#print axioms history

end AdaptiveHistories
