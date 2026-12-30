import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators

namespace AlignedColumns

/-- On a given right direction, D is the union of exceptional labels and
the labels used by blocks of rank at least two. Each active rank-one
block needs just its own bit. No consistency across gates is required
except the common ternary record at each individual physical label. -/
theorem groupCode {A G J : Type*} [Fintype A] [Fintype J]
    (D : Finset G) (z : A → ℝ) (hz : Function.Injective z)
    (tag : A → G → Fin 3) (u v : A → G → ℝ × ℝ)
    (wt : G → ℝ × ℝ) (x y : A → J → ℝ)
    (hu : ∀ a g, tag a g ≠ 1 → (u a g).1 = 0)
    (hu' : ∀ a g, tag a g ≠ 2 → (u a g).2 = 0)
    (hv : ∀ a g, tag a g = 1 → (v a g).1 = 0)
    (hv' : ∀ a g, tag a g = 2 → (v a g).2 = 0)
    (sep : ∀ a j, x a j * y a j = 0)
    (eqn : ∀ a b, z a - z b =
      (∑ g ∈ D, ((wt g).1 * ((u a g).1 * (v b g).1) +
                 (wt g).2 * ((u a g).2 * (v b g).2))) +
      ∑ j, x a j * y b j) :
    Fintype.card A ≤ 3 ^ D.card * 2 ^ Fintype.card J := by
  classical
  let code : A → (↥D → Fin 3) × (J → Bool) :=
    fun a => (fun g => tag a g, fun j => decide (x a j = 0))
  have inj : Function.Injective code := by
    intro a b hab
    apply hz
    apply sub_eq_zero.mp
    rw [eqn]
    have h1 : ∀ g ∈ D, (wt g).1 * ((u a g).1 * (v b g).1) +
         (wt g).2 * ((u a g).2 * (v b g).2) = 0 := by
      intro g hg
      have ht : tag a g = tag b g := congrFun (congrArg Prod.fst hab) ⟨g, hg⟩
      have p : (u a g).1 * (v b g).1 = 0 := by
        by_cases h : tag a g = 1
        · rw [hv b g (ht.symm.trans h), mul_zero]
        · rw [hu a g h, zero_mul]
      have n : (u a g).2 * (v b g).2 = 0 := by
        by_cases h : tag a g = 2
        · rw [hv' b g (ht.symm.trans h), mul_zero]
        · rw [hu' a g h, zero_mul]
      rw [p, n, mul_zero, mul_zero, add_zero]
    have h2 : ∀ j ∈ Finset.univ, x a j * y b j = 0 := by
      intro j _
      have h : decide (x a j = 0) = decide (x b j = 0) :=
        congrFun (congrArg Prod.snd hab) j
      by_cases ha : x a j = 0
      · exact mul_eq_zero_of_left ha _
      · have hb : x b j ≠ 0 := by
          intro hb
          simp [ha, hb] at h
        exact mul_eq_zero_of_right _ ((mul_eq_zero.mp (sep b j)).resolve_left hb)
    rw [Finset.sum_eq_zero h1, Finset.sum_eq_zero h2, add_zero]
  simpa [Fintype.card_prod, Fintype.card_fun] using Fintype.card_le_of_injective code inj

#print axioms groupCode
end AlignedColumns
