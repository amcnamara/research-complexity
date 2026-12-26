import Mathlib.Algebra.BigOperators.Field
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Max
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Weight of the directed cycles. N v lists all vertices beating v.
For u ∈ N v, exactly the vertices in N u \ N v complete u → v → w → u.
Each triangle is counted once per rotation before dividing by three. -/
noncomputable section
namespace Reciprocal
open Finset
variable {V : Type*} [DecidableEq V]

structure Tournament (V : Type*) where
  N : V → Finset V
  noLoop : ∀ v, v ∉ N v
  orient : ∀ u v, u ≠ v → (u ∈ N v ↔ v ∉ N u)

namespace Tournament
variable (T : Tournament V)

def d (u : V) : ℝ := (T.N u).card
def gap (v u : V) : ℝ := (T.N u \ T.N v).card
def inner (v u : V) : ℝ := (T.N u ∩ T.N v).card
def S (v : V) : ℝ := ∑ u ∈ T.N v, T.gap v u / (T.d u + 1)
def weight (v : V) : ℝ := T.S v / (T.d v + 1)^2

omit [DecidableEq V] in
theorem d_nonneg (u : V) : 0 ≤ T.d u := by unfold d; positivity

theorem gap_add (v u : V) : T.gap v u + T.inner v u = T.d u := by
  unfold gap inner d
  exact_mod_cast card_sdiff_add_card_inter (T.N u) (T.N v)

def edge (u z : V) : ℝ := if z ∈ T.N u then 1 else 0

theorem edge_sum (u z : V) :
    T.edge u z + T.edge z u = 1 - (if z = u then 1 else 0) := by
  by_cases h : z = u
  · simp [h, edge, T.noLoop]
  · by_cases a : z ∈ T.N u
    · simp [edge, a, h, (T.orient z u h).mp a]
    · have b : u ∈ T.N z := (T.orient u z (Ne.symm h)).mpr a
      simp [edge, a, h, b]

theorem count_inner (v : V) :
    ∑ u ∈ T.N v, T.inner v u = T.d v * (T.d v - 1) / 2 := by
  have rep (u : V) : T.inner v u = ∑ z ∈ T.N v, T.edge u z := by
    simp [edge, inner, sum_boole, filter_mem_eq_inter, inter_comm]
  have h : 2 * (∑ u ∈ T.N v, T.inner v u) = T.d v * (T.d v - 1) := by
    calc
      _ = ∑ u ∈ T.N v, ∑ z ∈ T.N v, (T.edge u z + T.edge z u) := by
        simp_rw [rep, sum_add_distrib, two_mul]
        rw [sum_comm (s := T.N v) (t := T.N v) (f := fun u z => T.edge z u)]
      _ = ∑ _u ∈ T.N v, (T.d v - 1) := by
        refine sum_congr rfl fun u hu => ?_
        simp [edge_sum, sum_sub_distrib, hu, d]
      _ = _ := by simp [d, mul_sub]
  linarith

def earlier [Fintype V] (v : V) := univ.filter fun u => T.d u < T.d v

theorem pointwise (v u : V) :
    1 - (if T.d u < T.d v then 1 else 0) - (T.inner v u + 1)/(T.d v + 1)
      ≤ T.gap v u / (T.d u + 1) := by
  have hu := T.d_nonneg u
  have hv := T.d_nonneg v
  have he : 0 ≤ T.inner v u := by unfold inner; positivity
  have hg : 0 ≤ T.gap v u := by unfold gap; positivity
  split_ifs with h
  · rw [sub_self, zero_sub]
    exact (neg_nonpos.mpr (by positivity)).trans (by positivity)
  · rw [sub_zero]
    calc
      _ ≤ 1 - (T.inner v u + 1)/(T.d u + 1) :=
        sub_le_sub_left (div_le_div_of_nonneg_left (show 0 ≤ T.inner v u + 1 by positivity)
          (show 0 < T.d v + 1 by positivity) (add_le_add (le_of_not_gt h) le_rfl)) 1
      _ = _ := by
        field_simp
        linarith [T.gap_add v u]

variable [Fintype V]

theorem vertex (v : V) :
    T.d v / 2 - (T.earlier v).card ≤ T.S v := by
  have hcnt : (∑ u ∈ T.N v, if T.d u < T.d v then (1:ℝ) else 0)
      ≤ ((T.earlier v).card : ℝ) := by
    rw [sum_boole]
    exact_mod_cast card_le_card (filter_subset_filter _ (subset_univ (T.N v)))
  have h := sum_le_sum (s := T.N v) (fun u _ => T.pointwise v u)
  rw [sum_sub_distrib, sum_sub_distrib, ← sum_div, sum_add_distrib,
    T.count_inner, sum_const, nsmul_eq_mul, mul_one] at h
  have den : (T.d v * (T.d v - 1) / 2 + T.d v) / (T.d v + 1) = T.d v / 2 := by
    have hn := T.d_nonneg v
    field_simp
    ring
  rw [show ((T.N v).card : ℝ) = T.d v from rfl] at h
  rw [den] at h
  unfold S
  linarith

omit [Fintype V] in
theorem weight_nonneg (v : V) : 0 ≤ T.weight v := by
  unfold weight S gap d
  positivity

theorem good_weight (v : V) (h : 4 * ((T.earlier v).card : ℝ) ≤ T.d v)
    (pos : 1 ≤ T.d v) :
    1 / (8 * (T.d v + 1)) ≤ T.weight v := by
  unfold weight
  rw [div_le_div_iff₀ (by positivity) (by positivity)]
  have bound : T.d v + 1 ≤ 8 * T.S v := by linarith [T.vertex v]
  nlinarith only [mul_le_mul_of_nonneg_right bound
    (show 0 ≤ T.d v + 1 by positivity)]

omit [DecidableEq V] in
/-- Find a nonempty low-loss group without choosing an ordering on ties. -/
theorem good_group [Nonempty V] :
    ∃ A : Finset V, A.Nonempty ∧
      ∀ v ∈ A, 4 * ((T.earlier v).card : ℝ) ≤ T.d v ∧
        T.d v + 1 ≤ 4 * (A.card : ℝ) := by
  let bad := univ.filter fun u => T.d u < 4 * ((T.earlier u).card : ℝ)
  by_cases bh : bad.Nonempty
  · obtain ⟨u, hu, low⟩ := exists_min_image bad T.d bh
    have strict := (mem_filter.mp hu).2
    have limit : T.d u + 1 ≤ 4 * ((T.earlier u).card : ℝ) := by
      unfold d at strict ⊢
      have h' : (T.N u).card < 4 * (T.earlier u).card := by exact_mod_cast strict
      exact_mod_cast Nat.succ_le_of_lt h'
    refine ⟨T.earlier u, card_pos.mp ?_, ?_⟩
    · have h' : 0 < ((T.earlier u).card : ℝ) := by linarith [T.d_nonneg u]
      exact_mod_cast h'
    · intro v hv
      have less := (mem_filter.mp hv).2
      constructor
      · by_contra! h
        exact (not_le.mpr less) (low v (mem_filter.mpr ⟨mem_univ _, h⟩))
      · linarith
  · refine ⟨univ, univ_nonempty, ?_⟩
    intro v hv
    constructor
    · by_contra! h
      exact bh ⟨v, mem_filter.mpr ⟨hv,h⟩⟩
    · have hn : (1:ℝ) ≤ ((univ : Finset V).card : ℝ) := by
        exact_mod_cast (card_pos.mpr (univ_nonempty : (univ : Finset V).Nonempty))
      have hc : T.d v ≤ ((univ : Finset V).card : ℝ) := by
        unfold d
        exact_mod_cast card_le_card (subset_univ (T.N v))
      linarith

/-- In fact the argument with strict counts gives 1/96 after taking
one of the three rotations. This implies the 1/216 used in (10). -/
theorem winnerless [Nonempty V] (none : ∀ v, (T.N v).Nonempty) :
    (1:ℝ)/96 ≤ (∑ v, T.weight v) / 3 := by
  obtain ⟨A, ne, group⟩ := T.good_group
  have pos : 0 < (A.card : ℝ) := by exact_mod_cast card_pos.mpr ne
  have each (v : V) (hv : v ∈ A) :
      1 / (8 * (4 * (A.card : ℝ))) ≤ T.weight v := by
    obtain ⟨ok, cap⟩ := group v hv
    have hd : 1 ≤ T.d v := by
      unfold d
      exact_mod_cast card_pos.mpr (none v)
    exact (div_le_div_of_nonneg_left (by norm_num)
      (show 0 < 8 * (T.d v + 1) by positivity)
      (mul_le_mul_of_nonneg_left cap (by norm_num))).trans (T.good_weight v ok hd)
  have total : (1:ℝ)/32 ≤ ∑ v, T.weight v := by
    calc
      _ = ∑ _v ∈ A, 1 / (8 * (4 * (A.card : ℝ))) := by
        rw [sum_const, nsmul_eq_mul]
        field_simp
        ring
      _ ≤ ∑ v ∈ A, T.weight v := sum_le_sum each
      _ ≤ _ := sum_le_sum_of_subset_of_nonneg (subset_univ _) fun v _ _ =>
        T.weight_nonneg v
  linarith

#print axioms winnerless

end Tournament
end Reciprocal
