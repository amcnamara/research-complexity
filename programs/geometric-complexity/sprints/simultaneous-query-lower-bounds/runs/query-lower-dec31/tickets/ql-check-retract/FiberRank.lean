import Retention
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

open Finset Submodule Module

namespace FiberRank
open scoped Classical

variable {I J A Y E : Type*} [Fintype I] [LinearOrder I] [Fintype A]
  [DecidableEq A] [DecidableEq J] [DecidableEq Y]
  (K : Type*) [Field K] [AddCommGroup E] [Module K E]

/-- Only occupied rows need indices. The order runs across the tables. -/
def before (x : I → E) (i : I) : Submodule K E :=
  span K (x '' Set.Iio i)

noncomputable def pivots (x : I → E) : Finset I :=
  univ.filter (fun i => x i ∉ before K x i)

/-- Any initial segment is already spanned by the marked rows in it. -/
theorem initial (x : I → E) (f : I → Prop) [DecidablePred f]
    (down : ∀ i j, j < i → f i → f j) :
    finrank K (span K (x '' {i | f i})) ≤ ((pivots K x).filter f).card := by
  let T := ((pivots K x).filter f).image x
  have inc : span K (x '' {i | f i}) ≤ span K (T : Set E) := by
    apply span_le.mpr
    rintro _ ⟨i, hi, rfl⟩
    change f i at hi
    induction i using WellFoundedLT.induction with
    | ind i ih =>
      by_cases h : x i ∈ before K x i
      · have sub : before K x i ≤ span K (T : Set E) := by
          apply span_le.mpr
          rintro _ ⟨j, hj, rfl⟩
          exact ih j hj (down i j hj hi)
        exact sub h
      · apply subset_span
        exact mem_image.mpr ⟨i, mem_filter.mpr
          ⟨mem_filter.mpr ⟨mem_univ _, h⟩, hi⟩, rfl⟩
  exact (Submodule.finrank_mono inc).trans
    ((finrank_span_finset_le_card (R := K) T).trans card_image_le)

def lastInFiber (tab : I → J) (g : I → Y) (i : I) : Prop :=
  ∀ j, tab j = tab i → g j = g i → j ≤ i

def collapse (tab : I → J) (g : I → Y) (x : I → E) (i : I) : E :=
  ∑ j ∈ univ.filter (fun j => tab j = tab i ∧ g j = g i), x j

/-- Earlier terms, including arbitrary signed cancellations, lie in the flag. -/
theorem correction (tab : I → J) (g : I → Y) (x : I → E) (i : I)
    (hi : lastInFiber tab g i) :
    collapse tab g x i - x i ∈ before K x i := by
  let T := univ.filter (fun j => tab j = tab i ∧ g j = g i)
  have mem : i ∈ T := mem_filter.mpr ⟨mem_univ _, rfl, rfl⟩
  change (∑ j ∈ T, x j) - x i ∈ _
  rw [← add_sum_erase T x mem, add_sub_cancel_left]
  apply Submodule.sum_mem
  intro j hj
  obtain ⟨hne, hj⟩ := mem_erase.mp hj
  obtain ⟨_, ht, hg⟩ := mem_filter.mp hj
  exact subset_span ⟨j, lt_of_le_of_ne (hi j ht hg) hne, rfl⟩

variable [FiniteDimensional K E]

omit [Fintype I] in
/-- Each marked row surviving in W forces a strict dimension increase
along the flag of intersections with W. -/
theorem charge (x : I → E) (T : Finset I) (W : Submodule K E)
    (h : ∀ i ∈ T, x i ∉ before K x i ∧ ∃ v ∈ W, v - x i ∈ before K x i) :
    T.card ≤ finrank K W := by
  induction T using Finset.induction_on_max generalizing W with
  | h0 => simp
  | step i T lt ih =>
    obtain ⟨hp, v, hv, diff⟩ := h i (mem_insert_self _ _)
    have smaller : W ⊓ before K x i < W := by
      refine lt_of_le_of_ne inf_le_left (fun hw => hp ?_)
      have vmem := (Submodule.mem_inf.mp (show v ∈ W ⊓ before K x i by rw [hw]; exact hv)).2
      simpa using (before K x i).sub_mem vmem diff
    have hT : T.card ≤ finrank K (W ⊓ before K x i : Submodule K E) := by
      apply ih
      intro j hj
      obtain ⟨hpj, w, hw, dw⟩ := h j (mem_insert_of_mem hj)
      have ji := lt j hj
      have sub : before K x j ≤ before K x i :=
        span_mono (Set.image_mono (Set.Iio_subset_Iio ji.le))
      have row : x j ∈ before K x i := subset_span ⟨j, ji, rfl⟩
      refine ⟨hpj, w, Submodule.mem_inf.mpr ⟨hw, ?_⟩, dw⟩
      simpa using (before K x i).add_mem (sub dw) row
    rw [card_insert_of_not_mem (fun hi => (lt i hi).false)]
    exact hT.trans_lt (Submodule.finrank_lt_finrank_of_lt smaller)

#print axioms initial
#print axioms correction
#print axioms charge

variable [Fintype J]

omit [Fintype I] [LinearOrder I] [DecidableEq A] in
/-- A marked row can miss at most d of the eligible maps even if each
table is eligible for its own subset. -/
theorem losses (T : Finset I) (S : Finset A) (keep : A → I → Prop)
    [∀ a, DecidablePred (keep a)] (d : ℕ)
    (h : ∀ i, (univ.filter fun a => ¬keep a i).card ≤ d) :
    (∑ a ∈ S, (T.card - (T.filter (keep a)).card)) ≤ d * T.card := by
  calc
    _ = ∑ a ∈ S, ∑ i ∈ T, if ¬keep a i then 1 else (0 : ℕ) := by
      refine sum_congr rfl fun a _ => ?_
      rw [← card_filter]
      have h' := filter_card_add_filter_neg_card_eq_card (s := T) (keep a)
      omega
    _ ≤ ∑ _i ∈ T, d := by
      rw [sum_comm]
      apply sum_le_sum
      intro i _
      rw [← card_filter]
      exact (card_le_card (filter_subset_filter _ (subset_univ S))).trans (h i)
    _ = d * T.card := by simp [Nat.mul_comm]

/-- Input cost is bounded by using any subset of tables and paying for
all the rest. Each projection has its own included tables and their
compressed rows land in its own W. The order follows inclusion counts
and the bound on collisions with later rows. -/
theorem projected (tab : I → J) (g : A → I → Y) (x : I → E)
    (S : J → Finset A) (W : A → Submodule K E) (c : J → ℕ) (d r : ℕ)
    (order : Antitone fun i => (S (tab i)).card)
    (few : ∀ i, (univ.filter fun a => ¬lastInFiber tab (g a) i).card ≤ d)
    (input : ∀ U : Finset J,
      r ≤ finrank K (span K (x '' {i | tab i ∈ U})) + ∑ j ∈ Uᶜ, c j)
    (mem : ∀ a i, a ∈ S (tab i) → collapse tab (g a) x i ∈ W a) :
    (Fintype.card A - d) * r ≤
      ∑ a, (finrank K (W a) + ∑ j ∈ univ.filter (fun j => a ∉ S j), c j) := by
  let P := pivots K x
  let p := fun j => (P.filter (fun i => tab i = j)).card
  let R := fun a => P.filter (lastInFiber tab (g a))
  let win := fun j a => ((R a).filter (fun i => tab i = j)).card
  refine Retention.survive d r p c S win _ ?_ ?_ ?_
  · intro t _
    let U := univ.filter (fun j => t < (S j).card)
    have down : ∀ i j, j < i → tab i ∈ U → tab j ∈ U := by
      intro i j lt hi
      exact mem_filter.mpr ⟨mem_univ _, lt_of_lt_of_le (mem_filter.mp hi).2 (order lt.le)⟩
    have card : (P.filter (fun i => tab i ∈ U)).card = ∑ j ∈ U, p j :=
      (sum_card_fiberwise_eq_card_filter P U tab).symm
    have rest : Uᶜ = univ.filter (fun j => ¬t < (S j).card) := by
      ext j
      simp [U]
    rw [sum_ite, ← rest]
    apply (input U).trans
    exact Nat.add_le_add_right ((initial K x _ down).trans card.le) _
  · intro j
    let T := P.filter (fun i => tab i = j)
    have same : ∀ a, win j a = (T.filter (lastInFiber tab (g a))).card := by
      intro a
      simp only [win, R, T, filter_filter, and_comm]
    simp_rw [same]
    exact losses T (S j) (fun a => lastInFiber tab (g a)) d few
  · intro a
    let U := univ.filter (fun j => a ∈ S j)
    let V := (R a).filter (fun i => tab i ∈ U)
    have card : (∑ j ∈ U, win j a) = V.card :=
      sum_card_fiberwise_eq_card_filter (R a) U tab
    rw [sum_ite, card]
    apply Nat.add_le_add_right
    apply charge K x
    intro i hi
    obtain ⟨hR, hU⟩ := mem_filter.mp hi
    obtain ⟨hP, good⟩ := mem_filter.mp hR
    exact ⟨(mem_filter.mp hP).2, collapse tab (g a) x i,
      mem a i (mem_filter.mp hU).2, correction K tab (g a) x i good⟩

#print axioms losses
#print axioms projected

end FiberRank

namespace FiberRank
open scoped Classical

variable {I J A Y : Type*} [Fintype A] [DecidableEq J] [DecidableEq Y]

def shared (U : Finset I) (g : I → Y) (i : I) : Prop :=
  ∃ k ∈ U, k ≠ i ∧ g k = g i

/-- Count the entries in all nonsingleton fibers. -/
theorem double (U : Finset I) (g : I → Y) :
    (U.filter (shared U g)).card ≤ 2 * (U.card - (U.image g).card) := by
  let V := U.filter (shared U g)
  let B := U.image g
  have total (D : Finset I) (h : D ⊆ U) :
      (∑ y ∈ B, (D.filter fun i => g i = y).card) = D.card := by
    rw [sum_card_fiberwise_eq_card_filter]
    exact congrArg Finset.card (filter_true_of_mem fun _ hi => mem_image_of_mem _ (h hi))
  have per : ∀ y ∈ B, (V.filter (fun i => g i = y)).card + 2 ≤
      2 * (U.filter (fun i => g i = y)).card := by
    intro y hy
    let T := U.filter (fun i => g i = y)
    let D := V.filter (fun i => g i = y)
    have sub : D ⊆ T := filter_subset_filter _ (filter_subset _ _)
    have bound : D.card ≤ T.card := card_le_card sub
    change D.card + 2 ≤ 2 * T.card
    by_cases big : 2 ≤ T.card
    · omega
    obtain ⟨i, hi, eq⟩ := mem_image.mp hy
    have positive : 0 < T.card := card_pos.mpr ⟨i, mem_filter.mpr ⟨hi, eq⟩⟩
    have small : T.card ≤ 1 := by omega
    have empty : D = ∅ := by
      apply eq_empty_iff_forall_not_mem.mpr
      intro j hj
      obtain ⟨m, gj⟩ := mem_filter.mp hj
      obtain ⟨k, hk, ne, gk⟩ := (mem_filter.mp m).2
      exact ne (card_le_one.mp small k (mem_filter.mpr ⟨hk, gk.trans gj⟩) j (sub hj))
    rw [empty, card_empty]
    omega
  have h := sum_le_sum per
  rw [sum_add_distrib, total V (filter_subset _ _), sum_const, smul_eq_mul,
    ← mul_sum, total U (Subset.refl U)] at h
  change V.card ≤ 2 * (U.card - B.card)
  omega

/-- The strict collision inequality gives a cell with fewer than 2d bad maps. -/
theorem chooseRow (U : Finset I) (g : A → I → Y) (d : ℕ)
    (few : ∑ a, (U.card - (U.image (g a)).card) < d * U.card) :
    ∃ i ∈ U, (univ.filter fun a => shared U (g a) i).card < 2*d := by
  apply exists_lt_of_sum_lt
  calc
    _ = ∑ a, (U.filter (shared U (g a))).card := by
      simp only [card_filter]
      exact sum_comm
    _ ≤ ∑ a, 2 * (U.card - (U.image (g a)).card) :=
      sum_le_sum fun a _ => double _ _
    _ < ∑ _i ∈ U, 2*d := by
      rw [← mul_sum, sum_const, smul_eq_mul, Nat.mul_comm U.card, mul_assoc]
      exact Nat.mul_lt_mul_of_pos_left few (by decide)

/-- At every deletion choose a remaining table of maximum inclusion count
and then a row with few shared colors inside that table. -/
theorem orderRows (tab : I → J) (g : A → I → Y) (m : J → ℕ) (d : ℕ)
    (few : ∀ j (U : Finset I), U.Nonempty → (∀ i ∈ U, tab i = j) →
      ∑ a, (U.card - (U.image (g a)).card) < d * U.card)
    (V : Finset I) :
    ∃ s : I → ℕ, Set.InjOn s (V : Set I) ∧
      (∀ i ∈ V, ∀ k ∈ V, s i ≤ s k → m (tab k) ≤ m (tab i)) ∧
      (∀ i ∈ V, (univ.filter fun a =>
        ∃ k ∈ V, tab k = tab i ∧ g a k = g a i ∧ s i < s k).card < 2*d) := by
  induction V using Finset.strongInductionOn with
  | _ V ih =>
    by_cases hv : V.Nonempty
    · obtain ⟨r, hr, top⟩ := exists_max_image V (fun i => m (tab i)) hv
      let U := V.filter (fun i => tab i = tab r)
      have hu : U.Nonempty := ⟨r, mem_filter.mpr ⟨hr, rfl⟩⟩
      obtain ⟨z, hz, good⟩ := chooseRow U g d
        (few (tab r) U hu (fun _ hi => (mem_filter.mp hi).2))
      obtain ⟨zv, zt⟩ := mem_filter.mp hz
      obtain ⟨s, inj, mono, loss⟩ := ih _ (erase_ssubset zv)
      let t : I → ℕ := fun i => if i = z then 0 else s i + 1
      refine ⟨t, ?_, ?_, ?_⟩
      · intro i hi k hk eq
        by_cases iz : i = z
        · by_cases kz : k = z
          · exact iz.trans kz.symm
          · simp [t, iz, kz] at eq
        by_cases kz : k = z
        · simp [t, iz, kz] at eq
        exact inj (mem_erase_of_ne_of_mem iz hi) (mem_erase_of_ne_of_mem kz hk)
          (by simpa [t, iz, kz] using eq)
      · intro i hi k hk le
        by_cases iz : i = z
        · rw [iz, zt]
          exact top k hk
        by_cases kz : k = z
        · simp [t, iz, kz] at le
        exact mono i (mem_erase_of_ne_of_mem iz hi) k (mem_erase_of_ne_of_mem kz hk)
          (by simpa [t, iz, kz] using le)
      · intro i hi
        by_cases iz : i = z
        · subst i
          apply lt_of_le_of_lt _ good
          apply card_le_card
          intro a ha
          obtain ⟨ma, k, hk, tk, gk, lt⟩ := mem_filter.mp ha
          exact mem_filter.mpr ⟨ma, k, mem_filter.mpr ⟨hk, tk.trans zt⟩,
            fun e => (ne_of_lt lt) (congrArg t e.symm), gk⟩
        apply lt_of_le_of_lt _ (loss i (mem_erase_of_ne_of_mem iz hi))
        apply card_le_card
        intro a ha
        obtain ⟨ma, k, hk, tk, gk, lt⟩ := mem_filter.mp ha
        have kz : k ≠ z := by
          intro e
          simp [t, e] at lt
        exact mem_filter.mpr ⟨ma, k, mem_erase_of_ne_of_mem kz hk, tk, gk,
          by simpa [t, iz, kz] using lt⟩
    · exact ⟨fun _ => 0, by simp [not_nonempty_iff_eq_empty.mp hv]⟩

variable [Fintype I] [Fintype J] [DecidableEq A] {E : Type*}
  (K : Type*) [Field K] [AddCommGroup E] [Module K E] [FiniteDimensional K E]

/-- Each original table satisfies the strict repeat bound on every
nonempty subset of its occupied rows. Each map may choose arbitrary
tables and an arbitrary subspace covering their fiber sums. -/
theorem fromRepeats (tab : I → J) (g : A → I → Y) (x : I → E)
    (S : J → Finset A) (W : A → Submodule K E) (c : J → ℕ) (d r : ℕ)
    (few : ∀ j (U : Finset I), U.Nonempty → (∀ i ∈ U, tab i = j) →
      ∑ a, (U.card - (U.image (g a)).card) < d * U.card)
    (input : ∀ U : Finset J,
      r ≤ finrank K (span K (x '' {i | tab i ∈ U})) + ∑ j ∈ Uᶜ, c j)
    (mem : ∀ a i, a ∈ S (tab i) → collapse tab (g a) x i ∈ W a) :
    (Fintype.card A - (2*d - 1)) * r ≤
      ∑ a, (finrank K (W a) + ∑ j ∈ univ.filter (fun j => a ∉ S j), c j) := by
  obtain ⟨s, inj, order, good⟩ := orderRows tab g (fun j => (S j).card) d few univ
  have inject : Function.Injective s := fun i j h => inj (mem_univ i) (mem_univ j) h
  letI : LinearOrder I := LinearOrder.lift' s inject
  refine projected K tab g x S W c (2*d-1) r ?_ ?_ input mem
  · intro i j h
    exact order i (mem_univ i) j (mem_univ j) h
  · intro i
    apply le_trans _ (Nat.le_sub_one_of_lt (good i (mem_univ i)))
    apply card_le_card
    intro a ha
    obtain ⟨ma, h⟩ := mem_filter.mp ha
    unfold lastInFiber at h
    push_neg at h
    obtain ⟨k, he, hg, lt⟩ := h
    exact mem_filter.mpr ⟨ma, k, mem_univ k, he, hg, lt⟩

#print axioms double
#print axioms chooseRow
#print axioms orderRows
#print axioms fromRepeats

end FiberRank
