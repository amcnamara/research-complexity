import Std

namespace ArbitraryChoice

-- The old verifier is the one under an unmarked completion associated to x.
-- The marked completion can depend on the chosen word. The finite search
-- that selected it need not be preserved.
variable {X W Y F : Type}

def Miss (old : X → W → F) (text : X → F) (short : W → Prop) :=
  ∃ x, ∀ w, short w → old x w ≠ text x

theorem dichotomy (old : X → W → F) (text : X → F) (short : W → Prop)
    (marked : X → Y → W → F) (trueAt : X → Y → F → Prop)
    (falseThere : ∀ x y, ¬ trueAt x y (text x))
    (preserve : ∀ pick : X → W, (∀ x, short (pick x)) →
        ∃ x y, marked x y (pick x) = old x (pick x)) :
    Miss old text short ∨ ∃ x y w, short w ∧ ¬ trueAt x y (marked x y w) := by
  classical
  by_cases miss : Miss old text short
  · exact .inl miss
  have has : ∀ x, ∃ w, short w ∧ old x w = text x := by
    intro x
    apply Classical.byContradiction
    intro h
    exact miss ⟨x, fun w sw eq => h ⟨w, sw, eq⟩⟩
  let pick := fun x => Classical.choose (has x)
  have spec : ∀ x, short (pick x) ∧ old x (pick x) = text x :=
    fun x => Classical.choose_spec (has x)
  obtain ⟨x,y,same⟩ := preserve pick (fun x => (spec x).1)
  refine .inr ⟨x,y,pick x,(spec x).1,?_⟩
  rw [same,(spec x).2]
  exact falseThere x y

-- Each k may have a different source word. The competitor and target stay fixed.
theorem noBound {U : Type} (source : U → F) (target : W → F)
    (size : U → Nat) (len : W → Nat)
    (miss : ∀ k : Nat, 0 < k → ∃ u, ∀ w, len w ≤ (size u + 2)^k →
        target w ≠ source u) :
    ¬ ∃ k : Nat, 0 < k ∧ ∀ u, ∃ w, len w ≤ (size u + 2)^k ∧
                                      target w = source u := by
  rintro ⟨k,hk,bound⟩
  obtain ⟨u,none⟩ := miss k hk
  obtain ⟨w,short,correct⟩ := bound u
  exact none w short correct

#print axioms dichotomy
#print axioms noBound
end ArbitraryChoice
