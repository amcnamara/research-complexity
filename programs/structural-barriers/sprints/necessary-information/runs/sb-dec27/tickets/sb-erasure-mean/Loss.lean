import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Pi
import Mathlib.Tactic.FieldSimp

/-! A local loss requires a minimal inconsistent family of linear conditions. -/
namespace MeanLoss
open Finset LinearMap
variable {F V I : Type} [Field F] [Fintype F] [AddCommGroup V] [Module F V] [Fintype I]

/-- Over the binary field a nonzero sum of coefficients is an odd support. -/
theorem witness (f : V →ₗ[F] (I → F)) (h : (1 : I → F) ∉ range f) :
    ∃ s : Finset I, ∃ c : I → F, (∀ i ∈ s, c i ≠ 0) ∧
      (∑ i ∈ s, c i) ≠ 0 ∧ (∀ y, ∑ i ∈ s, c i * f y i = 0) ∧
      (∀ t : Finset I, t ⊂ s → ∀ b : I → F, (∀ i ∈ t, b i ≠ 0) →
        t.Nonempty → ∃ y, ∑ i ∈ t, b i * f y i ≠ 0) := by
  classical
  obtain ⟨φ, ne, van⟩ := Submodule.exists_dual_map_eq_bot_of_nmem h inferInstance
  let a (i : I) := φ (Pi.single i 1)
  have formula (x : I → F) : ∑ i, a i * x i = φ x := by
    have rep : ∑ i, x i • (Pi.single i (1:F) : I → F) = x := by
      ext j
      simp [Finset.sum_apply, Pi.single_apply]
    conv => rhs; rw [← rep, map_sum]
    simp [a, mul_comm]
  let good (c : I → F) := (∑ i, c i) ≠ 0 ∧ ∀ y, ∑ i, c i * f y i = 0
  let supp (c : I → F) := univ.filter fun i => c i ≠ 0
  have ga : good a := by
    constructor
    · simpa using (show (∑ i, a i * (1 : I → F) i) ≠ 0 by rw [formula]; exact ne)
    · intro y
      rw [formula]
      have hy : φ (f y) ∈ (range f).map φ := Submodule.mem_map.mpr
        ⟨f y, mem_range_self f y, rfl⟩
      rwa [van,Submodule.mem_bot] at hy
  let family := univ.filter good
  obtain ⟨c,mem,minimal⟩ := exists_min_image family
    (fun c => (supp c).card) ⟨a,mem_filter.mpr ⟨mem_univ _,ga⟩⟩
  have gc := (mem_filter.mp mem).2
  have small (b : I → F) (hb : good b) := minimal b (mem_filter.mpr ⟨mem_univ _,hb⟩)
  have outside (i : I) (_ : i ∈ univ) (h : i ∉ supp c) : c i = 0 := by
    by_contra hi
    exact h (mem_filter.mpr ⟨mem_univ _,hi⟩)
  refine ⟨supp c,c,fun _ hi => (mem_filter.mp hi).2, ?_, ?_, ?_⟩
  · rw [sum_subset (subset_univ _) outside]
    exact gc.1
  · intro y
    rw [sum_subset (subset_univ _) (fun i hi ho => by rw [outside i hi ho,zero_mul])]
    exact gc.2 y
  intro t ht b nonzero ht0
  by_contra! dep
  let d (i : I) := if i ∈ t then b i else 0
  have dz (y : V) : ∑ i, d i * f y i = 0 := by
    simpa [d, ite_mul, ← sum_filter] using dep y
  have ds : supp d = t := by
    ext i
    by_cases hi : i ∈ t
    · simp [d, supp,hi,nonzero i hi]
    · simp [d,supp,hi]
  have sum0 : ∑ i, d i = 0 := by
    by_contra hn
    have ge := small d (show good d from ⟨hn,dz⟩)
    rw [ds] at ge
    exact (not_lt.mpr ge) (card_lt_card ht)
  obtain ⟨j,hj⟩ := ht0
  let k := c j / d j
  let e (i : I) := c i - k * d i
  have eg : good e := by
    constructor
    · simp only [e, sum_sub_distrib, ← mul_sum, sum0, mul_zero,sub_zero]
      exact gc.1
    · intro y
      simp only [e, sub_mul, mul_assoc, sum_sub_distrib, ← mul_sum, dz y,
        gc.2 y, mul_zero, sub_zero]
  apply (not_lt.mpr (small e eg))
  apply card_lt_card
  constructor
  · intro i hi
    by_contra no
    have nt : i ∉ t := fun h => no (ht.1 h)
    exact (mem_filter.mp hi).2 (by simp [e,d,nt,outside i (mem_univ _) no])
  · intro hs
    have nz : d j ≠ 0 := by simp [d,hj,nonzero j hj]
    exact (mem_filter.mp (hs (ht.1 hj))).2 (by simp [e,k,div_mul_cancel₀ _ nz])

#print axioms witness
end MeanLoss
