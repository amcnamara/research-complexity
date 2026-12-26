import Mathlib.Combinatorics.SetFamily.Shatter
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/- The family of unions of the supports of simultaneous upper-anchor
   indicators. A fall of one indicator advances the *shared* rank. -/
namespace HostBank
open Finset

variable {α : Type} [DecidableEq α]
def unions (D : Finset (Finset α)) : Finset (Finset α) :=
  D.powerset.image (fun L => L.biUnion id)

def Signal (D : Finset (Finset α)) (x d : Finset α) : Prop := d ∈ D ∧ Disjoint d x

variable (D : Finset (Finset α)) (R : Finset α → ℕ)

def Pays : Prop :=
  ∀ x y d, x ⊆ y → Signal D x d → ¬Signal D y d → R x < R y

theorem trace (pay : Pays D R) (u : Finset α) (h : (unions D).Shatters u) :
    #u ≤ R u := by
  induction u using Finset.induction_on with
  | empty => simp
  | @insert i u fresh ih =>
    specialize ih (h.mono_right (subset_insert i u))
    obtain ⟨v, hv, e⟩ := h.exists_inter_eq_singleton (mem_insert_self i u)
    obtain ⟨L, hl, rfl⟩ := mem_image.mp hv
    have target : i ∈ L.biUnion id := by
      have m : i ∈ (insert i u) ∩ L.biUnion id := by rw [e]; simp
      exact (mem_inter.mp m).2
    obtain ⟨d, hd, di⟩ := mem_biUnion.mp target
    have dd := mem_powerset.mp hl hd
    have free : Disjoint d u := by
      rw [Finset.disjoint_left]
      intro j jd ju
      have both : j ∈ (insert i u) ∩ L.biUnion id :=
        mem_inter.mpr ⟨mem_insert_of_mem ju, mem_biUnion.mpr ⟨d, hd, jd⟩⟩
      rw [e, mem_singleton] at both
      exact fresh (both ▸ ju)
    have endpt : ¬Signal D (insert i u) d := by
      intro yes
      exact (Finset.disjoint_left.mp yes.2) di (mem_insert_self i u)
    have incr := pay u (insert i u) d (subset_insert i u) ⟨dd, free⟩ endpt
    rw [card_insert_of_notMem fresh]
    omega

theorem bank_count [Fintype α] (Q : ℕ) (pay : Pays D R) (cap : ∀ x, R x ≤ Q) :
    #(unions D) ≤ ∑ j ∈ Iic Q, (Fintype.card α).choose j := by
  have bound : (unions D).vcDim ≤ Q := by
    apply Finset.sup_le
    intro u hu
    exact (trace D R pay u (mem_shatterer.mp hu)).trans (cap u)
  refine ((card_le_card_shatterer _).trans card_shatterer_le_sum_vcDim).trans ?_
  exact Finset.sum_le_sum_of_subset_of_nonneg
    (fun j hj => mem_Iic.mpr ((mem_Iic.mp hj).trans bound)) (by intros; exact Nat.zero_le _)

/- Expansion by a single union of forbidden positions. The mask is a
   constant in each copy. Only monotonicity in the features is needed
   to prove correctness. Positivity in x prices the resulting test. -/
theorem expand (P : Finset α → (Finset α → Prop) → Prop)
    (mp : ∀ x g h, (∀ d, g d → h d) → P x g → P x h)
    (inc : ∀ x y, x ⊆ y → P x (Signal D x) → P y (Signal D y)) (x : Finset α) :
    P x (Signal D x) ↔
    ∃ u ∈ unions D, P (x \ u) (fun d => d ∈ D ∧ d ⊆ u) := by
  classical
  constructor
  · intro hx
    let L := D.filter (fun d => Disjoint d x)
    let U := L.biUnion id
    have hU : U ∈ unions D :=
      mem_image.mpr ⟨L, mem_powerset.mpr (filter_subset ..), rfl⟩
    have dis : Disjoint x U := by
      rw [Finset.disjoint_left]
      intro a ax au
      obtain ⟨d, hd, ad⟩ := mem_biUnion.mp au
      exact (Finset.disjoint_left.mp (mem_filter.mp hd).2) ad ax
    refine ⟨U, hU, ?_⟩
    rw [sdiff_eq_self_of_disjoint dis]
    exact mp _ _ _ (fun d h => ⟨h.1, fun _ ha =>
      mem_biUnion.mpr ⟨d, mem_filter.mpr h, ha⟩⟩) hx
  · rintro ⟨u, _, yes⟩
    apply inc _ _ sdiff_subset
    refine mp _ _ _ ?_ yes
    intro d h
    refine ⟨h.1, Finset.disjoint_left.mpr ?_⟩
    intro a ad ax
    exact (mem_sdiff.mp ax).2 (h.2 ad)


variable {β : Type} (H : Finset α → β → Prop)

def Near (w : ℕ) : Prop :=
  ∀ x y t i, x ⊆ y → y ⊆ t → H x i → ¬H y i →
    ∃ u v, x ⊆ u ∧ u ⊆ v ∧ v ⊆ t ∧ #(t \ u) ≤ w ∧ H u i ∧ ¬H v i

/- Trim at most w coordinates at the top for each unit of shared rank.
   Every signal true at x then stays true throughout the surviving face. -/
theorem trim (w : ℕ) (near : Near H w) (mono : ∀ a b, a ⊆ b → R a ≤ R b)
    (fall : ∀ a b i, a ⊆ b → H a i → ¬H b i → R a < R b)
    (x t : Finset α) (xt : x ⊆ t) (q : ℕ) (budget : R t ≤ R x + q) :
    ∃ u, x ⊆ u ∧ u ⊆ t ∧ #(t \ u) ≤ w*q ∧
      ∀ y i, x ⊆ y → y ⊆ u → H x i → H y i := by
  induction q generalizing t with
  | zero =>
    refine ⟨t, xt, Subset.rfl, by simp, ?_⟩
    intro y i xy yt hx
    by_contra hy
    have := fall x y i xy hx hy
    have := mono y t yt
    omega
  | succ q ih =>
    by_cases good : ∀ y i, x ⊆ y → y ⊆ t → H x i → H y i
    · exact ⟨t, xt, Subset.rfl, by simp, good⟩
    push Not at good
    obtain ⟨y, i, xy, yt, hx, hy⟩ := good
    obtain ⟨u, v, xu, uv, vt, wt, hu, hv⟩ := near x y t i xy yt hx hy
    have less := (fall u v i uv hu hv).trans_le (mono v t vt)
    obtain ⟨z, xz, zu, wz, ok⟩ := ih u xu (by omega)
    have ut := Subset.trans uv vt
    have zt := Subset.trans zu ut
    refine ⟨z, xz, zt, ?_, ok⟩
    have := card_sdiff_add_card_eq_card zu
    have := card_sdiff_add_card_eq_card ut
    have := card_sdiff_add_card_eq_card zt
    rw [Nat.mul_succ]
    omega

def safe (u x : Finset α) (i : β) : Prop :=
  ∀ y, x ∩ u ⊆ y → y ⊆ u → H y i

/- One positive computation per candidate top. This includes the case
   of arbitrary signals, subject to the cost of their positive versions. -/
theorem cover (P : Finset α → (β → Prop) → Prop) (T : Finset (Finset α))
    (mp : ∀ x g h, (∀ i, g i → h i) → P x g → P x h)
    (inc : ∀ x y, x ⊆ y → P x (H x) → P y (H y))
    (hit : ∀ x, P x (H x) → ∃ u ∈ T, x ⊆ u ∧ ∀ i, H x i → safe H u x i)
    (x : Finset α) :
    P x (H x) ↔ ∃ u ∈ T, P (x ∩ u) (safe H u x) := by
  constructor
  · intro yes
    obtain ⟨u, hu, xu, ok⟩ := hit x yes
    refine ⟨u, hu, ?_⟩
    rw [inter_eq_left.mpr xu]
    exact mp _ _ _ ok yes
  · rintro ⟨u, _, yes⟩
    apply inc _ _ inter_subset_left
    exact mp _ _ _ (fun i hi => hi _ Subset.rfl inter_subset_right) yes

theorem cut_at_top (F : Finset α → Prop) [DecidablePred F]
    (mono : ∀ a b, a ⊆ b → R a ≤ R b)
    (inc : ∀ a b, a ⊆ b → F a → F b)
    (T : Finset (Finset α))
    (hit : ∀ x, F x → ∃ u ∈ T, x ⊆ u ∧ R u = R x) (x : Finset α) :
    F x ↔ ∃ u ∈ T, 2*R u+1 ≤ 2*R (x ∩ u) + (if F (x ∩ u) then 1 else 0) := by
  classical
  constructor
  · intro hx
    obtain ⟨u, hu, xu, eq⟩ := hit x hx
    exact ⟨u, hu, by rw [inter_eq_left.mpr xu, eq, ite_eq_left hx]⟩
  · rintro ⟨u, _, high⟩
    apply inc _ _ inter_subset_left
    by_contra h
    rw [ite_eq_right h] at high
    have := mono (x ∩ u) u inter_subset_right
    omega

#print axioms trim
#print axioms cover
#print axioms cut_at_top
#print axioms trace
#print axioms bank_count
#print axioms expand
end HostBank
