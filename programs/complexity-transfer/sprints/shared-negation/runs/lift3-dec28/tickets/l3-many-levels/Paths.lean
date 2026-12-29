import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Prod

namespace ManyLevels

/-- One choice of first-endpoint bits, with a possibly different collision
for every regime of the touching flags. -/
theorem simultaneous {I X Y : Type} [Fintype I] [Fintype X] [Fintype Y]
    (f : I → X → Y)
    (small : Fintype.card I * Fintype.card Y < Fintype.card X) :
    ∃ x : X, ∀ i, ∃ y, y ≠ x ∧ f i y = f i x := by
  classical
  by_contra! bad
  choose pick uniq using bad
  let g (x : X) : I × Y := (pick x, f (pick x) x)
  have inj : Function.Injective g := by
    intro x y e
    have h : pick x = pick y := congrArg Prod.fst e
    have eq : f (pick x) x = f (pick y) y := congrArg Prod.snd e
    rw [h] at eq
    by_contra ne
    exact uniq y x ne eq
  have b := Fintype.card_le_of_injective g inj
  rw [Fintype.card_prod] at b
  exact Nat.not_le_of_gt small b

/-- For one active path, the common exterior makes each test depend
on at most one of the endpoints. Equality on matches passes to a cross. -/
theorem mixed {J Y : Type} (f : Bool → Bool → J → Y)
    (locality : ∀ j, (∀ i b c, f i b j = f i c j) ∨
                         (∀ i b c, f b i j = f c i j))
    (same : f false false = f true true) :
    f false true = f false false := by
  funext j
  rcases locality j with a | a
  · exact a false true false
  · exact (a true false true).trans (congrFun same.symm j)

/-- A successful padding sweep ends with one more frozen path.
u is the number of pads available, l the successful suffix size.
The rank of the matched, frozen configuration controls the next top. -/
theorem ordered {g g' u l r r' : ℕ}
    (h : g' ≤ g) (next : r' < u - l) (current : u - l ≤ r) :
    g' + r' < g + r := by omega

#print axioms simultaneous
#print axioms mixed
#print axioms ordered
end ManyLevels
