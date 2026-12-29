import Mathlib.GroupTheory.GroupAction.Basic
import Mathlib.SetTheory.Cardinal.Finite

/-!
G acts by relabeling on extensions X and restrictions A.
The map r forgets the cap. Count full orbits meeting a fixed
restriction using only freeness on X.
-/
namespace CheckPlanted

variable (G : Type) [Group G] {X A : Type} [MulAction G X] [MulAction G A]

def label (r : X → A) (a : A) (x : {x // r x = a}) :
    Quotient (MulAction.orbitRel G X) :=
  Quotient.mk _ x.val

variable {G} (r : X → A) (a : A)
    (equivariant : ∀ (g : G) (x : X), r (g • x) = g • r x)

include equivariant in
theorem same (x y : {x // r x = a}) :
    label G r a x = label G r a y ↔
      ∃ g : MulAction.stabilizer G a, (g.val : G) • y.val = x.val := by
  constructor
  · intro h
    have rel : MulAction.orbitRel G X x.val y.val := Quotient.exact h
    obtain ⟨g, hg⟩ := MulAction.mem_orbit_iff.mp (MulAction.orbitRel_apply.mp rel)
    have fix : g • a = a := by
      calc
        g • a = g • r y.val := by rw [y.property]
        _ = r (g • y.val) := (equivariant g y.val).symm
        _ = a := by rw [hg, x.property]
    exact ⟨⟨g, MulAction.mem_stabilizer_iff.mpr fix⟩, hg⟩
  · rintro ⟨g, hg⟩
    exact Quotient.sound (MulAction.orbitRel_apply.mpr
      (MulAction.mem_orbit_iff.mpr ⟨g.val, hg⟩))

include equivariant in
theorem count (free : ∀ x : X, Function.Injective (fun g : G => g • x)) :
    Nat.card {x // r x = a} =
      Nat.card (Set.range (label G r a)) * Nat.card (MulAction.stabilizer G a) := by
  let f := Set.rangeFactorization (label G r a)
  have fibers (c : Set.range (label G r a)) :
      Nonempty ({x // f x = c} ≃ MulAction.stabilizer G a) := by
    obtain ⟨y, hy⟩ := c.property
    let h : MulAction.stabilizer G a → {x // f x = c} := fun g => by
      have fix := MulAction.mem_stabilizer_iff.mp g.property
      let x : {x // r x = a} :=
        ⟨g.val • y.val, by rw [equivariant, y.property, fix]⟩
      have hc : label G r a x = label G r a y :=
        (same r a equivariant x y).mpr ⟨g, rfl⟩
      exact ⟨x, Subtype.ext (hc.trans hy)⟩
    have bij : Function.Bijective h := by
      constructor
      · intro g k eq
        exact Subtype.ext (free y.val (congrArg (fun z => z.val.val) eq))
      · intro z
        have hz : label G r a z.val = c.val := congrArg Subtype.val z.property
        obtain ⟨g, hg⟩ := (same r a equivariant z.val y).mp (hz.trans hy.symm)
        exact ⟨g, Subtype.ext (Subtype.ext hg)⟩
    exact ⟨(Equiv.ofBijective h bij).symm⟩
  let e := (Equiv.sigmaFiberEquiv f).symm.trans
    (Equiv.sigmaEquivProdOfEquiv (fun c => (fibers c).some))
  exact (Nat.card_congr e).trans (Nat.card_prod _ _)

#print axioms same
#print axioms count

end CheckPlanted
