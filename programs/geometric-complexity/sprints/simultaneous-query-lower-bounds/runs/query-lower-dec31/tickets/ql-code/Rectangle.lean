import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Projection
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Abel

namespace WordRelations

variable {U E V I : Type} [AddCommGroup U] [AddCommGroup E] [AddCommGroup V]
  [Module ℝ U] [Module ℝ E] [Module ℝ V]

/-- The i-th output column of an alternative dictionary is a linear
    map to row space. The output change at a word is a family of real
    linear functionals on the output tests. -/
theorem rectangle (D : I → E →ₗ[ℝ] V) (X Y T : U →ₗ[ℝ] E)
    (x y t : V) (a b c d : I → U →ₗ[ℝ] ℝ)
    (ind : ∀ r s w : ℝ, r • x + s • y + w • t = 0 → r = 0 ∧ s = 0 ∧ w = 0)
    (hx : ∀ i v, D i (X v) = a i v • x)
    (hy : ∀ i v, D i (Y v) = b i v • y)
    (ht : ∀ i v, D i (T v) = c i v • t)
    (hz : ∀ i v, D i (X v + Y v - T v) = d i v • (x + y - t)) :
    a = d ∧ b = d ∧ c = d := by
  have same (i : I) (v : U) := by
    have h := hz i v
    rw [map_sub, map_add, hx, hy, ht, smul_sub, smul_add] at h
    have rel : (a i v - d i v) • x + (b i v - d i v) • y +
        (d i v - c i v) • t = 0 := by
      rw [sub_smul, sub_smul, sub_smul]
      calc
        _ = (a i v • x + b i v • y - c i v • t) -
            (d i v • x + d i v • y - d i v • t) := by abel
        _ = 0 := sub_eq_zero.mpr h
    exact ind _ _ _ rel
  exact ⟨funext fun i => LinearMap.ext fun v => sub_eq_zero.mp (same i v).1,
         funext fun i => LinearMap.ext fun v => sub_eq_zero.mp (same i v).2.1,
         funext fun i => LinearMap.ext fun v => (sub_eq_zero.mp (same i v).2.2).symm⟩

/-- Grid line link, allowing negative coefficients. -/
theorem line (D : I → E →ₗ[ℝ] V) (X Y : U →ₗ[ℝ] E)
    (x y : V) (a b d : I → U →ₗ[ℝ] ℝ) (k : ℝ) (nz : k ≠ 0)
    (ind : ∀ r s : ℝ, r • x + s • y = 0 → r = 0 ∧ s = 0)
    (hx : ∀ i v, D i (X v) = a i v • x)
    (hy : ∀ i v, D i (Y v) = b i v • y)
    (hz : ∀ i v, D i (X v + k • Y v) = d i v • (x + k • y)) :
    a = d ∧ b = d := by
  have same (i : I) (v : U) := by
    have h := hz i v
    rw [map_add, map_smul, hx, hy, smul_add, smul_smul, smul_smul, mul_comm (d i v)] at h
    have rel : (a i v - d i v) • x + (k * b i v - k * d i v) • y = 0 := by
      rw [sub_smul, sub_smul]
      calc
        _ = (a i v • x + (k * b i v) • y) -
            (d i v • x + (k * d i v) • y) := by abel
        _ = 0 := sub_eq_zero.mpr h
    exact ind _ _ rel
  exact ⟨funext fun i => LinearMap.ext fun v => sub_eq_zero.mp (same i v).1,
         funext fun i => LinearMap.ext fun v =>
           mul_left_cancel₀ nz (sub_eq_zero.mp (same i v).2)⟩

/-- Apply to the span of each group of decoder images. Paying w word
    deletions per lost dimension buys invariance under fewer than w
    further deletions. -/
theorem stable {Q : Type} [FiniteDimensional ℝ E]
    (W : Finset Q → Submodule ℝ E) (mono : Monotone W)
    (G : Finset Q) (w : ℕ) :
    ∃ A ⊆ G, G.card - A.card ≤ w * Module.finrank ℝ (W G) ∧
      ∀ B ⊆ A, A.card - B.card < w → W B = W A := by
  classical
  let cost (S : Finset Q) := G.card - S.card + w * Module.finrank ℝ (W S)
  have self : G ∈ G.powerset := Finset.mem_powerset.mpr (Finset.Subset.refl G)
  obtain ⟨A,ha,best⟩ := Finset.exists_min_image G.powerset cost ⟨G,self⟩
  have sub := Finset.mem_powerset.mp ha
  refine ⟨A,sub,?_,?_⟩
  · have h := best G self
    unfold cost at h
    omega
  · intro B hB small
    apply Submodule.eq_of_le_of_finrank_le (mono hB)
    apply le_of_not_gt
    intro less
    have h := best B (Finset.mem_powerset.mpr (Finset.Subset.trans hB sub))
    have mult := Nat.mul_le_mul_left w (Nat.succ_le_of_lt less)
    rw [Nat.mul_succ] at mult
    unfold cost at h
    omega

#print axioms stable
#print axioms rectangle
#print axioms line
end WordRelations
