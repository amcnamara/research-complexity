import Mathlib.Data.Finset.Powerset
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace Splice
open Finset

/-- Number the pieces by removal. At index i all child holes point to
    earlier output wires. On a given mask, support suffices for each donor's
    implication from those high wires. Donors can be chosen independently. -/
theorem fill (high left right : ℕ → Prop) (useLeft : Finset ℕ) (root : ℕ)
    (stepL : ∀ i ≤ root, left i → (∀ j < i, high j) → high i)
    (stepR : ∀ i ≤ root, right i → (∀ j < i, high j) → high i)
    (leavesL : ∀ i ≤ root, i ∈ useLeft → left i)
    (leavesR : ∀ i ≤ root, i ∉ useLeft → right i) : high root := by
  have all (i : ℕ) (hi : i ≤ root) : high i := by
    induction i using Nat.strong_induction_on with
    | h i ih =>
      have prev : ∀ j < i, high j := fun j hj => ih j hj (Nat.le_trans hj.le hi)
      by_cases h : i ∈ useLeft
      · exact stepL i hi (leavesL i hi h) prev
      · exact stepR i hi (leavesR i hi h) prev
  exact all root le_rfl

variable {Row : Type}

/-- Any r piece numbers miss some position other than a designated one. -/
def Good (block : Finset Row) (seen : Row → Finset ℕ) (r : ℕ) : Prop :=
  ∀ i ∈ block, ∀ c : Finset ℕ, c.card ≤ r →
    ∃ j ∈ block, j ≠ i ∧ ∀ t ∈ seen j, t ∉ c

/-- The four disjoint sets condition when r = 2. -/
theorem separated [DecidableEq Row] (block : Finset Row) (seen : Row → Finset ℕ) (r : ℕ)
    (large : r + 2 ≤ block.card)
    (distinct : ∀ i ∈ block, ∀ j ∈ block, ∀ t ∈ seen i, t ∈ seen j → i = j) :
    Good block seen r := by
  classical
  intro i hi c hc
  by_contra bad
  have hit (j : Row) : ∃ t, j ∈ block.erase i → t ∈ seen j ∧ t ∈ c := by
    by_cases h : j ∈ block.erase i
    · obtain ⟨hne, hj⟩ := mem_erase.mp h
      by_contra miss
      apply bad
      refine ⟨j, hj, hne, ?_⟩
      intro t ht ht'
      exact miss ⟨t, fun _ => ⟨ht, ht'⟩⟩
    · exact ⟨0, fun hj => (h hj).elim⟩
  let f := fun j => Classical.choose (hit j)
  have spec (j) (hj : j ∈ block.erase i) : f j ∈ seen j ∧ f j ∈ c :=
    Classical.choose_spec (hit j) hj
  have size : (block.erase i).card ≤ c.card := by
    apply card_le_card_of_injOn f
    · exact fun j hj => (spec j hj).2
    · intro j hj k hk eq
      apply distinct j (mem_erase.mp hj).2 k (mem_erase.mp hk).2 (f j) (spec j hj).1
      rw [eq]
      exact (spec k hk).1
  rw [card_erase_of_mem hi] at size
  omega

/-- The other incident bits have parities a and b on the two rows.
    The changed common information bit has opposite values x and y.
    Its coefficient cancels in the sum. -/
theorem odd (a b x y : Bool) (flip : x ≠ y) :
    ((a ^^ x) ^^ (b ^^ y)) ≠ (a ^^ b) := by
  revert flip
  cases a <;> cases b <;> cases x <;> cases y <;> decide

/-- The abstract soundness consequence needed from real masks. Forcing
    i from the first proof and j from the second would require parity
    consistency after cancelling the common information bit. -/
def Compatible (block : Finset Row) (A D : Row → Finset ℕ) (rest : Row → Bool)
    (x y : Bool) : Prop :=
  ∀ i ∈ block, ∀ j ∈ block, j ≠ i → ∀ c : Finset ℕ,
    D i ⊆ c → (∀ t ∈ A j, t ∉ c) →
    ((rest i ^^ x) ^^ (rest j ^^ y)) = (rest i ^^ rest j)

/-- The exception factor counts only blocks entirely heavy for the
    reference, even when the other proof reads different sets of rows. -/
theorem heavy {block : Finset Row} {A D : Row → Finset ℕ} {r : ℕ}
    {rest : Row → Bool} {x y : Bool} (good : Good block A r)
    (flip : x ≠ y) (ok : Compatible block A D rest x y) :
    ∀ i ∈ block, r < (D i).card := by
  intro i hi
  by_contra! light
  obtain ⟨j, hj, hne, miss⟩ := good i hi (D i) light
  exact odd _ _ _ _ flip (ok i hi j hj hne (D i) (fun _ h => h) miss)

variable {Pair E Tag : Type}

/-- Count pairs in the case with no exceptional rows. For two equal tags
    and a new flip, the conditions arise from that block in their common
    partition. The center determines the pair once the flips are known. -/
theorem injection (pairs : Finset Pair) (tags : Finset Tag)
    (key : Pair → Tag) (flips : Pair → Finset E) (block : E → Finset Row)
    (seen : Pair → Row → Finset ℕ) (bit : Pair → E → Bool) (k r : ℕ)
    (maps : ∀ x ∈ pairs, key x ∈ tags)
    (size : ∀ x ∈ pairs, (flips x).card = k)
    (recover : ∀ x ∈ pairs, ∀ y ∈ pairs, key x = key y → flips x = flips y → x = y)
    (nonempty : ∀ e, (block e).Nonempty)
    (light : ∀ y ∈ pairs, ∀ i, (seen y i).card ≤ r)
    (good : ∀ x ∈ pairs, ∀ e ∈ flips x, Good (block e) (seen x) r)
    (sound : ∀ x ∈ pairs, ∀ y ∈ pairs, key x = key y →
      ∀ e ∈ flips x, e ∉ flips y → bit x e ≠ bit y e ∧
        ∃ rest, Compatible (block e) (seen x) (seen y) rest (bit x e) (bit y e)) :
    pairs.card ≤ tags.card := by
  classical
  apply card_le_card_of_injOn key maps
  intro x hx y hy eq
  apply recover x hx y hy eq
  apply eq_of_subset_of_card_le _ (by rw [size y hy, size x hx])
  intro e he
  by_contra h
  obtain ⟨flip, rest, ok⟩ := sound x hx y hy eq e he h
  obtain ⟨i, hi⟩ := nonempty e
  exact (Nat.not_lt.mpr (light y hy i)) (heavy (good x hx e he) flip ok i hi)

#print axioms fill
#print axioms separated
#print axioms odd
#print axioms heavy
#print axioms injection

end Splice
