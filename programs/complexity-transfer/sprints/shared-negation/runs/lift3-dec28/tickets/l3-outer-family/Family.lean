import Mathlib.Tactic

/-! Finite dimensional parts of the simultaneous projection obstruction. -/
namespace LiftThree.Guard.Outer

open Module LinearMap
variable {F V A Y Z : Type} [Field F]
variable [AddCommGroup V] [Module F V] [FiniteDimensional F V]
variable [AddCommGroup A] [Module F A] [FiniteDimensional F A]
variable [AddCommGroup Y] [Module F Y] [FiniteDimensional F Y]
variable [AddCommGroup Z] [Module F Z] [FiniteDimensional F Z]

/-- Stack every constraint on one block normal into a single map. -/
theorem remaining (C : V →ₗ[F] A) :
    finrank F V ≤ finrank F A + finrank F (ker C) := by
  have h := C.finrank_range_add_finrank_ker
  have hu := (range C).finrank_le
  omega

theorem commonNormal (C : V →ₗ[F] A) (small : finrank F A < finrank F V) :
    ∃ x : V, x ≠ 0 ∧ C x = 0 := by
  have hd : 0 < finrank F (ker C) := by have := remaining C; omega
  letI : Nontrivial (ker C) := finrank_pos_iff.mp hd
  obtain ⟨x,hx⟩ := exists_ne (0 : ker C)
  exact ⟨x, fun h => hx (Subtype.ext h), x.property⟩

omit [FiniteDimensional F V] [FiniteDimensional F A] [FiniteDimensional F Z] in
/-- The same loss persists on a smaller enabled span and after keeping
    extra output rows. The old observation is a quotient of the larger one. -/
theorem rankGap (W W' : Submodule F V) (hW : W' ≤ W)
    (Q : V →ₗ[F] Y) (trunc : Y →ₗ[F] A) (X : A →ₗ[F] Z)
    (ht : Function.Surjective trunc) (hx : Function.Surjective X)
    (vanishes : ∀ v ∈ W, X (trunc (Q v)) = 0) :
    finrank F (W'.map Q) + finrank F Z ≤ finrank F Y := by
  have h : W'.map Q ≤ ker (X.comp trunc) := by
    rintro _ ⟨v, hv, rfl⟩
    exact vanishes v (hW hv)
  have hr := (X.comp trunc).finrank_range_add_finrank_ker
  have hs : Function.Surjective (X.comp trunc) := by
    intro z
    obtain ⟨x, rfl⟩ := hx z
    obtain ⟨y, rfl⟩ := ht x
    exact ⟨y, rfl⟩
  rw [range_eq_top.mpr hs, finrank_top] at hr
  have hle := Submodule.finrank_mono h
  omega

omit [FiniteDimensional F A] [FiniteDimensional F Y] in
/-- Passing from a full list of rows to a list of its linear combinations. -/
theorem postprocess (W : Submodule F V) (Q : V →ₗ[F] Y) (D : Y →ₗ[F] A) :
    finrank F (W.map (D.comp Q)) ≤ finrank F (W.map Q) := by
  rw [Submodule.map_comp]
  exact Submodule.finrank_map_le D (W.map Q)

theorem lastCuts (r j s a : ℕ) (bound : r ≤ j + a) :
    r - s - a ≤ j - s := by omega

/-- Embed a smaller required sign with unchanged nullity excess. -/
theorem lifted (M m g h j v lag : ℕ) (hm : m + (g-h) + lag ≤ M)
    (hh : h ≤ g) (hw : m ≤ j) (hu : j < m+h)
    (hv : h ≤ v) (hb : v ≤ 7*h) :
    let start := M-m-(g-h)-lag
    let count := start+(g-h)+j
    let rank := start+(j-v)
    v ≤ j → M ≤ count + lag ∧ count + lag < M+g ∧
      g ≤ count-rank ∧ count-rank ≤ 7*g ∧
      count + lag - (rank + lag) = count-rank ∧ M-7*g-lag ≤ rank := by
  dsimp
  omega

#print axioms remaining
#print axioms commonNormal
#print axioms rankGap
#print axioms postprocess
#print axioms lastCuts
#print axioms lifted

end LiftThree.Guard.Outer
