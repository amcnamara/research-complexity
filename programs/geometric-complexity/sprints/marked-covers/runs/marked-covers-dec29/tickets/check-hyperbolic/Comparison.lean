import Mathlib.GroupTheory.QuotientGroup.Basic

/-!
One exterior group, two normal closures. The topological hypotheses are
separate: van Kampen gives these presentations, the tree gives hn, and
the map on the exterior gives hD. The target can be infinite.
-/

namespace HyperbolicCheck

variable {X G : Type*} [Group X] [Group G]

abbrev Fill (r : X) := X ⧸ Subgroup.normalClosure ({r} : Set X)

def proj (r : X) : X →* Fill r := QuotientGroup.mk' _

theorem onto (r : X) : Function.Surjective (proj r) :=
  QuotientGroup.mk'_surjective _

theorem killed (r : X) : proj r r = 1 :=
  (QuotientGroup.eq_one_iff r).mpr (Subgroup.subset_normalClosure (Set.mem_singleton r))

theorem factor (r : X) (f : X →* G) (h : f r = 1) :
    ∃ g : Fill r →* G, g.comp (proj r) = f := by
  have hN : Subgroup.normalClosure ({r} : Set X) ≤ f.ker :=
    Subgroup.normalClosure_le_normal
      (Set.singleton_subset_iff.mpr (MonoidHom.mem_ker.mpr h))
  refine ⟨QuotientGroup.lift _ f hN, ?_⟩
  ext x
  exact QuotientGroup.lift_mk' _ hN x

variable (μ l : X) (q : ℕ)

theorem comparison (hn : proj μ l = 1) :
    ∃ D : Fill (μ * l ^ q) →* Fill μ,
      D.comp (proj (μ * l ^ q)) = proj μ ∧ Function.Surjective D := by
  have h : proj μ (μ * l ^ q) = 1 := by
    rw [map_mul, map_pow, hn, one_pow, killed, one_mul]
  obtain ⟨D, hD⟩ := factor _ _ h
  refine ⟨D, hD, ?_⟩
  intro y
  obtain ⟨x, rfl⟩ := onto μ y
  exact ⟨proj (μ * l ^ q) x, DFunLike.congr_fun hD x⟩

theorem pullback (D : Fill (μ * l ^ q) →* Fill μ)
    (hD : D.comp (proj (μ * l ^ q)) = proj μ) (law : ∀ x : G, x ^ q = 1) :
    Function.Bijective (fun ρ : Fill μ →* G => ρ.comp D) := by
  constructor
  · intro a b hab
    apply (MonoidHom.cancel_right (onto μ)).mp
    rw [← hD, ← MonoidHom.comp_assoc, ← MonoidHom.comp_assoc]
    exact congrArg (fun f : Fill (μ * l ^ q) →* G => f.comp (proj (μ * l ^ q))) hab
  · intro ψ
    let f := ψ.comp (proj (μ * l ^ q))
    have h : f (μ * l ^ q) = 1 := by
      dsimp [f]
      rw [killed, map_one]
    rw [map_mul, map_pow, law, mul_one] at h
    obtain ⟨ρ, hρ⟩ := factor _ f h
    refine ⟨ρ, (MonoidHom.cancel_right (onto (μ * l ^ q))).mp ?_⟩
    rw [MonoidHom.comp_assoc, hD]
    exact hρ

#print axioms comparison
#print axioms pullback

end HyperbolicCheck
