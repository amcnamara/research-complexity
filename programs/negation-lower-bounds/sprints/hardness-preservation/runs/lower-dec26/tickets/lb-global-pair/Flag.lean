import Mathlib.Data.Fintype.Card

namespace OrbitFlag

/-- Each part fixes the images of the two target endpoints. A full
    selection consistent on overlaps gives a single permutation. -/
theorem assemble {V E : Type} [Finite V] (inc : E → V → Prop)
    (meet : ∀ x, ∃ e, inc e x)
    (pair : ∀ x y, x ≠ y → ∃ e, inc e x ∧ inc e y)
    (label : E → V → V)
    (agree : ∀ e f x, inc e x → inc f x → label e x = label f x)
    (diff : ∀ e x y, inc e x → inc e y → x ≠ y → label e x ≠ label e y) :
    ∃ p : Equiv.Perm V, ∀ e x, inc e x → p x = label e x := by
  choose pick hp using meet
  let f := fun x => label (pick x) x
  have eq : ∀ e x, inc e x → f x = label e x :=
    fun e x hx => agree (pick x) e x (hp x) hx
  have inj : Function.Injective f := by
    intro x y hxy
    by_contra hn
    obtain ⟨e, he, hf⟩ := pair x y hn
    rw [eq e x he, eq e y hf] at hxy
    exact diff e x y he hf hn hxy
  exact ⟨Equiv.ofBijective f (Finite.injective_iff_bijective.mp inj), eq⟩

/-- A choice vertex records the source edge. The only varying edge
    joins the true choice to a singleton in its own triple of parts. -/
theorem flags {E : Type} (needed actual : E → Prop) :
    (∃ b : E → Prop, (∀ e, b e ↔ needed e) ∧ (∀ e, b e → actual e)) ↔
      (∀ e, needed e → actual e) := by
  constructor
  · rintro ⟨b, hb, ha⟩ e he
    exact ha e ((hb e).mpr he)
  · exact fun h => ⟨needed, fun _ => Iff.rfl, h⟩

#print axioms assemble
#print axioms flags
end OrbitFlag
