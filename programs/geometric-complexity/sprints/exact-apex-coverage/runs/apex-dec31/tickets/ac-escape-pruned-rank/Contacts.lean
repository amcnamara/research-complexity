import Mathlib.Topology.Instances.Real.Lemmas
import Mathlib.Topology.Order.OrderClosed
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

/-! Consequences of nonnegative projected branches at exact contacts. -/

open Filter Topology

namespace PrunedRank

/-- At a zero-image terminal with nonzero slope difference and zero price
some nonzero summand vanishes individually. Include its weight in the vector. -/
theorem nonzero_summand {V I : Type} [AddCommGroup V] [Module ℝ V] [Fintype I]
    (v : I → V) (y : V →ₗ[ℝ] ℝ) (pos : ∀ i, 0 ≤ y (v i))
    (zero : y (∑ i, v i) = 0) (width : ∑ i, v i ≠ 0) :
    ∃ i, v i ≠ 0 ∧ y (v i) = 0 := by
  rw [map_sum] at zero
  have van := (Fintype.sum_eq_zero_iff_of_nonneg pos).mp zero
  by_contra contra
  apply width
  apply Finset.sum_eq_zero
  intro i _
  by_contra hi
  exact contra ⟨i, hi, congrFun van i⟩

inductive Action
  | left
  | right
  | keep

noncomputable def supplied (m : Action) (a b : ℝ) : ℝ :=
  match m with
  | .left => a
  | .right => b
  | .keep => min a b

/-- A fixed action at one comparison must work at both terminals.
The other incidences at each contact are allowed arbitrary nonnegative totals. -/
theorem two_contacts (m : Action) (a b c d r s : ℝ)
    (ha : 0 ≤ a) (hb : 0 < b) (hc : 0 < c) (hd : 0 ≤ d)
    (hr : 0 ≤ r) (hs : 0 ≤ s)
    (u : supplied m a b + r = 0) (v : supplied m c d + s = 0) :
    m = .keep ∧ a = 0 ∧ d = 0 := by
  cases m with
  | left =>
    change c + s = 0 at v
    linarith
  | right =>
    change b + r = 0 at u
    linarith
  | keep =>
    change min a b + r = 0 at u
    change min c d + s = 0 at v
    refine ⟨rfl, ?_, ?_⟩
    · rcases min_choice a b with h|h <;> linarith
    · rcases min_choice c d with h|h <;> linarith

/-- The surviving side is the lower envelope of some finite nonempty list.
Vanishing at the representative contact transfers to the triple. All forms
vanishing at the triple are positive multiples of the same gap. The result
does not assume the side retained all its original expressions. -/
theorem local_patch {I Y : Type} [Fintype I] [TopologicalSpace Y]
    (F : I → Y → ℝ) (f H : Y → ℝ) (c : I → ℝ) (r t : Y)
    (least : ∀ y, IsLeast (Set.range (fun i => F i y)) (f y))
    (contact : f r = 0) (link : ∀ i, F i r = 0 → F i t = 0)
    (nonneg : ∀ i, 0 ≤ F i t) (cont : ∀ i, ContinuousAt (F i) t)
    (pure : ∀ i, F i t = 0 → 0 < c i ∧ ∀ y, F i y = c i * H y) :
    ∃ a : ℝ, 0 < a ∧ ∀ᶠ y in 𝓝 t, 0 ≤ H y → f y = a * H y := by
  classical
  let S : Finset I := Finset.univ.filter (fun i => F i t = 0)
  have mem (i : I) : i ∈ S ↔ F i t = 0 := by simp [S]
  obtain ⟨i, hi⟩ := (least r).1
  have ne : S.Nonempty := ⟨i, (mem i).mpr (link i (hi.trans contact))⟩
  obtain ⟨j, hj, small⟩ := S.exists_min_image c ne
  have z := (mem j).mp hj
  obtain ⟨pos, eq⟩ := pure j z
  have lower : ∀ᶠ y in 𝓝 t, ∀ l, 0 ≤ H y → F j y ≤ F l y := by
    apply eventually_all.mpr
    intro l
    by_cases hl : l ∈ S
    · apply Eventually.of_forall
      intro y hy
      rw [eq y, (pure l ((mem l).mp hl)).2 y]
      exact mul_le_mul_of_nonneg_right (small l hl) hy
    · have strict : F j t < F l t := by
        rw [z]
        exact lt_of_le_of_ne (nonneg l) (Ne.symm (mt (mem l).mpr hl))
      exact ((cont j).eventually_lt (cont l) strict).mono (fun _ h _ => h.le)
  refine ⟨c j, pos, lower.mono ?_⟩
  intro y h hy
  rw [← eq y]
  apply le_antisymm ((least y).2 ⟨j, rfl⟩)
  obtain ⟨l, hl⟩ := (least y).1
  exact (h l hy).trans_eq hl

/-- Two nonempty disjoint supports contained in the triple would have to
repeat the chosen singleton pair if the third label does not occur
together with either of the first two. -/
theorem disjoint_triple {X : Type} (u v t : X) (A B : Set X)
    (neA : A.Nonempty) (neB : B.Nonempty)
    (disj : Disjoint A B) (sub : A ∪ B ⊆ {u,v,t})
    (avoid : t ∈ A ∪ B → u ∉ A ∪ B ∧ v ∉ A ∪ B) :
    (A = {u} ∧ B = {v}) ∨ (A = {v} ∧ B = {u}) := by
  obtain ⟨a, ha⟩ := neA
  obtain ⟨b, hb⟩ := neB
  have ab : a ≠ b := fun eq => Set.disjoint_left.mp disj ha (eq.symm ▸ hb)
  have shape (x : X) (h : x ∈ A ∪ B) : x = u ∨ x = v ∨ x = t := sub h
  have noT : t ∉ A ∪ B := by
    intro ht
    have only (x : X) (h : x ∈ A ∪ B) : x = t := by
      rcases shape x h with e|e|e
      · exact ((avoid ht).1 (e ▸ h)).elim
      · exact ((avoid ht).2 (e ▸ h)).elim
      · exact e
    exact ab ((only a (.inl ha)).trans (only b (.inr hb)).symm)
  have two (x : X) (h : x ∈ A ∪ B) : x = u ∨ x = v := by
    rcases shape x h with e|e|e
    · exact .inl e
    · exact .inr e
    · exact (noT (e ▸ h)).elim
  have pack (P Q : Set X) (p q : X) (hp : p ∈ P) (hq : q ∈ Q)
      (sep : Disjoint P Q) (pair : ∀ x ∈ P ∪ Q, x = p ∨ x = q) :
      P = {p} ∧ Q = {q} := by
    constructor
    · apply Set.Subset.antisymm _ (Set.singleton_subset_iff.mpr hp)
      intro x hx
      exact (pair x (.inl hx)).resolve_right fun e =>
        Set.disjoint_left.mp sep hx (e.symm ▸ hq)
    · apply Set.Subset.antisymm _ (Set.singleton_subset_iff.mpr hq)
      intro x hx
      exact (pair x (.inr hx)).resolve_left fun e =>
        Set.disjoint_left.mp sep (e.symm ▸ hp) hx
  rcases two a (.inl ha) with ea|ea <;> rcases two b (.inr hb) with eb|eb
  · exact (ab (ea.trans eb.symm)).elim
  · exact .inl (pack A B u v (ea ▸ ha) (eb ▸ hb) disj two)
  · exact .inr (pack A B v u (ea ▸ ha) (eb ▸ hb) disj fun x hx => (two x hx).symm)
  · exact (ab (ea.trans eb.symm)).elim

/-- For all ratios at once, at most one comparison ties at the contact
and the others use their fixed sides throughout one common neighborhood. -/
theorem other_group {I Y : Type} [Finite I] [TopologicalSpace Y]
    (r : I → ℝ) (inj : Function.Injective r) (f g : Y → ℝ) (t : Y)
    (sep : f t ≠ 0 ∨ g t ≠ 0) (cf : ContinuousAt f t)
    (cg : ∀ i, ContinuousAt (fun y => r i * g y) t) :
    Set.Subsingleton {i | f t = r i * g t} ∧
      ∀ᶠ y in 𝓝 t, ∀ i,
        (f t < r i * g t → min (f y) (r i * g y) = f y) ∧
        (r i * g t < f t → min (f y) (r i * g y) = r i * g y) := by
  constructor
  · intro i hi j hj
    change f t = r i * g t at hi
    change f t = r j * g t at hj
    have nz : g t ≠ 0 := by
      intro z
      rw [z, mul_zero] at hi
      exact sep.elim (fun h => h hi) (fun h => h z)
    exact inj (mul_right_cancel₀ nz (hi.symm.trans hj))
  · apply eventually_all.mpr
    intro i
    rcases lt_trichotomy (f t) (r i * g t) with h|h|h
    · exact (cf.eventually_lt (cg i) h).mono fun _ hy =>
        ⟨fun _ => min_eq_left hy.le, fun h' => (not_lt.mpr h.le h').elim⟩
    · apply Eventually.of_forall
      exact fun _ => ⟨fun h' => (h'.ne h).elim, fun h' => (h'.ne h.symm).elim⟩
    · exact ((cg i).eventually_lt cf h).mono fun _ hy =>
        ⟨fun h' => (not_lt.mpr h.le h').elim, fun _ => min_eq_right hy.le⟩

#print axioms nonzero_summand
#print axioms two_contacts
#print axioms local_patch
#print axioms disjoint_triple
#print axioms other_group

end PrunedRank
