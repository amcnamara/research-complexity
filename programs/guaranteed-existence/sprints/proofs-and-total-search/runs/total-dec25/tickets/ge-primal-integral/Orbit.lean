import Mathlib.GroupTheory.PGroup

namespace SymmetricRounding
open Finset MulAction

/-- The points are surviving nonzero columns. The weights are the
    signed coefficients multiplied by the shared denominator. -/
theorem fixed {p : ℕ} [Fact p.Prime] {G X : Type*} [Group G] [MulAction G X]
    [Fintype X] (gp : IsPGroup p G) (w : X → ℤ)
    (inv : ∀ g : G, ∀ x, w (g • x) = w x)
    (good : ¬ (p : ℤ) ∣ ∑ x, w x) :
    (fixedPoints G X).Nonempty := by
  classical
  by_contra no
  apply good
  let orbitId : X → Quotient (orbitRel G X) := Quotient.mk''
  rw [← sum_fiberwise univ orbitId w]
  apply Finset.dvd_sum
  intro q _
  induction q using Quotient.inductionOn' with
  | _ x =>
    let t := univ.filter fun y : X => orbitId y = orbitId x
    have mem (y : X) : y ∈ t ↔ y ∈ orbit G x := by
      simp only [t, mem_filter, mem_univ, true_and, orbitId, Quotient.eq'']
      rfl
    have val (y : X) (hy : y ∈ t) : w y = w x := by
      obtain ⟨g, rfl⟩ := (mem y).mp hy
      exact inv g x
    change (p : ℤ) ∣ ∑ y ∈ t, w y
    rw [sum_congr rfl val, sum_const, nsmul_eq_mul]
    apply dvd_mul_of_dvd_left
    have seteq : (t : Set X) = orbit G x := Set.ext mem
    obtain ⟨k, hk⟩ := gp.card_orbit x
    have size : t.card = p^k := by
      rw [← hk, ← seteq]
      change t.card = Nat.card {y // y ∈ t}
      rw [Nat.card_eq_fintype_card, Fintype.card_coe]
    cases k with
    | zero =>
      have hc : Fintype.card (orbit G x) = 1 := by
        rw [← Nat.card_eq_fintype_card, hk, pow_zero]
      exact False.elim (no ⟨x, mem_fixedPoints_iff_card_orbit_eq_one.mpr hc⟩)
    | succ k =>
      rw [size, Nat.cast_pow, pow_succ]
      exact dvd_mul_left _ _

#print axioms fixed
end SymmetricRounding
