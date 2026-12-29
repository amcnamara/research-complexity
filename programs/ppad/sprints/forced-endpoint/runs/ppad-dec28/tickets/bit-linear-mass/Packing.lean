import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
Finite rounding and summation in packing.md. "sites" is the support away
from the marked set. A, B, D in keepCongr are sets of sites. Coefficients
and moments in widePrice need only be indexed by the full-pair frequencies
in the translated support. There is no bound on a discarded moment.
-/
namespace WindowPacking
open Finset

variable {X I W : Type*} [DecidableEq X]

noncomputable def keep (P A : Finset X) : ℝ :=
  if Disjoint P A then 1 else 0

lemma keepCongr {P A B D : Finset X} (h : Disjoint P D)
    (agree : ∀ x ∉ D, x ∈ A ↔ x ∈ B) : keep P A = keep P B := by
  have eq : Disjoint P A ↔ Disjoint P B := by
    simp only [Finset.disjoint_left]
    exact ⟨fun hA x hx hb => hA hx ((agree x (Finset.disjoint_left.mp h hx)).mpr hb),
      fun hB x hx ha => hB hx ((agree x (Finset.disjoint_left.mp h hx)).mp ha)⟩
  simp only [keep, eq]

/-- For any two possible representatives of a frequency, even on a tie. -/
theorem flat {V : Type*} (U : Set (X → V)) (J P : Finset X) (t : ℕ) (zero : V)
    (marked : ∀ u ∈ U, ∀ v ∈ U, ∀ L : Finset X, L.card ≤ 2*t →
      (∀ x ∉ L, u x = v x) → ∀ x ∉ J, u x = v x)
    {w u v : X → V} (hu : u ∈ U) (hv : v ∈ U) {E F : Finset X}
    (he : E.card ≤ t) (hf : F.card ≤ t)
    (hu' : ∀ x ∉ E, u x = w x) (hv' : ∀ x ∉ F, v x = w x) :
    (∀ x ∈ P \ J, u x = zero) ↔ (∀ x ∈ P \ J, v x = zero) := by
  have bound : (E ∪ F).card ≤ 2*t := by
    have := card_union_le E F
    omega
  have agree : ∀ x ∉ J, u x = v x := by
    apply marked u hu v hv (E ∪ F) bound
    intro x hx
    simp only [mem_union, not_or] at hx
    exact (hu' x hx.1).trans (hv' x hx.2).symm
  exact ⟨fun h x hx => (agree x (mem_sdiff.mp hx).2).symm.trans (h x hx),
    fun h x hx => (agree x (mem_sdiff.mp hx).2).trans (h x hx)⟩

/-- A sum supported on sets meeting D pays for at most D.card indices. -/
theorem pay (idx : Finset I) (P : I → Finset X)
    (disj : Set.PairwiseDisjoint (idx : Set I) P) (D : Finset X)
    (cost : I → ℝ) (m : ℝ) (hm : 0 ≤ m)
    (outside : ∀ j ∈ idx, Disjoint (P j) D → cost j = 0)
    (price : ∀ j ∈ idx, cost j ≤ m) :
    (∑ j ∈ idx, cost j) ≤ D.card * m := by
  classical
  let hit := idx.filter (fun j => ¬ Disjoint (P j) D)
  have sub : hit ⊆ idx := filter_subset _ _
  have hd : Set.PairwiseDisjoint (hit : Set I) (fun j => P j ∩ D) := by
    intro i hi j hj hij
    exact Disjoint.mono inter_subset_left inter_subset_left (disj (sub hi) (sub hj) hij)
  have hs : hit.biUnion (fun j => P j ∩ D) ⊆ D := by
    intro x hx
    obtain ⟨j, _, h⟩ := mem_biUnion.mp hx
    exact (mem_inter.mp h).2
  have cnt : hit.card ≤ D.card := by
    apply le_trans _ (card_le_card hs)
    rw [card_biUnion hd]
    calc
      hit.card = ∑ _j ∈ hit, (1:ℕ) := by simp
      _ ≤ _ := by
        refine sum_le_sum fun j hj => ?_
        obtain ⟨x, h1, h2⟩ := Finset.not_disjoint_iff.mp (mem_filter.mp hj).2
        exact card_pos.mpr ⟨x, mem_inter.mpr ⟨h1,h2⟩⟩
  have reduce : (∑ j ∈ hit, cost j) = ∑ j ∈ idx, cost j := by
    apply sum_subset sub
    intro j hj hj'
    exact outside j hj (by_contra fun hd' => hj' (mem_filter.mpr ⟨hj,hd'⟩))
  rw [← reduce]
  calc
    _ ≤ ∑ _j ∈ hit, m := sum_le_sum fun j hj => price j (sub hj)
    _ = (hit.card : ℝ)*m := by rw [sum_const, nsmul_eq_mul]
    _ ≤ _ := mul_le_mul_of_nonneg_right (Nat.cast_le.mpr cnt) hm

/-- The subtraction in (3) and the summed price in (4). -/
theorem widePrice (idx : Finset I) (P : I → Finset X)
    (disj : Set.PairwiseDisjoint (idx : Set I) P)
    (freq : Finset W) (L u : Finset X) (t : ℕ)
    (sites rounded E : W → Finset X)
    (support : ∀ w ∈ freq, ∀ x ∉ L, x ∈ sites w ↔ x ∈ u)
    (changed : ∀ w ∈ freq, ∀ x ∉ E w, x ∈ rounded w ↔ x ∈ sites w)
    (small : ∀ w ∈ freq, (E w).card ≤ t)
    (a : W → ℝ) (ρ : I → W → ℝ)
    (exterior : ∀ j ∈ idx, Disjoint (P j) L → ∑ w ∈ freq, a w * ρ j w = 0)
    (moment : ∀ j ∈ idx, ∀ w ∈ freq,
      Disjoint (P j) (rounded w) ∨ Disjoint (P j) (sites w) → |ρ j w| ≤ 4) :
    (∑ j ∈ idx, |∑ w ∈ freq, a w * keep (P j) (rounded w) * ρ j w|) ≤
      4 * ((L.card : ℝ) + t) * ∑ w ∈ freq, |a w| := by
  classical
  let c (j : I) := if Disjoint (P j) L then keep (P j) u else 0
  let d (j : I) (w : W) := keep (P j) (rounded w) - c j
  have sub (j : I) (hj : j ∈ idx) :
      (∑ w ∈ freq, a w * keep (P j) (rounded w) * ρ j w) =
      ∑ w ∈ freq, a w * d j w * ρ j w := by
    have hz : c j * (∑ w ∈ freq, a w * ρ j w) = 0 := by
      by_cases h : Disjoint (P j) L
      · rw [exterior j hj h, mul_zero]
      · simp [c, h]
    conv_lhs => rw [← sub_zero (∑ w ∈ freq, _), ← hz, Finset.mul_sum, ← Finset.sum_sub_distrib]
    apply sum_congr rfl
    intro w _
    dsimp [d]
    ring
  have per (w : W) (hw : w ∈ freq) :
      (∑ j ∈ idx, |a w * d j w * ρ j w|) ≤ 4 * ((L.card : ℝ) + t) * |a w| := by
    apply le_trans (pay idx P disj (L ∪ E w) (fun j => |a w * d j w * ρ j w|)
      (4 * |a w|) (by positivity) ?_ ?_)
    · have hc := (card_union_le L (E w)).trans (Nat.add_le_add_left (small w hw) L.card)
      have hc' : ((L ∪ E w).card : ℝ) ≤ L.card + (t : ℝ) := by
        rw [← Nat.cast_add]
        exact Nat.cast_le.mpr hc
      exact (mul_le_mul_of_nonneg_right hc' (show 0 ≤ 4 * |a w| by positivity)).trans_eq
        (by ring)
    · intro j _ hj
      have hl : Disjoint (P j) L := Disjoint.mono_right subset_union_left hj
      have he : Disjoint (P j) (E w) := Disjoint.mono_right subset_union_right hj
      have eq := (keepCongr he (changed w hw)).trans (keepCongr hl (support w hw))
      simp [d, c, hl, eq]
    · intro j hj
      have good : c j = 1 → Disjoint (P j) (sites w) := by
        intro h
        by_cases hl : Disjoint (P j) L
        · have eq := keepCongr hl (support w hw)
          have : keep (P j) (sites w) = 1 := eq.trans (by simpa [c, hl] using h)
          by_contra hn
          simp [keep, hn] at this
        · simp [c, hl] at h
      have bits : c j = 0 ∨ c j = 1 := by
        dsimp [c, keep]
        split_ifs <;> simp
      change |a w * d j w * ρ j w| ≤ 4 * |a w|
      rw [abs_mul, abs_mul]
      by_cases h : Disjoint (P j) (rounded w)
      · have hb := moment j hj w hw (Or.inl h)
        rcases bits with hc | hc
        · simp [d, hc, keep, h]
          nlinarith [abs_nonneg (a w)]
        · simp [d, hc, keep, h, abs_nonneg]
      · rcases bits with hc | hc
        · simp [d, hc, keep, h, abs_nonneg]
        · have hb := moment j hj w hw (Or.inr (good hc))
          simp [d, hc, keep, h]
          nlinarith [abs_nonneg (a w)]
  calc
    _ ≤ ∑ j ∈ idx, ∑ w ∈ freq, |a w * d j w * ρ j w| := by
      refine sum_le_sum fun j hj => ?_
      rw [sub j hj]
      exact abs_sum_le_sum_abs _ _
    _ = ∑ w ∈ freq, ∑ j ∈ idx, |a w * d j w * ρ j w| := sum_comm
    _ ≤ ∑ w ∈ freq, 4 * ((L.card : ℝ) + t) * |a w| := sum_le_sum per
    _ = _ := (Finset.mul_sum _ _ _).symm

#print axioms flat
#print axioms pay
#print axioms widePrice
end WindowPacking
