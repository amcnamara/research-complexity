import Mathlib.LinearAlgebra.Dimension.Finite
import Mathlib.LinearAlgebra.LinearIndependent.Lemmas
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Field.ZMod

/-! Local coefficient changes. The label type E can index either cells or
source edges. In the latter case use one test per address on an edge. -/
namespace DenseLift
open Finset Submodule

variable {E H X V : Type*} [AddCommGroup V] [Module (ZMod 2) V]

/-- At most b labels are needed per independent local change. No sparsity
of an a priori basis of the ambient space is needed. -/
theorem cover_changes [Finite V] [Module.Finite (ZMod 2) V] {J : Type*}
    (read : E → J → V →ₗ[ZMod 2] ZMod 2)
    (changes : Set V) (b : ℕ)
    (small : ∀ v ∈ changes, ∃ s : Finset E, s.card ≤ b ∧
      ∀ e ∉ s, ∀ j, read e j v = 0) :
    ∃ Q : Finset E, Q.card ≤ Module.finrank (ZMod 2) V * b ∧
      ∀ v ∈ span (ZMod 2) changes, ∀ e ∉ Q, ∀ j, read e j v = 0 := by
  classical
  obtain ⟨B, sub, same, ind⟩ := exists_linearIndependent (ZMod 2) changes
  letI := Fintype.ofFinite B
  choose s size outside using fun v : B => small v.val (sub v.property)
  refine ⟨univ.biUnion s, ?_, ?_⟩
  · have lim := card_biUnion_le_card_mul univ s b (fun v _ => size v)
    rw [card_univ] at lim
    exact lim.trans (Nat.mul_le_mul_right b ind.fintype_card_le_finrank)
  · intro v hv e he j
    rw [← same] at hv
    have ker : span (ZMod 2) B ≤ LinearMap.ker (read e j) := by
      apply span_le.mpr
      intro w hw
      have h : e ∉ s ⟨w, hw⟩ :=
        fun hin => he (mem_biUnion.mpr ⟨⟨w, hw⟩, mem_univ _, hin⟩)
      exact LinearMap.mem_ker.mpr (outside ⟨w, hw⟩ e h j)
    exact LinearMap.mem_ker.mp (ker hv)

/-- A change at a cubic vertex is covered by the change in the decoded
star and the marks of its incident sparse differences. -/
theorem local_cover (incident : Finset H) (cubic : incident.card ≤ 3)
    (marks : H → Finset E) (k : ℕ) (sparse : ∀ h, (marks h).card ≤ 2*k)
    (answer : Finset E) (few : answer.card ≤ 3)
    (dense : E → ZMod 2)
    (cancel : ∀ e ∉ answer, (∀ h ∈ incident, e ∉ marks h) → dense e = 0) :
    ∃ t : Finset E, t.card ≤ 6*k+3 ∧ ∀ e ∉ t, dense e = 0 := by
  classical
  refine ⟨answer ∪ incident.biUnion marks, ?_, ?_⟩
  · have h := (card_biUnion_le_card_mul incident marks (2*k) (fun i _ => sparse i)).trans
      (Nat.mul_le_mul_right (2*k) cubic)
    have u := card_union_le answer (incident.biUnion marks)
    omega
  · intro e absent
    exact cancel e (fun bad => absent (mem_union_left _ bad))
      (fun h hh bad => absent (mem_union_right _ (mem_biUnion.mpr ⟨h,hh,bad⟩)))

/-- Replacing each dense part by its value in a reference row preserves
the selected sum at a retained cell whenever its aggregate is constant. -/
theorem freeze (incident : Finset H) (fixed sparse dense : H → ZMod 2)
    (flag : X → H → ZMod 2) (x y : X)
    (constant : ∑ h ∈ incident, (flag x h - flag y h) * dense h = 0) :
    ∑ h ∈ incident, (fixed h + flag x h * (sparse h + dense h)) =
    ∑ h ∈ incident, (fixed h + flag x h * sparse h + flag y h * dense h) := by
  simp only [sub_mul, sum_sub_distrib, sub_eq_zero] at constant
  simp only [mul_add, ← add_assoc, sum_add_distrib, constant]

#print axioms cover_changes
#print axioms local_cover
#print axioms freeze

end DenseLift
