import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Data.Fintype.Pigeonhole

/-! Quotient requests, one common missing functional, and collisions of
predeclared labels on a pair of genuine solutions. -/
namespace CoveredBases
open Module

section Request
variable {F V W : Type*} [Field F] [AddCommGroup V] [Module F V]
  [AddCommGroup W] [Module F W]

/-- Here E can already be the sum of all lists using the same map. -/
theorem pull (S : Submodule F V) (Q : V →ₗ[F] W) (E : Submodule F W) (v : V) :
    Q v ∈ S.map Q ⊔ E ↔ v ∈ S ⊔ E.comap Q := by
  constructor
  · intro h
    obtain ⟨_, ⟨a, ha, rfl⟩, b, hb, he⟩ := Submodule.mem_sup.mp h
    refine Submodule.mem_sup.mpr ⟨a, ha, v-a, ?_, by abel⟩
    rw [Submodule.mem_comap, map_sub, ← he, add_sub_cancel_left]
    exact hb
  · intro h
    obtain ⟨a, ha, b, hb, rfl⟩ := Submodule.mem_sup.mp h
    rw [map_add]
    exact Submodule.mem_sup.mpr ⟨Q a, ⟨a, ha, rfl⟩, Q b, hb, rfl⟩

/-- Pick the normal after seeing the pooled directions D, before
the enabled prefix S inside the resulting hyperplane is chosen. -/
theorem obstruct (π : V →ₗ[F] W) (D : Submodule F V)
    (small : finrank F (D.map π) < finrank F W) :
    ∃ φ : Module.Dual F W, φ ≠ 0 ∧
      ∀ S : Submodule F V, (∀ x ∈ S, φ (π x) = 0) →
        ∀ v, φ (π v) ≠ 0 → v ∉ S ⊔ D := by
  obtain ⟨φ, hn, kill⟩ := Submodule.exists_dual_map_eq_bot_of_lt_top
    (Submodule.lt_top_of_finrank_lt_finrank small) inferInstance
  refine ⟨φ, hn, ?_⟩
  intro S hs v hv hm
  obtain ⟨a, ha, b, hb, rfl⟩ := Submodule.mem_sup.mp hm
  have h : φ (π b) = 0 := by
    rw [← Submodule.mem_bot F, ← kill]
    exact ⟨π b, ⟨b, hb, rfl⟩, rfl⟩
  apply hv
  rw [map_add, map_add, hs a ha, h, add_zero]

/-- Reading the two private tests forces both coefficients. -/
theorem force (φ ψ : Module.Dual F V) (a b t other : V) (l r : F)
    (ha : φ a = 1) (hb : φ b = -1) (ht : φ t = 0) (ho : φ other = 0)
    (pa : ψ a = 0) (pb : ψ b = 1) (pt : ψ t = 1) (po : ψ other = 0)
    (equation : l • a + r • b + other = t) : l = 1 ∧ r = 1 := by
  have hψ := congrArg ψ equation
  have hφ := congrArg φ equation
  simp only [map_add, map_smul, pa, pb, po, pt, smul_eq_mul,
    mul_zero, mul_one, zero_add, add_zero] at hψ
  simp only [map_add, map_smul, ha, hb, ho, ht, smul_eq_mul,
    mul_one, mul_neg, add_zero] at hφ
  exact ⟨(sub_eq_zero.mp (by simpa only [sub_eq_add_neg] using hφ : l-r = 0)).trans hψ, hψ⟩
end Request

/-- Intersecting supports of differences exclude every third word
from an option-wise union of two words. -/
theorem pair_only {X I : Type*} (code : X → I → Bool)
    (intersect : ∀ x y z, x ≠ z → y ≠ z →
      ∃ i, code x i ≠ code z i ∧ code y i ≠ code z i)
    (x y z : X) (allowed : ∀ i, code z i = code x i ∨ code z i = code y i) :
    z = x ∨ z = y := by
  by_contra! h
  obtain ⟨i, left, right⟩ := intersect x y z (Ne.symm h.1) (Ne.symm h.2)
  exact (allowed i).elim (fun e ↦ left e.symm) (fun e ↦ right e.symm)

/-- The label is the joint value of all functions in the bank.
Activation on a common mask can be chosen after finding the pair. -/
theorem collision {X Y T Z : Type*} [Fintype X] [Fintype Z]
    (v : X → Y) (distinct : Function.Injective v)
    (valid : T → Y → Prop)
    (together : ∀ x y, x ≠ y → ∃ t, valid t (v x) ∧ valid t (v y))
    (labels : Y → Z) (small : Fintype.card Z < Fintype.card X) :
    ∃ t a b, a ≠ b ∧ valid t a ∧ valid t b ∧ labels a = labels b := by
  obtain ⟨x, y, diff, same⟩ :=
    Fintype.exists_ne_map_eq_of_card_lt (labels ∘ v) small
  obtain ⟨t, h, k⟩ := together x y diff
  exact ⟨t, _, _, (fun he ↦ diff (distinct he)), h, k, same⟩

#print axioms pull
#print axioms obstruct
#print axioms force
#print axioms pair_only
#print axioms collision
end CoveredBases
