import Mathlib.Data.Fintype.EquivFin
import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Prod
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Rat.Cast.Order
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Nested exceptional domains and ambient first-hit weights.
The decision-list moment inequalities are explicit hypotheses. -/

namespace Localize
open Finset
variable {Ω : Type} [Fintype Ω]

def mass (s : Finset Ω) : ℚ := (s.card : ℚ) * (Fintype.card Ω : ℚ)⁻¹

lemma nonneg (s : Finset Ω) : 0 ≤ mass s := mul_nonneg (Nat.cast_nonneg _) (inv_nonneg.mpr (Nat.cast_nonneg _))

lemma mono {s t : Finset Ω} (h : s ⊆ t) : mass s ≤ mass t := by
  unfold mass
  exact mul_le_mul_of_nonneg_right (by exact_mod_cast card_le_card h) (inv_nonneg.mpr (Nat.cast_nonneg _))

lemma one [Nonempty Ω] : mass (univ : Finset Ω) = 1 := by
  have pos : 0 < (Fintype.card Ω : ℚ) := by exact_mod_cast Fintype.card_pos
  simp [mass, mul_inv_cancel₀ pos.ne']

lemma has_point {s : Finset Ω} (h : 0 < mass s) : s.Nonempty := by
  by_contra hn
  rw [not_nonempty_iff_eq_empty.mp hn] at h
  simp [mass] at h

variable [DecidableEq Ω]

lemma subadd (s t : Finset Ω) : mass s ≤ mass (s \ t) + mass t := by
  have h : mass (s \ t) + mass (s ∩ t) = mass s := by
    unfold mass
    rw [← add_mul, ← Nat.cast_add, card_sdiff_add_card_inter]
  exact h.ge.trans (add_le_add le_rfl (mono inter_subset_right))

lemma many {ι : Type} [Fintype ι] (T : ι → Finset Ω) :
    mass (univ.biUnion T) ≤ ∑ i, mass (T i) := by
  unfold mass
  rw [← sum_mul]
  apply mul_le_mul_of_nonneg_right _ (inv_nonneg.mpr (Nat.cast_nonneg _))
  exact_mod_cast (card_biUnion_le : (univ.biUnion T).card ≤ ∑ i, (T i).card)

variable {s t : ℕ}

def first (C : Fin s → Finset Ω) (i : Fin s) : Finset Ω :=
  (C i).filter fun y => ∀ j : Fin s, y ∈ C j → i ≤ j

/-- Specialization of the two Lovett–Wu–Zhang inequalities to a class
of cylinder tests. No condition is imposed on the later domains. -/
def Moment (small : Finset Ω → Prop) (t : ℕ) : Prop :=
  ∀ {s : ℕ} (C : Fin s → Finset Ω), (∀ i, small (C i)) →
    ∃ q : Fin s → ℚ, (∀ i, 0 ≤ q i) ∧
      (∀ i, mass (first C i)^2 ≤ q i ^ 3) ∧ ∑ i, q i ≤ 8^t

theorem nested (C V : Fin s → Finset Ω)
    (ordered : ∀ i j, i ≤ j → V j ⊆ V i)
    {h : ℚ} (hh : 0 ≤ h) (tiny : ∀ i, mass (V i ∩ C i) ≤ h^3)
    (q : Fin s → ℚ) (hq : ∀ i, 0 ≤ q i)
    (hits : ∀ i, mass (first C i)^2 ≤ q i ^ 3) :
    mass (univ.biUnion fun i => V i ∩ C i) ≤ (∑ i, q i) * h := by
  have sub : (univ.biUnion fun i => V i ∩ C i) ⊆
      (univ.biUnion fun i => V i ∩ first C i) := by
    intro y hy
    obtain ⟨j, _, hj⟩ := mem_biUnion.mp hy
    obtain ⟨yV,yC⟩ := mem_inter.mp hj
    let M := univ.filter fun i => y ∈ C i
    have mj : j ∈ M := mem_filter.mpr ⟨mem_univ _,yC⟩
    let i := M.min' ⟨j,mj⟩
    refine mem_biUnion.mpr ⟨i,mem_univ _,mem_inter.mpr ⟨ordered i j (min'_le _ _ mj) yV,?_⟩⟩
    exact mem_filter.mpr ⟨(mem_filter.mp (min'_mem M ⟨j,mj⟩)).2,
      fun a ha => min'_le M a (mem_filter.mpr ⟨mem_univ _,ha⟩)⟩
  apply (mono sub).trans
  apply (many _).trans
  rw [sum_mul]
  apply sum_le_sum
  intro i _
  have h₁ : mass (V i ∩ first C i) ≤ mass (first C i) := mono inter_subset_right
  have h₂ : mass (V i ∩ first C i) ≤ h^3 := by
    refine (mono ?_).trans (tiny i)
    intro y hy
    exact mem_inter.mpr ⟨(mem_inter.mp hy).1, (mem_filter.mp (mem_inter.mp hy).2).1⟩
  apply le_of_pow_le_pow_left₀ (by decide : 3 ≠ (0 : ℕ)) (mul_nonneg (hq i) hh)
  rw [mul_pow, show mass (V i ∩ first C i)^3 =
    mass (V i ∩ first C i)^2 * mass (V i ∩ first C i) from pow_succ _ 2]
  exact mul_le_mul ((pow_le_pow_left₀ (nonneg _) h₁ 2).trans (hits i)) h₂
    (nonneg _) (pow_nonneg (hq i) _)

/-- One column deletion works for every test, including those chosen
much later by the simulation. Densities use the ambient cube. -/
theorem clean {small : Finset Ω → Prop} (law : Moment small t)
    (V : Finset Ω) {h : ℚ} (hh : 0 ≤ h) :
    ∃ E : Finset Ω, mass E ≤ 8^t*h ∧
      ∀ C, small C → ∀ y, y ∈ V → y ∈ C → y ∉ E → h^3 ≤ mass (V ∩ C) := by
  classical
  let bad := (univ : Finset (Finset Ω)).filter (fun C => small C ∧ mass (V ∩ C) < h^3)
  let f := (Fintype.equivFin ↥bad).symm
  let C := fun i => (f i).val
  have spec (i) : small (C i) ∧ mass (V ∩ C i) < h^3 :=
    (mem_filter.mp (f i).property).2
  obtain ⟨q,hq,hits,total⟩ := law C (fun i => (spec i).1)
  refine ⟨univ.biUnion (fun i => V ∩ C i),
    (nested C (fun _ => V) (fun _ _ _ => Subset.rfl) hh
      (fun i => (spec i).2.le) q hq hits).trans (mul_le_mul_of_nonneg_right total hh),?_⟩
  intro T hT y hy hyT hn
  by_contra! lt
  have u : T ∈ bad := mem_filter.mpr ⟨mem_univ _,hT,lt⟩
  obtain ⟨i,hi⟩ := f.surjective ⟨T,u⟩
  exact hn (mem_biUnion.mpr ⟨i,mem_univ _,mem_inter.mpr ⟨hy, by simpa [C,hi]⟩⟩)

#print axioms nested
#print axioms clean
end Localize
