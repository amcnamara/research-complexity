import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Module.Pi
import Mathlib.LinearAlgebra.Span.Basic
import Mathlib.Algebra.Module.BigOperators
import Mathlib.Tactic.Ring

open Finset

namespace OneAnchor
open scoped Classical
noncomputable section

abbrev Cube (I : Type*) := I → Bool

variable {I E : Type*} [Fintype I] [DecidableEq I] [AddCommGroup E] [Module ℝ E]

def sign (b : Bool) : ℝ := if b then 1 else -1

def turn (i : I) (y : Cube I) : Cube I :=
  fun k => if k = i then !(y k) else y k

omit [Fintype I] in
theorem twice (i : I) (y : Cube I) : turn i (turn i y) = y := by
  funext k
  by_cases h : k = i <;> simp [turn, h]

/-- Its range is the full space of homogeneous linear functions. -/
def lin : (I → E) →ₗ[ℝ] (Cube I → E) where
  toFun c y := ∑ i, sign (y i) • c i
  map_add' c d := by
    ext y
    simp [smul_add, sum_add_distrib]
  map_smul' r c := by
    ext y
    simp only [Pi.smul_apply, RingHom.id_apply, smul_sum]
    exact sum_congr rfl (fun _ _ => smul_comm _ _ _)

def delta (y : Cube I) : (Cube I → E) →ₗ[ℝ] (I → E) where
  toFun f i := (sign (y i) / 2) • (f y - f (turn i y))
  map_add' f g := by
    ext i
    simp [add_sub_add_comm, smul_add]
  map_smul' a f := by
    ext i
    simp only [Pi.smul_apply, RingHom.id_apply, ← smul_sub]
    exact smul_comm _ _ _

theorem leftInverse (y : Cube I) (c : I → E) : delta y (lin c) = c := by
  funext i
  change (sign (y i)/2) • ((∑ j, sign (y j) • c j) -
    ∑ j, sign (turn i y j) • c j) = c i
  rw [← sum_sub_distrib, sum_eq_single i]
  · rw [← sub_smul, smul_smul]
    have unit : sign (y i)/2 * (sign (y i) - sign (turn i y i)) = 1 := by
      cases h : y i <;> simp [turn, sign, h] <;> ring
    rw [unit, one_smul]
  · intro k _ ne
    simp [turn, ne]
  · simp

def P (y : Cube I) : (Cube I → E) →ₗ[ℝ] (Cube I → E) :=
  lin.comp (delta y)

theorem lands (y : Cube I) (f : Cube I → E) : P y f ∈ LinearMap.range lin :=
  ⟨delta y f, rfl⟩

theorem fixes (y : Cube I) {f : Cube I → E} (hf : f ∈ LinearMap.range lin) :
    P y f = f := by
  obtain ⟨c, rfl⟩ := hf
  change lin (delta y (lin c)) = _
  rw [leftInverse]

/-- Only the signs in T may affect a nonlinear generator. -/
def localOn (T : Finset I) (f : Cube I → E) : Prop :=
  ∀ i ∉ T, ∀ y, f (turn i y) = f y

def allowed (T : Finset I) : Submodule ℝ (Cube I → E) :=
  Submodule.span ℝ {f | f ∈ LinearMap.range lin ∨ localOn T f}

/-- Outside T each difference coefficient is independent of the anchor. -/
theorem constantOff {T : Finset I} {f : Cube I → E} (hf : f ∈ allowed T)
    (i : I) (hi : i ∉ T) (y z : Cube I) : delta y f i = delta z f i := by
  induction hf using Submodule.span_induction with
  | mem f h =>
    rcases h with h | h
    · obtain ⟨c, rfl⟩ := h
      rw [leftInverse, leftInverse]
    · change localOn T f at h
      simp [delta, h i hi]
  | zero => simp
  | add f g _ _ ih jh => simp [ih, jh]
  | smul a f _ ih => simp [ih]

#print axioms leftInverse
#print axioms lands
#print axioms fixes
#print axioms constantOff

def active (f : Cube I → E) : Finset (Cube I) := univ.filter (fun y => f y ≠ 0)

/-- A coordinate with a constant nonzero difference certifies activity
at one of two neighboring vertices. Otherwise only T matters. -/
theorem cover (T : Finset I) (ht : T.Nonempty) {f : Cube I → E}
    (hf : f ∈ allowed T) :
    ∃ U : Finset I, U.card ≤ T.card ∧
      ∀ y : Cube I, P y f ≠ 0 → f y ≠ 0 ∨ ∃ i ∈ U, f (turn i y) ≠ 0 := by
  by_cases h : ∃ i ∉ T, ∃ z, delta z f i ≠ 0
  · obtain ⟨i, hi, z, ne⟩ := h
    refine ⟨{i}, by simpa using card_pos.mpr ht, ?_⟩
    intro y _
    by_cases nz : f y ≠ 0
    · exact Or.inl nz
    push_neg at nz
    refine Or.inr ⟨i, mem_singleton_self i, ?_⟩
    intro eq
    apply ne
    rw [constantOff hf i hi z y]
    simp [delta, eq, nz]
  · push_neg at h
    refine ⟨T, le_rfl, ?_⟩
    intro y hy
    by_contra none
    push_neg at none
    have vanish : delta y f = 0 := by
      funext i
      by_cases hi : i ∈ T
      · simp [delta, none.1, none.2 i hi]
      · exact h i hi y
    exact hy (show lin (delta y f) = 0 by rw [vanish, map_zero])

/-- The law is the same uniform anchor for every function. Count a
nonzero vector once and test whether the image vanishes identically. -/
theorem common (T : Finset I) (ht : T.Nonempty) (f : Cube I → E)
    (hf : f ∈ allowed T) :
    (univ.filter (fun y => P y f ≠ 0)).card ≤ (T.card + 1) * (active f).card := by
  obtain ⟨U, small, hit⟩ := cover T ht hf
  let B := fun i => (active f).image (turn i)
  have sub : (univ.filter (fun y => P y f ≠ 0)) ⊆ active f ∪ U.biUnion B := by
    intro y hy
    rcases hit y (mem_filter.mp hy).2 with nz | ⟨i, hi, nz⟩
    · exact mem_union_left _ (mem_filter.mpr ⟨mem_univ _, nz⟩)
    · exact mem_union_right _ (mem_biUnion.mpr ⟨i, hi, mem_image.mpr
        ⟨turn i y, mem_filter.mpr ⟨mem_univ _, nz⟩, twice i y⟩⟩)
  have bound : (U.biUnion B).card ≤ T.card * (active f).card := by
    calc
      _ ≤ ∑ i ∈ U, (B i).card := card_biUnion_le
      _ ≤ ∑ _i ∈ U, (active f).card := sum_le_sum fun _ _ => card_image_le
      _ = U.card * (active f).card := by rw [sum_const, smul_eq_mul]
      _ ≤ _ := Nat.mul_le_mul_right _ small
  apply (card_le_card sub).trans
  apply (card_union_le _ _).trans
  rw [Nat.add_mul, one_mul, add_comm]
  exact Nat.add_le_add_right bound _

#print axioms cover
#print axioms common

end
end OneAnchor
