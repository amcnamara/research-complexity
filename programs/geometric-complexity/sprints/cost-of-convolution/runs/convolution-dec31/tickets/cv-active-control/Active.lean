import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Max
import Mathlib.Data.Fintype.Powerset
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Fixed-table active-rank inequality. The proof uses finite nonnegative
dependencies and does not assume a ray decomposition. The geometric
support identity and the external rank lower bound are separate inputs. -/
namespace Active
open Finset Module
noncomputable section
variable {I E : Type*} [Fintype I] [AddCommGroup E] [Module ℝ E]

def live (x : I → ℝ) := univ.filter fun i => 0 < x i

@[simp] lemma live_iff (x : I → ℝ) (i : I) : i ∈ live x ↔ 0 < x i := by
  simp [live]

def Bal (d : I → E) (x : I → ℝ) : Prop :=
  (∀ i, 0 ≤ x i) ∧ (∑ i, x i • d i) = 0

lemma off {x : I → ℝ} (hx : ∀ i, 0 ≤ x i) {i : I} (hi : i ∉ live x) :
    x i = 0 := le_antisymm (le_of_not_gt (mt (live_iff x i).mpr hi)) (hx i)

/-- A signed dependence with a positive entry gives a strict support reduction. -/
lemma boundary {x u : I → ℝ} (hx : ∀ i, 0 ≤ x i)
    (hu : ∀ i, i ∉ live x → u i = 0) (pos : (live u).Nonempty) :
    ∃ c : ℝ, 0 < c ∧ (∀ i, 0 ≤ x i - c * u i) ∧
      live (fun i => x i - c * u i) ⊂ live x := by
  obtain ⟨j, hj, least⟩ := (live u).exists_min_image (fun i => x i / u i) pos
  have hjp := (live_iff u j).mp hj
  have hjx : j ∈ live x := by
    by_contra h
    exact hjp.ne' (hu j h)
  have cp := div_pos ((live_iff x j).mp hjx) hjp
  refine ⟨x j / u j, cp, ?_, ?_⟩
  · intro i
    apply sub_nonneg.mpr
    by_cases h : 0 < u i
    · exact (le_div_iff₀ h).mp (least i ((live_iff u i).mpr h))
    · exact (mul_nonpos_of_nonneg_of_nonpos cp.le (le_of_not_gt h)).trans (hx i)
  · refine ⟨?_, fun h => ?_⟩
    · intro i hi
      by_contra n
      simpa [off hx n, hu i n] using (live_iff _ i).mp hi
    · have hp : 0 < x j - x j / u j * u j := (live_iff _ j).mp (h hjx)
      simp [div_mul_cancel₀ _ hjp.ne'] at hp

lemma residual {d : I → E} {x u : I → ℝ} (hx : Bal d x)
    (hu : ∑ i, u i • d i = 0) (c : ℝ) (hp : ∀ i, 0 ≤ x i - c * u i) :
    Bal d (fun i => x i - c * u i) := by
  refine ⟨hp, ?_⟩
  simp only [sub_smul, mul_smul, sum_sub_distrib, ← smul_sum, hu, hx.2,
    smul_zero, sub_zero]

/-- Any signed zero-mass dependence on an inclusion-minimal positive
support is zero. -/
theorem rigid {d : I → E} {x : I → ℝ} (hx : Bal d x)
    (minimal : ∀ y, Bal d y → (live y).Nonempty → ¬live y ⊂ live x)
    {u : I → ℝ} (hu : ∀ i, i ∉ live x → u i = 0)
    (rel : ∑ i, u i • d i = 0) (mass : ∑ i, u i = 0) :
    ∀ i, u i = 0 := by
  by_cases pos : (live u).Nonempty
  · obtain ⟨c, _, hp, sub⟩ := boundary hx.1 hu pos
    have nz : (live fun i => x i - c * u i).Nonempty := by
      obtain ⟨j, hj⟩ := pos
      have jx : j ∈ live x := by
        by_contra hn
        exact ((live_iff u j).mp hj).ne' (hu j hn)
      have hsum : 0 < ∑ i, x i :=
        sum_pos' (fun i _ => hx.1 i) ⟨j, mem_univ _, (live_iff x j).mp jx⟩
      by_contra he
      have hz : (∑ i, (x i - c * u i)) = 0 :=
        sum_eq_zero fun i _ => off (x := fun i => x i - c * u i) hp (fun h => he ⟨i, h⟩)
      rw [sum_sub_distrib, ← mul_sum, mass, mul_zero, sub_zero] at hz
      exact hsum.ne' hz
    exact False.elim (minimal _ (residual hx rel c hp) nz sub)
  · have hn : ∀ i, 0 ≤ -u i := fun i => neg_nonneg.mpr
      (le_of_not_gt fun h => pos ⟨i, (live_iff u i).mpr h⟩)
    have hz : (∑ i, -u i) = 0 := by rw [sum_neg_distrib, mass, neg_zero]
    exact fun i => neg_eq_zero.mp
      ((sum_eq_zero_iff_of_nonneg (fun i _ => hn i)).mp hz i (mem_univ _))

/-- Only the dimension of the space containing the used vectors enters. -/
theorem minimal_card {d : I → E} {y : I → ℝ} (hy : Bal d y)
    (minimal : ∀ z, Bal d z → (live z).Nonempty → ¬live z ⊂ live y)
    (A : Submodule ℝ E) [FiniteDimensional ℝ A] (hA : ∀ i ∈ live y, d i ∈ A) :
    (live y).card ≤ finrank ℝ A + 1 := by
  classical
  let v : live y → A × ℝ := fun i => (⟨d i, hA i i.property⟩, 1)
  have lin : LinearIndependent ℝ v := by
    apply Fintype.linearIndependent_iff.mpr
    intro g hg i
    let u : I → ℝ := fun j => if h : j ∈ live y then g ⟨j, h⟩ else 0
    have ho : ∀ j, j ∉ live y → u j = 0 := fun j hn => by simp only [u, dif_neg hn]
    have extg : ∀ j : live y, u j = g j := fun j => by simp only [u, dif_pos j.property]
    have hd : ∑ j, u j • d j = 0 := by
      rw [← sum_subset (subset_univ (live y)) (by intro j _ hn; rw [ho j hn, zero_smul]),
        sum_subtype (F := inferInstanceAs (Fintype ↥(live y))) (live y) (fun j => Iff.rfl)]
      have h := congrArg (fun p : A × ℝ => (p.1 : E)) hg
      simpa [Prod.fst_sum, Submodule.coe_sum, v, extg] using h
    have hm : ∑ j, u j = 0 := by
      rw [← sum_subset (subset_univ (live y)) (fun j _ hn => ho j hn),
        sum_subtype (F := inferInstanceAs (Fintype ↥(live y))) (live y) (fun j => Iff.rfl)]
      have h := congrArg Prod.snd hg
      simpa [Prod.snd_sum, v, extg] using h
    exact (extg i).symm.trans (rigid hy minimal ho hd hm i)
  simpa only [Fintype.card_coe, finrank_prod, finrank_self] using
    lin.fintype_card_le_finrank

lemma small {d : I → E} {x : I → ℝ} (hx : Bal d x) (ne : (live x).Nonempty)
    (A : Submodule ℝ E) [FiniteDimensional ℝ A] (hA : ∀ i ∈ live x, d i ∈ A) :
    ∃ y, Bal d y ∧ (live y).Nonempty ∧ live y ⊆ live x ∧
      (live y).card ≤ finrank ℝ A + 1 := by
  classical
  let pool := (live x).powerset.filter fun s =>
    s.Nonempty ∧ ∃ y, Bal d y ∧ live y = s
  have member : ∀ z, Bal d z → (live z).Nonempty → live z ⊆ live x → live z ∈ pool :=
    fun z hz hn hs => mem_filter.mpr ⟨mem_powerset.mpr hs, hn, z, hz, rfl⟩
  obtain ⟨s, hs, least⟩ := pool.exists_min_image card ⟨_, member x hx ne Subset.rfl⟩
  obtain ⟨hsx, hne, y, hy, rfl⟩ := mem_filter.mp hs
  have sub := mem_powerset.mp hsx
  refine ⟨y, hy, hne, sub, minimal_card hy ?_ A (fun i hi => hA i (sub hi))⟩
  intro z hz hn hsub
  exact not_le_of_gt (card_lt_card hsub)
    (least _ (member z hz hn (Subset.trans hsub.1 sub)))

/-- A label costs one profile even if many facets use it. -/
abbrev Label (I : Type*) (t : ℕ) := {s : Finset I // s.Nonempty ∧ s.card ≤ t}

variable {t : ℕ}

/-- One balanced vector per realizable support suffices. -/
lemma labels (d : I → E) (t : ℕ) :
    ∃ a : Label I t → I → ℝ, (∀ j, Bal d (a j)) ∧
      ∀ y, Bal d y → (live y).Nonempty → (live y).card ≤ t →
        ∃ j, live (a j) = live y := by
  classical
  have ex : ∀ j : Label I t, ∃ x, Bal d x ∧
      ((∃ y, Bal d y ∧ live y = j.val) → live x = j.val) := by
    intro j
    by_cases h : ∃ y, Bal d y ∧ live y = j.val
    · obtain ⟨y, hy, he⟩ := h
      exact ⟨y, hy, fun _ => he⟩
    · exact ⟨fun _ => 0, by simp [Bal], fun he => (h he).elim⟩
  choose a ha using ex
  refine ⟨a, fun j => (ha j).1, ?_⟩
  intro y hy hn hc
  let j : Label I t := ⟨live y, hn, hc⟩
  exact ⟨j, (ha j).2 ⟨y, hy, rfl⟩⟩

variable {J : Type*} [Fintype J]

/-- All multipliers of low active rank lie in one common finite cone.
The containing subspace A may differ with the multiplier. -/
theorem commonCone {d : I → E} (a : J → I → ℝ) (ha : ∀ j, Bal d (a j))
    (cover : ∀ y, Bal d y → (live y).Nonempty → (live y).card ≤ t →
      ∃ j, live (a j) = live y)
    (A : Submodule ℝ E) [FiniteDimensional ℝ A] (lt : finrank ℝ A < t)
    (x : I → ℝ) (hx : Bal d x) (hA : ∀ i ∈ live x, d i ∈ A) :
    ∃ c : J → ℝ, (∀ j, 0 ≤ c j) ∧ ∀ i, x i = ∑ j, c j * a j i := by
  classical
  generalize he : live x = s
  induction s using Finset.strongInductionOn generalizing x with
  | _ s ih =>
    subst s
    by_cases hn : (live x).Nonempty
    · obtain ⟨y, hy, ne, sub, bound⟩ := small hx hn A hA
      obtain ⟨j, hj⟩ := cover y hy ne (bound.trans lt)
      rw [← hj] at ne sub
      have ho : ∀ i, i ∉ live x → a j i = 0 :=
        fun _ hi => off (ha j).1 (fun h => hi (sub h))
      obtain ⟨p, hp, nn, dec⟩ := boundary hx.1 ho ne
      obtain ⟨c, hc, eq⟩ := ih _ dec _ (residual hx (ha j).2 p nn)
        (fun i hi => hA i (dec.1 hi)) rfl
      refine ⟨fun l => c l + if l = j then p else 0,
        fun l => add_nonneg (hc l) (ite_nonneg hp.le le_rfl), ?_⟩
      intro i
      simp only [add_mul, sum_add_distrib, ite_mul, zero_mul, sum_ite_eq',
        mem_univ, if_true]
      linarith [eq i]
    · refine ⟨fun _ => 0, fun _ => le_rfl, ?_⟩
      intro i
      rw [off hx.1 (fun h => hn ⟨i, h⟩)]
      simp

variable {V F : Type*}

/-- If an array is used at two facets, their diagonal columns agree.
Only zeros at actual incidences are needed. -/
theorem sharedFactor (A : J → V → F → ℝ) (c : F → J → ℝ) (S : F → V → ℝ)
    (nn : ∀ j x g, 0 ≤ A j x g)
    (rect : ∀ j x y f g, A j x f - A j y f - A j x g + A j y g = 0)
    (hc : ∀ f j, 0 ≤ c f j) (tight : ∀ f, ∃ y, S f y = 0)
    (diag : ∀ f x, S f x = ∑ j, c f j * A j x f) :
    ∃ U : J → V → ℝ, (∀ j x, 0 ≤ U j x) ∧
      ∀ f x, S f x = ∑ j, c f j * U j x := by
  classical
  have van : ∀ f j, 0 < c f j → ∃ y, A j y f = 0 := by
    intro f j hj
    obtain ⟨y, hy⟩ := tight f
    rw [diag] at hy
    have h := (sum_eq_zero_iff_of_nonneg
      (fun k _ => mul_nonneg (hc f k) (nn k y f))).mp hy j (mem_univ _)
    exact ⟨y, (mul_eq_zero.mp h).resolve_left hj.ne'⟩
  have single : ∀ j, ∃ u : V → ℝ, (∀ x, 0 ≤ u x) ∧
      ∀ f, 0 < c f j → ∀ x, A j x f = u x := by
    intro j
    by_cases used : ∃ g, 0 < c g j
    · obtain ⟨g, hg⟩ := used
      refine ⟨fun x => A j x g, fun x => nn j x g, ?_⟩
      intro f hf x
      obtain ⟨y, hy⟩ := van f j hf
      obtain ⟨z, hz⟩ := van g j hg
      linarith [rect j x y f g, rect j z y f g, nn j z f, nn j y g]
    · exact ⟨fun _ => 0, fun _ => le_rfl, fun f hf => (used ⟨f, hf⟩).elim⟩
  choose U hU using single
  refine ⟨U, fun j => (hU j).1, ?_⟩
  intro f x
  rw [diag]
  apply sum_congr rfl
  intro j _
  rcases (hc f j).eq_or_lt with h | h
  · simp [← h]
  · rw [(hU j).2 f h]

variable {G : Type*}

/-- Coordinates of the slack restrictions on the chosen spanning list. -/
def delta (Y : I → V → G → ℝ) (i : I) (x y : V) (f g : G) :=
  Y i x f - Y i y f - Y i x g + Y i y g

lemma delta_sum (Y : I → V → G → ℝ) (u : I → ℝ) (x y : V) (f g : G) :
    (∑ i, u i • delta Y i) x y f g =
      (∑ i, u i * Y i x f) - (∑ i, u i * Y i y f) -
      (∑ i, u i * Y i x g) + (∑ i, u i * Y i y g) := by
  simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, delta,
    mul_add, mul_sub, sum_add_distrib, sum_sub_distrib]

open scoped Classical in
theorem labelCount (I : Type*) [Fintype I] (t : ℕ) :
    Fintype.card (Label I t) =
      ∑ k ∈ range t, (Fintype.card I).choose (k + 1) := by
  let block := fun k => powersetCard (k+1) (univ : Finset I)
  have hd : (↑(range t) : Set ℕ).PairwiseDisjoint block := by
    intro k _ l _ hkl
    refine disjoint_left.mpr ?_
    intro s hs ht
    have e := (mem_powersetCard.mp hs).2.symm.trans (mem_powersetCard.mp ht).2
    exact hkl (Nat.succ.inj e)
  have allSets : univ.filter (fun s : Finset I => s.Nonempty ∧ s.card ≤ t) =
      (range t).biUnion block := by
    ext s
    simp only [mem_filter, mem_univ, true_and, mem_biUnion, block, mem_range,
      mem_powersetCard, subset_univ, card_pos.symm]
    constructor
    · rintro ⟨h, ht⟩
      exact ⟨s.card - 1, by omega, by omega⟩
    · rintro ⟨k, hk, he⟩
      omega
  unfold Label
  rw [Fintype.card_subtype, allSets, card_biUnion hd]
  simp [block]

open scoped Classical in
/-- F indexes just the rows with a chosen low-rank certificate.
G indexes the entire table, including columns for untested facets. -/
theorem lowRows [Fintype V] [Fintype G]
    (Y : I → V → G → ℝ) (w : F → I → ℝ) (S : F → V → ℝ)
    (T : F → G → ℝ) (σ : F → G) (t : ℕ)
    (nn : ∀ i x g, 0 ≤ Y i x g) (hw : ∀ f i, 0 ≤ w f i)
    (tight : ∀ f, ∃ y, S f y = 0) (diag : ∀ f, T f (σ f) = 0)
    (support : ∀ f x g, ∑ i, w f i * Y i x g = S f x + T f g)
    (rank : ∀ f, finrank ℝ (Submodule.span ℝ (delta Y '' ↑(live (w f)))) < t) :
    ∃ (c : F → Label I t → ℝ) (U : Label I t → V → ℝ),
      (∀ f j, 0 ≤ c f j) ∧ (∀ j x, 0 ≤ U j x) ∧
      ∀ f x, S f x = ∑ j, c f j * U j x := by
  obtain ⟨a, ha, cover⟩ := labels (delta Y) t
  have bal : ∀ f, Bal (delta Y) (w f) := by
    intro f
    refine ⟨hw f, ?_⟩
    funext x y g h
    rw [delta_sum, support, support, support, support]
    simp only [Pi.zero_apply]
    ring
  have joint : ∀ f, ∃ c : Label I t → ℝ, (∀ j, 0 ≤ c j) ∧
      ∀ i, w f i = ∑ j, c j * a j i := by
    intro f
    exact commonCone a ha cover _ (rank f) _ (bal f)
      (fun i hi => Submodule.subset_span ⟨i, hi, rfl⟩)
  choose c hc using joint
  let A : Label I t → V → F → ℝ := fun j x f => ∑ i, a j i * Y i x (σ f)
  have hA : ∀ j x f, 0 ≤ A j x f :=
    fun j x f => sum_nonneg fun i _ => mul_nonneg ((ha j).1 i) (nn i x (σ f))
  have rect : ∀ j x y f g, A j x f - A j y f - A j x g + A j y g = 0 := by
    intro j x y f g
    unfold A
    rw [← delta_sum, (ha j).2]
    rfl
  have onDiag : ∀ f x, S f x = ∑ j, c f j * A j x f := by
    intro f x
    have e := support f x (σ f)
    rw [diag, add_zero] at e
    rw [← e]
    unfold A
    simp only [(hc f).2, sum_mul, mul_sum, mul_assoc]
    rw [sum_comm]
  have cn : ∀ f j, 0 ≤ c f j := fun f => (hc f).1
  obtain ⟨U, un, eq⟩ := sharedFactor A c S hA rect cn tight onDiag
  exact ⟨c, U, cn, un, eq⟩


/-- Width lower bound, expressed without choosing a minimum. -/
def WidthGE {R : Type*} (S : R → V → ℝ) (X : ℕ) : Prop :=
  ∀ (K : Type) [Fintype K] (c : R → K → ℝ) (U : K → V → ℝ),
    (∀ f k, 0 ≤ c f k) → (∀ k x, 0 ≤ U k x) →
    (∀ f x, S f x = ∑ k, c f k * U k x) → X ≤ Fintype.card K

lemma rowBound {R : Type} [Fintype R] {M : R → V → ℝ} {X : ℕ}
    (nn : ∀ f x, 0 ≤ M f x) (lb : WidthGE M X) :
    X ≤ Fintype.card R := by
  classical
  exact lb R (fun f k => if k = f then 1 else 0) M
    (fun _ _ => ite_nonneg zero_le_one le_rfl) nn (by intros; simp [ite_mul])

/-- Extend row coefficients by zero on the opposite block. -/
lemma complement {L : Type} [Fintype L] {S : F → V → ℝ} {X : ℕ}
    (lb : WidthGE S X) (low : F → Prop)
    (c : Subtype low → L → ℝ) (U : L → V → ℝ)
    (nc : ∀ f k, 0 ≤ c f k) (nu : ∀ k x, 0 ≤ U k x)
    (eq : ∀ f x, S f.val x = ∑ k, c f k * U k x) :
    WidthGE (fun f : {f // ¬low f} => S f.val) (X - Fintype.card L) := by
  classical
  intro K _ d W nd nw ew
  let a : F → L ⊕ K → ℝ := fun f => Sum.elim
    (fun k => if h : low f then c ⟨f, h⟩ k else 0)
    (fun k => if h : low f then 0 else d ⟨f, h⟩ k)
  have na : ∀ f k, 0 ≤ a f k := by
    intro f k
    cases k <;> simp only [a, Sum.elim_inl, Sum.elim_inr] <;>
      split <;> first | exact le_rfl | apply nc | apply nd
  have nv : ∀ k x, 0 ≤ Sum.elim U W k x := by
    rintro (k | k) x
    · exact nu k x
    · exact nw k x
  have e : ∀ f x, S f x = ∑ k, a f k * Sum.elim U W k x := by
    intro f x
    rw [Fintype.sum_sum_type]
    by_cases h : low f
    · simpa [a, h] using eq ⟨f, h⟩ x
    · simpa [a, h] using ew ⟨f, h⟩ x
  have lim := lb (L ⊕ K) a (Sum.elim U W) na nv e
  rw [Fintype.card_sum] at lim
  omega

open scoped Classical in
/-- The finite implication from the table identity to the residual
nonnegative rank and the number of high facets. -/
theorem activeBound {B R : Type} [Fintype B] [Fintype R] [Fintype V] [Fintype G]
    {X : ℕ} (S : R → V → ℝ) (lb : WidthGE S X) (sn : ∀ f x, 0 ≤ S f x)
    (tight : ∀ f, ∃ y, S f y = 0) (low : R → Prop) (Y : B → V → G → ℝ)
    (w : Subtype low → B → ℝ) (T : Subtype low → G → ℝ) (σ : Subtype low → G)
    (t : ℕ) (nn : ∀ i x g, 0 ≤ Y i x g) (hw : ∀ f i, 0 ≤ w f i)
    (diag : ∀ f, T f (σ f) = 0)
    (support : ∀ f x g, ∑ i, w f i * Y i x g = S f.val x + T f g)
    (rank : ∀ f, finrank ℝ (Submodule.span ℝ (delta Y '' ↑(live (w f)))) < t) :
    let D := X - ∑ k ∈ range t, (Fintype.card B).choose (k + 1)
    WidthGE (fun f : {f // ¬low f} => S f.val) D ∧
      D ≤ Fintype.card {f // ¬low f} := by
  obtain ⟨c, U, nc, nu, eq⟩ := lowRows Y w (fun f => S f.val) T σ t nn hw
    (fun f => tight f.val) diag support rank
  have bound := complement lb low c U nc nu eq
  rw [labelCount] at bound
  exact ⟨bound, rowBound (fun f => sn f.val) bound⟩

#print axioms lowRows
#print axioms labelCount
#print axioms activeBound
end
end Active
