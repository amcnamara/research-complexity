import Mathlib.GroupTheory.CosetCover
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- A pointwise extraction need not be locally constant. One perturbation
   forces every list realizing it to realize the entire query space. -/
namespace SlqCheck

noncomputable section

abbrev Vec (u : ℕ) := Fin u → ℝ
abbrev Mat (u : ℕ) := Fin u → Vec u
abbrev Query (u : ℕ) := Fin u → Fin (u ^ 4)
abbrev Index (u : ℕ) := Fin (u ^ 3)
variable {u : ℕ}

def legal (v : Vec u) : Prop := ∑ i, |v i| < 1

def outer (a : Query u) : Vec u →ₗ[ℝ] Mat u where
  toFun v i j := ((a i).val : ℝ) * v j
  map_add' v w := by ext; simp [mul_add]
  map_smul' c v := by ext; simp [mul_left_comm]

def selected (D : Index u → Mat u) (s : Finset (Index u)) : Submodule ℝ (Mat u) :=
  Submodule.span ℝ (D '' (s : Set (Index u)))

theorem shrink (v : Vec u) : ∃ c : ℝ, c ≠ 0 ∧ legal (c • v) := by
  let r := ∑ i, |v i|
  have hr : 0 ≤ r := Finset.sum_nonneg fun _ _ => abs_nonneg _
  have hp : 0 < r + 1 := by linarith
  refine ⟨(r + 1)⁻¹, (inv_pos.mpr hp).ne', ?_⟩
  unfold legal
  simp only [Pi.smul_apply, smul_eq_mul, abs_mul, abs_of_pos (inv_pos.mpr hp),
    ← Finset.mul_sum]
  exact (inv_mul_lt_iff₀ hp).mpr (by change r < (r + 1) * 1; linarith)

theorem decisive (D : Index u → Mat u) (a : Query u) :
    ∃ v : Vec u, legal v ∧ ∀ s, outer a v ∈ selected D s →
      ∀ z, outer a z ∈ selected D s := by
  classical
  letI : Infinite ℝ := Infinite.of_injective (fun n : ℕ => (n : ℝ)) Nat.cast_injective
  let P := fun s => (selected D s).comap (outer a)
  let Bad := {s : Finset (Index u) // P s ≠ ⊤}
  have h : (⋃ i : Bad, (P i.val : Set (Vec u))) ≠ Set.univ := by
    intro hc
    obtain ⟨i, hi⟩ := Subspace.exists_eq_top_of_iUnion_eq_univ (p := fun i : Bad => P i.val) hc
    exact i.property hi
  obtain ⟨w, hw⟩ := (Set.ne_univ_iff_exists_not_mem _).mp h
  obtain ⟨c, hc, hv⟩ := shrink w
  refine ⟨c • w, hv, fun s hs z => ?_⟩
  change z ∈ P s
  by_cases ht : P s = ⊤
  · rw [ht]; exact Submodule.mem_top
  · exfalso
    apply hw
    apply Set.mem_iUnion.mpr
    refine ⟨⟨s, ht⟩, ?_⟩
    change w ∈ P s
    have hm : c • w ∈ P s := hs
    simpa only [inv_smul_smul₀ hc] using (P s).smul_mem c⁻¹ hm

/-- A numerical lower bound in the joint query model. -/
def queryBound (u t : ℕ) : Prop :=
  ∀ D : Index u → Mat u, ∃ a : Query u, ∀ s : Finset (Index u),
    (∀ z, outer a z ∈ selected D s) → t ≤ s.card

/-- The price-specific lists can initially depend on *both* a and v.
    M and N are the minimum costs before and after dropping the register.
    The dictionary is chosen before either a or v. -/
def pointwise (u M N : ℕ) : Prop :=
  ∃ D : Index u → Mat u, ∀ (a : Query u) (v : Vec u), legal v →
    ∃ s : Finset (Index u), outer a v ∈ selected D s ∧ N + s.card ≤ M

theorem dropCost {t M N : ℕ} (ht : queryBound u t) (hp : pointwise u M N) :
    N + t ≤ M := by
  obtain ⟨D, pay⟩ := hp
  obtain ⟨a, hard⟩ := ht D
  obtain ⟨v, hv, force⟩ := decisive D a
  obtain ⟨s, hs, hc⟩ := pay a v hv
  exact (Nat.add_le_add_left (hard s (force s hs)) N).trans hc

/-- H j is the minimum at length n - j*r. No compatibility between
    dictionaries at distinct j is assumed. The large-cost case uses no step. -/
theorem chain {t b : ℕ} (H : ℕ → ℕ) (ht : queryBound u t)
    (hcap : t ≤ u ^ 2) (hb : 2 * b ≤ u)
    (step : ∀ j, j < b → 2 * H j ≤ u ^ 3 → pointwise u (H j) (H (j + 1))) :
    b * t ≤ H 0 := by
  by_cases h0 : 2 * H 0 ≤ u ^ 3
  · have saved (j : ℕ) (hj : j ≤ b) : H j + j * t ≤ H 0 := by
      induction j with
      | zero => simp
      | succ j ih =>
        have prev := ih (by omega)
        have next := dropCost ht (step j hj (by omega))
        rw [Nat.succ_mul]
        omega
    have := saved b le_rfl
    omega
  · have cheap : 2 * (b * t) ≤ u ^ 3 := by
      rw [← mul_assoc, show u ^ 3 = u * u ^ 2 by ring]
      exact Nat.mul_le_mul hb hcap
    omega

#print axioms shrink
#print axioms decisive
#print axioms dropCost
#print axioms chain
end
end SlqCheck
