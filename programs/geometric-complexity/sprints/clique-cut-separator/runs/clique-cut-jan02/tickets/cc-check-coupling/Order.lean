import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.Dimension.StrongRankCondition
import Mathlib.Data.Fintype.Sigma
import Mathlib.Data.Fintype.Option
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Finset.Max
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Fintype.Powerset
import Mathlib.Tactic.Push
open Finset
namespace OrderCheck
variable {α : Type*} [Fintype α] [DecidableEq α]

/-- Aggregate a coefficient array by column y on the Boolean interval
    from y to the complement of the row x. -/
noncomputable def agg (c : Finset α → Finset α → ℝ) (Z y : Finset α) : ℝ :=
  if y ⊆ Z then ∑ x : Finset α, if Disjoint x Z then c y x else 0 else 0

lemma supported {c : Finset α → Finset α → ℝ} {Z y : Finset α}
    (h : agg c Z y ≠ 0) : y ⊆ Z := by
  by_contra he
  exact h (by simp [agg, he])

/-- At a least support Z, every column a inside Z of at least the score
    of a contributor y must be a subset of y. -/
theorem earlier_subset (score : Finset α → ℝ) (c : Finset α → Finset α → ℝ)
    (won : ∀ y x, c y x ≠ 0 → ∀ a, #(x ∩ a) = 1 → score a < score y)
    (Z y a : Finset α) (hy : agg c Z y ≠ 0) (ha : a ⊆ Z)
    (small : ∀ i ∈ Z, agg c (Z.erase i) y = 0)
    (before : score y ≤ score a) : a ⊆ y := by
  intro i hi
  by_contra hn
  have hsub := supported hy
  have hdel : y ⊆ Z.erase i := by
    intro j hj
    exact mem_erase.mpr ⟨by rintro rfl; exact hn hj, hsub hj⟩
  apply hy
  rw [← small i (ha hi)]
  simp only [agg, if_pos hsub, if_pos hdel]
  refine sum_congr rfl (fun x _ => ?_)
  by_cases hc : c y x = 0
  · simp [hc]
  by_cases hd : Disjoint x Z
  · have h' := hd.mono_right (erase_subset i Z)
    simp [hd, h']
  by_cases hs : Disjoint x (Z.erase i)
  · obtain ⟨j, hj, hjz⟩ := not_disjoint_iff.mp hd
    have only : ∀ l ∈ x, l ∈ Z → l = i := by
      intro l hl hz
      by_contra hne
      exact disjoint_left.mp hs hl (mem_erase.mpr ⟨hne,hz⟩)
    obtain rfl := only j hj hjz
    have eq : x ∩ a = {j} := by
      ext l
      rw [mem_inter, mem_singleton]
      exact ⟨fun h => only l h.1 (ha h.2), by rintro rfl; exact ⟨hj,hi⟩⟩
    exact False.elim ((not_lt_of_ge before) (won y x hc a (by rw [eq, card_singleton])))
  simp [hd, hs]

/-- A dependence vanishes on each column separately. The nonzero
    aggregates at the least Z would form a strict inclusion chain. -/
theorem vanish (score : Finset α → ℝ) (c : Finset α → Finset α → ℝ)
    (won : ∀ y x, c y x ≠ 0 → ∀ a, #(x ∩ a) = 1 → score a < score y)
    (base : ∀ Z, (∑ y, agg c Z y) = 0)
    (coord : ∀ Z, ∀ i ∈ Z, (∑ y ∈ univ.filter (fun y => i ∈ y), agg c Z y) = 0) :
    ∀ Z y, agg c Z y = 0 := by
  classical
  by_contra! fail
  let S := univ.filter (fun Z => ∃ y, agg c Z y ≠ 0)
  obtain ⟨Z, hZ, least⟩ := S.exists_min_image Finset.card
    (by obtain ⟨Z,h⟩ := fail; exact ⟨Z, mem_filter.mpr ⟨mem_univ _,h⟩⟩)
  have small (y : Finset α) : ∀ i ∈ Z, agg c (Z.erase i) y = 0 := by
    intro i hi
    by_contra ne
    exact (not_le_of_gt (card_erase_lt_of_mem hi))
      (least _ (mem_filter.mpr ⟨mem_univ _, y, ne⟩))
  let C := univ.filter (fun y => agg c Z y ≠ 0)
  have non : C.Nonempty := by
    obtain ⟨y,hy⟩ := (mem_filter.mp hZ).2
    exact ⟨y, mem_filter.mpr ⟨mem_univ _,hy⟩⟩
  obtain ⟨b, hb, first⟩ := C.exists_min_image score non
  have nb := (mem_filter.mp hb).2
  by_cases more : (C.erase b).Nonempty
  · obtain ⟨a, ha, second⟩ := (C.erase b).exists_min_image score more
    obtain ⟨hne, ha'⟩ := mem_erase.mp ha
    have na := (mem_filter.mp ha').2
    have sub := earlier_subset score c won Z b a nb (supported na) (small b) (first a ha')
    obtain ⟨i,hi,hia⟩ := ssubset_iff_of_subset sub |>.mp
      ⟨sub, fun back => hne (Subset.antisymm sub back)⟩
    have zero := coord Z i (supported nb hi)
    rw [sum_eq_single b] at zero
    · exact nb zero
    · intro w hw hwb
      by_contra wn
      have ord := second w (mem_erase.mpr ⟨hwb, mem_filter.mpr ⟨mem_univ _, wn⟩⟩)
      exact hia ((earlier_subset score c won Z a w na (supported wn)
        (small a) ord) (mem_filter.mp hw).2)
    · intro absent
      exact False.elim (absent (mem_filter.mpr ⟨mem_univ _, hi⟩))
  · have zero := base Z
    rw [sum_eq_single b] at zero
    · exact nb zero
    · intro w _ hwb
      by_contra wn
      exact more ⟨w, mem_erase.mpr ⟨hwb, mem_filter.mpr ⟨mem_univ _,wn⟩⟩⟩
    · simp

/-- Real coefficient criterion for linear independence on the won pairs. -/
theorem interval_independence (score : Finset α → ℝ) (c : Finset α → Finset α → ℝ)
    (disj : ∀ y x, c y x ≠ 0 → Disjoint x y)
    (won : ∀ y x, c y x ≠ 0 → ∀ a, #(x ∩ a) = 1 → score a < score y)
    (base : ∀ Z, (∑ y, agg c Z y) = 0)
    (coord : ∀ Z, ∀ i ∈ Z, (∑ y ∈ univ.filter (fun y => i ∈ y), agg c Z y) = 0) :
    ∀ y x, c y x = 0 := by
  classical
  intro y
  by_contra! fail
  let T := univ.filter (fun x => c y x ≠ 0)
  obtain ⟨x,hx,least⟩ := T.exists_min_image Finset.card
    (by obtain ⟨x,h⟩ := fail; exact ⟨x, mem_filter.mpr ⟨mem_univ _,h⟩⟩)
  have nz := (mem_filter.mp hx).2
  have sub : y ⊆ xᶜ := fun _ hi =>
    mem_compl.mpr (disjoint_left.mp (disj y x nz).symm hi)
  have zero := vanish score c won base coord xᶜ y
  rw [agg, if_pos sub, sum_eq_single x] at zero
  · rw [if_pos disjoint_compl_right] at zero
    exact nz zero
  · intro u _ ne
    by_cases h : Disjoint u xᶜ
    · rw [if_pos h]
      by_cases nonzero : c y u ≠ 0
      · have hu : u ∈ T := mem_filter.mpr ⟨mem_univ _, nonzero⟩
        exact False.elim (ne (eq_of_subset_of_card_le (disjoint_compl_right_iff.mp h)
          (least u hu)))
      exact not_not.mp nonzero
    · rw [if_neg h]
  · simp


/-- A pair is written (column, row). -/
noncomputable def winners (g : Finset α → ℝ) : Finset (Finset α × Finset α) := by
  classical
  exact univ.filter (fun p => Disjoint p.2 p.1 ∧
     ∀ a : Finset α, #(p.2 ∩ a) = 1 → g a < g p.1)

noncomputable def coeff (s : Finset (Finset α × Finset α)) (f : ↥s → ℝ)
    (y x : Finset α) : ℝ :=
  if h : (y,x) ∈ s then f ⟨(y,x), h⟩ else 0

abbrev Ix (α : Type*) := Σ Z : Finset α, Option ↥Z

def supports (p : Ix α) : Finset (Finset α) :=
  match p.2 with
  | none => univ
  | some i => univ.filter (fun y => i.val ∈ y)

noncomputable def code (s : Finset (Finset α × Finset α)) :
    (↥s → ℝ) →ₗ[ℝ] (Ix α → ℝ) where
  toFun f p := ∑ y ∈ supports p, agg (coeff s f) p.1 y
  map_add' f g := by
    funext p
    simp only [Pi.add_apply, ← sum_add_distrib]
    apply sum_congr rfl
    intro y _
    by_cases hs : y ⊆ p.1
    · simp only [agg, if_pos hs, ← sum_add_distrib]
      apply sum_congr rfl
      intro x _
      by_cases h : (y,x) ∈ s <;> by_cases d : Disjoint x p.1 <;> simp [coeff, d, h]
    simp [agg, hs]
  map_smul' r f := by
    funext p
    simp only [Pi.smul_apply, RingHom.id_apply, smul_eq_mul, mul_sum]
    apply sum_congr rfl
    intro y _
    by_cases hs : y ⊆ p.1
    · simp only [agg, if_pos hs, mul_sum]
      apply sum_congr rfl
      intro x _
      by_cases h : (y,x) ∈ s <;> by_cases d : Disjoint x p.1 <;> simp [coeff, d, h]
    simp [agg, hs]

theorem code_injective (g : Finset α → ℝ) : Function.Injective (code (winners g)) := by
  classical
  apply LinearMap.ker_eq_bot.mp
  apply LinearMap.ker_eq_bot'.mpr
  intro f hf
  have good (y x : Finset α) (hc : coeff (winners g) f y x ≠ 0) :
      Disjoint x y ∧ ∀ a : Finset α, #(x ∩ a) = 1 → g a < g y := by
    have mem : (y,x) ∈ winners g := by
      by_contra hn
      exact hc (by simp [coeff, hn])
    unfold winners at mem
    exact (mem_filter.mp mem).2
  have h := interval_independence g (coeff (winners g) f)
    (fun y x hc => (good y x hc).1) (fun y x hc => (good y x hc).2)
    (fun Z => congrFun hf ⟨Z, none⟩)
    (fun Z i hi => congrFun hf ⟨Z, some ⟨i, hi⟩⟩)
  funext p
  obtain ⟨⟨y,x⟩,hp⟩ := p
  simpa [coeff, hp] using h y x

theorem slots (α : Type*) [Fintype α] [DecidableEq α] :
    2 * Fintype.card (Ix α) = (Fintype.card α + 2) * 2^(Fintype.card α) := by
  let flip : Finset α ≃ Finset α := ⟨fun Z => Zᶜ, fun Z => Zᶜ, compl_compl, compl_compl⟩
  let f : Finset α → ℕ := fun Z => Z.card + 1
  have he : Fintype.card (Ix α) = ∑ Z, f Z := by
    unfold Ix
    rw [Fintype.card_sigma]
    simp only [Fintype.card_option, Fintype.card_coe, f]
  rw [he, two_mul]
  calc
    _ = (∑ Z, f Z) + (∑ Z, f (flip Z)) := by rw [Equiv.sum_comp]
    _ = ∑ _Z : Finset α, (Fintype.card α + 2) := by
      rw [← sum_add_distrib]
      refine sum_congr rfl (fun Z _ => ?_)
      change Z.card + 1 + ((Zᶜ).card + 1) = _
      rw [← card_add_card_compl Z]
      ring
    _ = _ := by rw [sum_const, card_univ, Fintype.card_finset, smul_eq_mul, mul_comm]

/-- Every real order with arbitrary ties, on any finite ground set. -/
theorem order_bound (g : Finset α → ℝ) :
    2 * #(winners g) ≤ (Fintype.card α + 2) * 2^(Fintype.card α) := by
  have h := LinearMap.finrank_le_finrank_of_injective (code_injective g)
  rw [Module.finrank_pi, Module.finrank_pi, Fintype.card_coe] at h
  rw [← slots α]
  exact Nat.mul_le_mul_left _ h

#print axioms slots
#print axioms order_bound
#print axioms earlier_subset
#print axioms vanish
#print axioms interval_independence
#print axioms code_injective
end OrderCheck
