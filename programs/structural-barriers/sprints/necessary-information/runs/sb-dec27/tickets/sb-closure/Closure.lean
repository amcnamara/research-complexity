import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Powerset
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.LinearAlgebra.Basis.VectorSpace
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring

open Module Finset
open scoped Classical
noncomputable section
namespace RowUnion

/-!
Finite rank argument for closure.md, equations (1) to (3). U indexes
the union of possible rows. C is the type of columns and A the type
of addresses in a table. All counts here are sums of real indicators.
-/

variable {U C A T : Type}

def agrees (x : U → C → Bool) (s : Finset C) (b : C → Bool) (u : U) : Prop :=
  ∀ i ∈ s, x u i = b i

def pat (x : U → C → Bool) (s : Finset C) (b : C → Bool) : U → ℝ :=
  fun u => if agrees x s b u then 1 else 0

def gens (x : U → C → Bool) (d : ℕ) : Set (U → ℝ) :=
  {f | ∃ (s : Finset C) (b : C → Bool), s.card ≤ d ∧ f = pat x s b}

def low (x : U → C → Bool) (d : ℕ) := Submodule.span ℝ (gens x d)

variable {x : U → C → Bool} {d e : ℕ}

lemma pat_mem (x : U → C → Bool) {s : Finset C} (b : C → Bool) (hs : s.card ≤ d) :
    pat x s b ∈ low x d :=
  Submodule.subset_span ⟨s, b, hs, rfl⟩

lemma span_mul {S R : Set (U → ℝ)} (W : Submodule ℝ (U → ℝ))
    (base : ∀ f ∈ S, ∀ g ∈ R, f * g ∈ W)
    {f g} (hf : f ∈ Submodule.span ℝ S) (hg : g ∈ Submodule.span ℝ R) :
    f * g ∈ W := by
  induction hf using Submodule.span_induction with
  | mem f hf =>
    induction hg using Submodule.span_induction with
    | mem g hg => exact base f hf g hg
    | zero => simp
    | add a b _ _ ha hb => rw [mul_add]; exact W.add_mem ha hb
    | smul c a _ ha => rw [mul_smul_comm]; exact W.smul_mem c ha
  | zero => simp
  | add a b _ _ ha hb => rw [add_mul]; exact W.add_mem ha hb
  | smul c a _ ha => rw [smul_mul_assoc]; exact W.smul_mem c ha

lemma pat_join (x : U → C → Bool) (s t : Finset C) (b c : C → Bool)
    {v : U} (hs : agrees x s b v) (ht : agrees x t c v) :
    pat x s b * pat x t c = pat x (s ∪ t) (x v) := by
  funext u
  have hh : agrees x (s ∪ t) (x v) u ↔ agrees x s b u ∧ agrees x t c u := by
    constructor
    · intro h
      exact ⟨fun i hi => (h i (mem_union_left _ hi)).trans (hs i hi),
        fun i hi => (h i (mem_union_right _ hi)).trans (ht i hi)⟩
    · rintro ⟨h, k⟩ i hi
      rcases mem_union.mp hi with hi | hi
      · exact (h i hi).trans (hs i hi).symm
      · exact (k i hi).trans (ht i hi).symm
  simp only [Pi.mul_apply, pat, hh]
  split_ifs <;> simp_all

lemma low_mul {f g} (hf : f ∈ low x d) (hg : g ∈ low x e) :
    f * g ∈ low x (d + e) := by
  refine span_mul _ ?_ hf hg
  rintro _ ⟨s, b, hs, rfl⟩ _ ⟨t, c, ht, rfl⟩
  by_cases h : ∃ v, agrees x s b v ∧ agrees x t c v
  · obtain ⟨v, hv, hv'⟩ := h
    rw [pat_join x s t b c hv hv']
    exact pat_mem x _ ((card_union_le _ _).trans (Nat.add_le_add hs ht))
  · have hz : pat x s b * pat x t c = 0 := by
      funext u
      by_cases ha : agrees x s b u
      · have hb : ¬ agrees x t c u := fun hb => h ⟨u, ha, hb⟩
        simp [pat, hb]
      · simp [pat, ha]
    rw [hz]
    exact Submodule.zero_mem _

variable [Fintype A]

def Matches (x : U → C → Bool) (rows : T → A → U) (k : ℕ) : Prop :=
  ∀ t t' (s : Finset C) (b : C → Bool), s.card ≤ k →
    (∑ a, pat x s b (rows t a)) = ∑ a, pat x s b (rows t' a)

lemma Matches.sums {rows : T → A → U} {k : ℕ} (same : Matches x rows k)
    (t t' : T) {f : U → ℝ} (hf : f ∈ low x k) :
    (∑ a, f (rows t a)) = ∑ a, f (rows t' a) := by
  unfold low at hf
  induction hf using Submodule.span_induction with
  | mem f hf =>
    obtain ⟨s, b, hs, rfl⟩ := hf
    exact same t t' s b hs
  | zero => simp
  | add f g _ _ h j => simp only [Pi.add_apply, sum_add_distrib, h, j]
  | smul a f _ h => simp only [Pi.smul_apply, smul_eq_mul, ← mul_sum, h]

/-- Equation (1). A polynomial vanishing on one table vanishes on
every other by equality of its sum of squares. -/
theorem rank_bound (rows : T → A → U) (t₀ : T)
    (cover : ∀ u, ∃ t a, rows t a = u)
    (same : Matches x rows (d+d)) :
    finrank ℝ (low x d) ≤ Fintype.card A := by
  let ρ : low x d →ₗ[ℝ] (A → ℝ) :=
    { toFun := fun f a => f.val (rows t₀ a)
      map_add' := fun _ _ => rfl
      map_smul' := fun _ _ => rfl }
  have inj : Function.Injective ρ := by
    apply (injective_iff_map_eq_zero ρ).mpr
    intro f hf
    have zero : ∀ a, f.val (rows t₀ a) = 0 := fun a => congrFun hf a
    apply Subtype.ext
    funext u
    obtain ⟨t, a, rfl⟩ := cover u
    have sumzero : (∑ i, f.val (rows t i) * f.val (rows t i)) = 0 := by
      have h := same.sums t t₀ (low_mul f.property f.property)
      simpa [zero] using h
    have allzero := (sum_eq_zero_iff_of_nonneg (fun i _ => mul_self_nonneg
      (f.val (rows t i)))).mp sumzero
    simpa using allzero a (mem_univ a)
  simpa using LinearMap.finrank_le_finrank_of_injective inj

variable [Fintype U]

/-- A set of columns realizing every pattern supplies the identity matrix
on its d-subsets by restricting to rows having exactly those ones. -/
theorem shattered (s : Finset C)
    (full : ∀ b, ∃ u, agrees x s b u) (d : ℕ) :
    s.card.choose d ≤ finrank ℝ (low x d) := by
  let J := ↥(s.powersetCard d)
  let f : J → U → ℝ := fun j => pat x j.val (fun _ => true)
  have independent : LinearIndependent ℝ f := by
    rw [Fintype.linearIndependent_iff]
    intro w hw i
    obtain ⟨u, hu⟩ := full (fun c => decide (c ∈ i.val))
    have diag : ∀ j : J, f j u = if j = i then 1 else 0 := by
      intro j
      have hj := mem_powersetCard.mp j.property
      have hi := mem_powersetCard.mp i.property
      have eq : agrees x j.val (fun _ => true) u ↔ j = i := by
        constructor
        · intro h
          apply Subtype.ext
          apply eq_of_subset_of_card_le _ (hi.2.trans hj.2.symm).le
          intro c hc
          exact of_decide_eq_true ((hu c (hj.1 hc)).symm.trans (h c hc))
        · rintro rfl c hc
          rw [hu c (hj.1 hc)]
          exact decide_eq_true hc
      simp only [f, pat, eq]
    have ev := congrFun hw u
    rw [sum_apply, sum_eq_single i] at ev
    · simpa [diag] using ev
    · intro j _ hji
      simp [diag, hji]
    · simp
  have contained : Submodule.span ℝ (Set.range f) ≤ low x d := by
    apply Submodule.span_le.mpr
    rintro _ ⟨j, rfl⟩
    exact pat_mem x _ (mem_powersetCard.mp j.property).2.le
  have le := Submodule.finrank_mono contained
  rw [finrank_span_eq_card independent] at le
  simpa [J] using le

omit [Fintype U] in
lemma flip {s : Finset C} {i : C} (hi : i ∈ s) (b : C → Bool)
    {z : Bool} (hne : b i ≠ z) :
    pat x s b = pat x (s.erase i) b - pat x s (Function.update b i z) := by
  funext u
  have first : agrees x s b u ↔ agrees x (s.erase i) b u ∧ x u i = b i := by
    constructor
    · exact fun h => ⟨fun j hj => h j (mem_erase.mp hj).2, h i hi⟩
    · rintro ⟨h, h'⟩ j hj
      by_cases e : j = i
      · exact e.symm ▸ h'
      · exact h j (mem_erase.mpr ⟨e, hj⟩)
  have second : agrees x s (Function.update b i z) u ↔
      agrees x (s.erase i) b u ∧ x u i ≠ b i := by
    have flipBit : x u i = z ↔ x u i ≠ b i := by
      revert hne
      cases z <;> cases b i <;> cases x u i <;> simp
    rw [← flipBit]
    constructor
    · intro h
      refine ⟨?_, by simpa using h i hi⟩
      intro j hj
      simpa [Function.update_of_ne (mem_erase.mp hj).1] using h j (mem_erase.mp hj).2
    · rintro ⟨h, h'⟩ j hj
      by_cases e : j = i
      · subst j
        simpa using h'
      · simpa [Function.update_of_ne e] using h j (mem_erase.mpr ⟨e, hj⟩)
  simp only [Pi.sub_apply, pat, first, second]
  by_cases a : agrees x (s.erase i) b u <;> by_cases c : x u i = b i <;> simp [a, c]

omit [Fintype U] in
lemma propagate (s : Finset C) (b₀ : C → Bool) (absent : ∀ u, ¬agrees x s b₀ u)
    (smaller : ∀ i ∈ s, ∀ b, pat x (s.erase i) b ∈ low x e)
    (vary : Finset C) (b : C → Bool) (fixed : ∀ i ∈ s, i ∉ vary → b i = b₀ i) :
    pat x s b ∈ low x e := by
  induction vary using Finset.induction_on generalizing b with
  | empty =>
    have eq : pat x s b = 0 := by
      funext u
      have no : ¬agrees x s b u :=
        fun h => absent u fun i hi => (h i hi).trans (fixed i hi (by simp))
      simp [pat, no]
    rw [eq]
    exact Submodule.zero_mem _
  | @insert i v _ ih =>
    by_cases change : i ∈ s ∧ b i ≠ b₀ i
    · rw [flip change.1 b change.2]
      apply (low x e).sub_mem (smaller i change.1 b)
      apply ih
      intro j hj hv
      by_cases hji : j = i
      · subst j
        simp
      · rw [Function.update_of_ne hji]
        exact fixed j hj (by simp [hji, hv])
    · apply ih
      intro j hj hv
      by_cases hji : j = i
      · subst j
        exact by_contra fun h => change ⟨hj, h⟩
      · exact fixed j hj (by simp [hji, hv])

theorem reduce_degree (small : finrank ℝ (low x d) < e.choose d)
    (s : Finset C) (b : C → Bool) : pat x s b ∈ low x e := by
  induction s using Finset.strongInductionOn generalizing b with
  | _ s ih =>
    by_cases hs : s.card ≤ e
    · exact pat_mem x b hs
    have failure : ¬∀ c, ∃ u, agrees x s c u := fun h =>
      (not_le_of_gt small) ((Nat.choose_le_choose _ (le_of_not_ge hs)).trans (shattered s h d))
    push_neg at failure
    obtain ⟨c, hc⟩ := failure
    exact propagate s c hc (fun i hi => ih _ (erase_ssubset hi)) s b
      (fun _ h h' => False.elim (h' h))

/-- Splitting a pattern and expanding in bases of two spaces suffices.
This is an upper bound, so products need not be independent. -/
lemma rank_add (x : U → C → Bool) (d e : ℕ) :
    finrank ℝ (low x (d+e)) ≤ finrank ℝ (low x d) * finrank ℝ (low x e) := by
  let v := fun j => (low x j).subtype ∘ (finBasis ℝ (low x j))
  have spans : ∀ j, Submodule.span ℝ (Set.range (v j)) = low x j := by
    intro j
    unfold v
    rw [Set.range_comp, Submodule.span_image, Basis.span_eq, Submodule.map_subtype_top]
  let w : Fin (finrank ℝ (low x d)) × Fin (finrank ℝ (low x e)) → U → ℝ :=
    fun ij => v d ij.1 * v e ij.2
  have le : low x (d+e) ≤ Submodule.span ℝ (Set.range w) := by
    apply Submodule.span_le.mpr
    rintro _ ⟨s, b, hs, rfl⟩
    obtain ⟨r, hr, size⟩ := exists_subset_card_eq (min_le_right d s.card)
    have left : pat x r b ∈ Submodule.span ℝ (Set.range (v d)) := by
      rw [spans]
      exact pat_mem x b (size.le.trans (min_le_left _ _))
    have right : pat x (s \ r) b ∈ Submodule.span ℝ (Set.range (v e)) := by
      rw [spans]
      apply pat_mem
      rw [card_sdiff hr, size]
      omega
    have split : pat x s b = pat x r b * pat x (s \ r) b := by
      funext u
      have iff : agrees x s b u ↔ agrees x r b u ∧ agrees x (s \ r) b u := by
        constructor
        · exact fun h => ⟨fun i hi => h i (hr hi), fun i hi => h i (mem_sdiff.mp hi).1⟩
        · rintro ⟨h, h'⟩ i hi
          by_cases hir : i ∈ r
          · exact h i hir
          · exact h' i (mem_sdiff.mpr ⟨hi, hir⟩)
      simp only [Pi.mul_apply, pat, iff]
      by_cases a : agrees x r b u <;> by_cases c : agrees x (s \ r) b u <;> simp [a, c]
    rw [split]
    refine span_mul _ ?_ left right
    rintro _ ⟨i, rfl⟩ _ ⟨j, rfl⟩
    exact Submodule.subset_span ⟨(i, j), rfl⟩
  refine (Submodule.finrank_mono le).trans ?_
  simpa using (finrank_range_le_card (R := ℝ) w)

lemma rank_power (x : U → C → Bool) (d q : ℕ) (hq : 0 < q) :
    finrank ℝ (low x (q*d)) ≤ finrank ℝ (low x d) ^ q := by
  induction q with
  | zero => omega
  | succ q ih =>
    by_cases hz : q = 0
    · subst q
      rw [Nat.zero_add, Nat.one_mul, pow_one]
    rw [Nat.succ_mul, pow_succ]
    exact (rank_add x (q*d) d).trans (Nat.mul_le_mul_right _ (ih (by omega)))

variable [Fintype C]

theorem all_rows (separates : Function.Injective x)
    (small : finrank ℝ (low x d) < e.choose d) :
    low x e = ⊤ := by
  apply top_unique
  intro f _
  have agree : ∀ v u, agrees x univ (x u) v ↔ v = u := by
    intro v u
    constructor
    · exact fun h => separates (funext fun i => h i (mem_univ i))
    · rintro rfl i _
      rfl
  have eq : f = ∑ u, f u • pat x univ (x u) := by
    funext v
    simp only [sum_apply, Pi.smul_apply, smul_eq_mul, pat, agree]
    simp
  rw [eq]
  exact (low x e).sum_mem fun u _ => (low x e).smul_mem _ (reduce_degree small _ _)

/-- Finite form of (2) and (3). All tables are distinct and every indexed
row occurs. Any q with the displayed binomial inequality works. -/
theorem profile_bound [Fintype T] {k q : ℕ}
    (rows : T → A → U) (t₀ : T)
    (separates : Function.Injective x) (distinct : Function.Injective rows)
    (cover : ∀ u, ∃ t a, rows t a = u) (same : Matches x rows k)
    (hd : d+d ≤ k) (hq : 0 < q) (large : Fintype.card A < (q*d).choose d) :
    Fintype.card U ≤ (Fintype.card A)^q ∧
    Fintype.card T ≤ (Fintype.card A)^(q * Fintype.card A) := by
  have match' : Matches x rows (d+d) := fun t t' s b hs => same t t' s b (hs.trans hd)
  have rank := rank_bound rows t₀ cover match'
  have bound := (rank_power x d q hq).trans (Nat.pow_le_pow_left rank q)
  rw [all_rows separates (rank.trans_lt large), finrank_top, finrank_pi] at bound
  refine ⟨bound, ?_⟩
  have h := Fintype.card_le_of_injective rows distinct
  rw [Fintype.card_fun] at h
  rw [pow_mul]
  exact h.trans (Nat.pow_le_pow_left bound _)

#print axioms rank_bound
#print axioms shattered
#print axioms reduce_degree
#print axioms rank_power
#print axioms all_rows
#print axioms profile_bound

end RowUnion
end
