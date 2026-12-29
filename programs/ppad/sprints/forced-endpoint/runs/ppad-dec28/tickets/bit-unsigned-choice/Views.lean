import Mathlib.Data.Finset.Card

/-! Five labels and four projections. Values on sets with fewer than
three labels refer to completion by fresh fillers, never to pick bits
on off-size predicates. Only eight normalized rows are required. -/
namespace FourViews

inductive Label where
  | P | X | Q | R | Y
  deriving DecidableEq
open Label

abbrev Block := Finset Label
abbrev Table := Block → Label → ℕ

def Exact (f : Table) :=
  ∀ a b c, a ≠ b → a ≠ c → b ≠ c →
    f {a,b,c} a + f {a,b,c} b + f {a,b,c} c = 1

def Projects (f : Table) (v : Block) :=
  ∀ s : Block, s.card ≤ 3 → ∀ i ∈ s ∩ v, f s i = f (s ∩ v) i

private theorem readAt {f : Table} {v : Block} (h : Projects f v)
    (s : Block) (i : Label) (t : Block)
    (bound : s.card ≤ 3 := by decide)
    (visible : i ∈ s ∩ v := by decide)
    (result : s ∩ v = t := by decide) :
    f s i = f t i := (h s bound i visible).trans (by rw [result])

theorem clash {f : Table} (one : Exact f)
    (left : Projects f {P,X}) (leftPlus : Projects f {P,X,Q,R})
    (right : Projects f {Q,Y}) (rightPlus : Projects f {P,Q,R,Y}) : False := by
  have p := readAt rightPlus {P,X} P {P}
  have q := readAt leftPlus {Q,Y} Q {Q}
  have pxq := one P X Q (by decide) (by decide) (by decide)
  have := readAt left {P,X,Q} P {P,X}
  have := readAt left {P,X,Q} X {P,X}
  have := readAt right {P,X,Q} Q {Q}
  have pxy := one P X Y (by decide) (by decide) (by decide)
  have := readAt left {P,X,Y} P {P,X}
  have := readAt left {P,X,Y} X {P,X}
  have := readAt right {P,X,Y} Y {Y}
  have pxr := one P X R (by decide) (by decide) (by decide)
  have := readAt left {P,X,R} P {P,X}
  have := readAt left {P,X,R} X {P,X}
  have := readAt rightPlus {P,X,R} R {P,R}
  have pry := one P R Y (by decide) (by decide) (by decide)
  have := readAt left {P,R,Y} P {P}
  have := readAt leftPlus {P,R,Y} R {P,R}
  have := readAt right {P,R,Y} Y {Y}
  have qyp := one Q Y P (by decide) (by decide) (by decide)
  have := readAt right {Q,Y,P} Q {Q,Y}
  have := readAt right {Q,Y,P} Y {Q,Y}
  have := readAt left {Q,Y,P} P {P}
  have qyx := one Q Y X (by decide) (by decide) (by decide)
  have := readAt right {Q,Y,X} Q {Q,Y}
  have := readAt right {Q,Y,X} Y {Q,Y}
  have := readAt left {Q,Y,X} X {X}
  have qyr := one Q Y R (by decide) (by decide) (by decide)
  have := readAt right {Q,Y,R} Q {Q,Y}
  have := readAt right {Q,Y,R} Y {Q,Y}
  have := readAt leftPlus {Q,Y,R} R {Q,R}
  have qrx := one Q R X (by decide) (by decide) (by decide)
  have := readAt right {Q,R,X} Q {Q}
  have := readAt rightPlus {Q,R,X} R {Q,R}
  have := readAt left {Q,R,X} X {X}
  omega

#print axioms clash
end FourViews
