import Mathlib.Topology.Instances.Real.Lemmas
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Topology.Order.Lattice
import Mathlib.Topology.Algebra.Monoid
import Mathlib.Algebra.BigOperators.Field

/- Edge indices can even have identical supports. The construction
   works directly over the reals and is independent of the sample. -/
namespace WeightedCap
open Finset
variable {I X : Type} [DecidableEq I] [DecidableEq X]
noncomputable section

def load (e : I → Finset X) (s : Finset I) (z : I → ℝ) (v : X) :=
  ∑ i ∈ s, if v ∈ e i then z i else 0

variable (e : I → Finset X) (w : I → ℝ)

omit [DecidableEq I] in
theorem continuous_load {s : Finset I} {z : ℝ → I → ℝ}
    (hz : ∀ i ∈ s, Continuous fun t => z t i) (v : X) :
    Continuous fun t => load e s (z t) v := by
  unfold load
  apply continuous_finset_sum
  intro i hi
  by_cases h : v ∈ e i
  · simp only [if_pos h]
    exact hz i hi
  · simp only [if_neg h]
    exact continuous_const

theorem path (s : Finset I) (hne : ∀ i ∈ s, (e i).Nonempty)
    (hw : ∀ i ∈ s, 0 ≤ w i) :
    ∃ z : ℝ → I → ℝ, (∀ i ∈ s, Continuous fun t => z t i) ∧
    ∀ t : ℝ, 0 ≤ t →
      (∀ i ∈ s, 0 ≤ z t i ∧ z t i ≤ t * w i) ∧
      (∀ v, load e s (z t) v ≤ 1) ∧
      (∀ i ∈ s, z t i < t * w i → ∃ v ∈ e i, load e s (z t) v = 1) := by
  induction s using Finset.induction with
  | empty => exact ⟨fun _ _ => 0, by simp [load]⟩
  | @insert a s ha ih =>
    have he := hne a (mem_insert_self a s)
    have hp := hw a (mem_insert_self a s)
    obtain ⟨z,hz,hold⟩ := ih (fun i hi => hne i (mem_insert_of_mem hi))
      (fun i hi => hw i (mem_insert_of_mem hi))
    let res (v : X) (t : ℝ) := 1 - load e s (z t) v
    let room (t : ℝ) := (e a).inf' he (fun v => res v t)
    let takeA (t : ℝ) := min (t * w a) (room t)
    let y (t : ℝ) (i : I) := if i = a then takeA t else z t i
    have realRoom : Continuous room :=
      Continuous.finset_inf'_apply (f := res) he
        (fun v _ => continuous_const.sub (continuous_load e hz v))
    have ct : Continuous takeA := (continuous_id.mul continuous_const).min realRoom
    have same (t : ℝ) (i : I) (hi : i ∈ s) : y t i = z t i := by
      have ne : i ≠ a := fun h => ha (h ▸ hi)
      simp [y, ne]
    have atA (t : ℝ) : y t a = takeA t := if_pos rfl
    have step (t : ℝ) (v : X) : load e (insert a s) (y t) v =
        (if v ∈ e a then takeA t else 0) + load e s (z t) v := by
      unfold load
      rw [sum_insert ha, atA]
      congr 1
      exact sum_congr rfl fun i hi => by rw [same t i hi]
    refine ⟨y, ?_, ?_⟩
    · intro i hi
      rcases mem_insert.mp hi with eq | h
      · subst i
        simp only [atA]
        exact ct
      · simp only [same _ i h]
        exact hz i h
    intro t ht
    obtain ⟨hwz,hcap,hsat⟩ := hold t ht
    have lo : 0 ≤ takeA t :=
      le_min (mul_nonneg ht hp) (le_inf' he (fun v => res v t) fun v _ => sub_nonneg.mpr (hcap v))
    have fit (v) (hv : v ∈ e a) : takeA t ≤ res v t :=
      (min_le_right _ _).trans (inf'_le _ hv)
    have cap (v) : load e (insert a s) (y t) v ≤ 1 := by
      rw [step]
      split
      · exact le_sub_iff_add_le.mp (fit v ‹_›)
      · simpa using hcap v
    refine ⟨?_,cap,?_⟩
    · intro i hi
      rcases mem_insert.mp hi with eq | h
      · subst i
        rw [atA]
        exact ⟨lo, min_le_left _ _⟩
      · rw [same t i h]
        exact hwz i h
    intro i hi low
    rcases mem_insert.mp hi with eq | h
    · subst i
      rw [atA] at low
      have lt : room t < t * w a := (min_lt_iff.mp low).resolve_left (lt_irrefl _)
      obtain ⟨v,hv,eq⟩ := exists_mem_eq_inf' he (fun v => res v t)
      refine ⟨v,hv,?_⟩
      rw [step, if_pos hv, show takeA t = room t from min_eq_right lt.le]
      change room t = res v t at eq
      rw [eq]
      exact sub_add_cancel _ _
    · rw [same t i h] at low
      obtain ⟨v,hv,eq⟩ := hsat i h low
      refine ⟨v,hv,le_antisymm (cap v) ?_⟩
      rw [step,eq]
      exact le_add_of_nonneg_left (by split <;> first | exact lo | exact le_rfl)


omit [DecidableEq I] in
theorem size_bound {s : Finset I} {r : ℕ} {z : I → ℝ}
    (rank : ∀ i ∈ s, (e i).card ≤ r)
    (pos : ∀ i ∈ s, 0 ≤ z i) (a : Finset X)
    (tight : ∀ v ∈ a, load e s z v = 1) :
    (a.card : ℝ) ≤ r * ∑ i ∈ s, z i := by
  calc
    (a.card : ℝ) = ∑ v ∈ a, load e s z v := by
      rw [sum_congr (s₂ := a) (g := fun _ => (1 : ℝ)) rfl tight]
      simp
    _ = ∑ i ∈ s, ∑ v ∈ a, if v ∈ e i then z i else 0 := by
      unfold load
      exact sum_comm
    _ ≤ r * ∑ i ∈ s, z i := by
      rw [Finset.mul_sum]
      apply sum_le_sum
      intro i hi
      rw [← sum_filter, sum_const, nsmul_eq_mul]
      have sub : a.filter (fun v => v ∈ e i) ⊆ e i := fun _ h => (mem_filter.mp h).2
      have le := (card_le_card sub).trans (rank i hi)
      exact mul_le_mul_of_nonneg_right (Nat.cast_le.mpr le) (pos i hi)

/-- One capped portion and a small cover for every remaining weight.
    Choose the end of the interval T so every positive edge requests
    at least one unit there. The scale q need not be integral. -/
theorem split_weight (s : Finset I) (r : ℕ) (q T : ℝ) (hq : 0 < q) (hT : 0 ≤ T)
    (hne : ∀ i ∈ s, (e i).Nonempty) (rank : ∀ i ∈ s, (e i).card ≤ r)
    (hw : ∀ i ∈ s, 0 ≤ w i) (req : ∀ i ∈ s, 1 ≤ T * w i) :
    ∃ (d : I → ℝ) (a : Finset X), a ⊆ s.biUnion e ∧ (a.card : ℝ) ≤ r * q ∧
      (∀ i ∈ s, 0 ≤ d i ∧ d i ≤ w i) ∧
      (∀ v, q * load e s d v ≤ ∑ i ∈ s, d i) ∧
      (∀ i ∈ s, d i < w i → ∃ v ∈ e i, v ∈ a) := by
  obtain ⟨z,cont,good⟩ := path e w s hne hw
  let mass (t : ℝ) := ∑ i ∈ s, z t i
  let cover (t : ℝ) := (s.biUnion e).filter (fun v => load e s (z t) v = 1)
  have sat {t i v} (hi : i ∈ s) (hv : v ∈ e i) (h : load e s (z t) v = 1) :
      v ∈ cover t := mem_filter.mpr ⟨mem_biUnion.mpr ⟨i,hi,hv⟩,h⟩
  have size (t : ℝ) (ht : 0 ≤ t) (le : mass t ≤ q) :
      ((cover t).card : ℝ) ≤ r * q :=
    (size_bound e rank (fun i hi => ((good t ht).1 i hi).1) (cover t)
      (fun _ hv => (mem_filter.mp hv).2)).trans
      (mul_le_mul_of_nonneg_left le (Nat.cast_nonneg _))
  have at0 : mass 0 = 0 := by
    apply sum_eq_zero
    intro i hi
    obtain ⟨lo,up⟩ := (good 0 le_rfl).1 i hi
    exact le_antisymm (by simpa using up) lo
  rcases le_total (mass T) q with small | large
  · refine ⟨fun _ => 0, cover T, filter_subset _ _, size T hT small, ?_, ?_, ?_⟩
    · exact fun i hi => ⟨le_rfl, hw i hi⟩
    · simp [load]
    intro i hi _
    obtain ⟨cap,saturate⟩ := (good T hT).2
    by_cases h : z T i < T * w i
    · obtain ⟨v,hv,hload⟩ := saturate i hi h
      exact ⟨v,hv,sat hi hv hload⟩
    obtain ⟨v,hv⟩ := hne i hi
    have hit : z T i ≤ load e s (z T) v := by
      have le : (if v ∈ e i then z T i else 0) ≤ load e s (z T) v := by
        apply single_le_sum _ hi
        intro j hj
        split
        · exact ((good T hT).1 j hj).1
        · exact le_rfl
      simpa only [if_pos hv] using le
    exact ⟨v,hv,sat hi hv (le_antisymm (cap v)
      ((req i hi).trans ((le_of_not_gt h).trans hit)))⟩
  have cm : Continuous mass := continuous_finset_sum _ cont
  obtain ⟨t,ht,eq⟩ := intermediate_value_Icc hT cm.continuousOn
    (show q ∈ Set.Icc (mass 0) (mass T) from ⟨by rw [at0]; exact hq.le,large⟩)
  have tp : 0 < t := lt_of_le_of_ne ht.1 (by
    intro h
    subst t
    exact hq.ne (at0.symm.trans eq))
  obtain ⟨box,cap,sat'⟩ := good t tp.le
  refine ⟨fun i => z t i / t, cover t, filter_subset _ _, size t tp.le eq.le, ?_, ?_, ?_⟩
  · intro i hi
    refine ⟨div_nonneg (box i hi).1 tp.le, (div_le_iff₀ tp).mpr ?_⟩
    rw [mul_comm]
    exact (box i hi).2
  · intro v
    have hl : load e s (fun i => z t i / t) v = load e s (z t) v / t := by
      unfold load
      rw [sum_div]
      apply sum_congr rfl
      intro i _
      split <;> simp
    rw [hl, ← sum_div, ← mul_div_assoc]
    apply div_le_div_of_nonneg_right _ tp.le
    exact (mul_le_mul_of_nonneg_left (cap v) hq.le).trans (by rw [mul_one]; exact eq.ge)
  · intro i hi h
    have under : z t i < t * w i := by
      rw [mul_comm]
      exact (div_lt_iff₀ tp).mp h
    obtain ⟨v,hv,l⟩ := sat' i hi under
    exact ⟨v,hv,sat hi hv l⟩

#print axioms size_bound
#print axioms split_weight

#print axioms path
end
end WeightedCap
