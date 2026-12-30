import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Algebra.Order.Ring.Nat
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Data.Finset.Sort
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Fin
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Tauto

/-! At a prefix node, use the product of the numbers of possible
threshold columns as a potential. Order children by decreasing potential. -/
namespace ColumnRanks
open Finset

variable {Z : Type*} [DecidableEq Z]

def weight (q : ℕ) (A : ℕ → Finset Z) := ∏ j ∈ Ioc 0 q, (A j).card

theorem separate {q l h : ℕ} {A B C : ℕ → Finset Z}
    (hq : h ≤ q)
    (subB : ∀ j, B j ⊆ A j) (subC : ∀ j, C j ⊆ A j)
    (split : ∀ j ∈ Ioc l h, Disjoint (B j) (C j)) :
    4^(h-l) * (weight q B * weight q C) ≤ weight q A * weight q A := by
  have step (j : ℕ) :
      (if j ∈ Ioc l h then 4 else 1) * ((B j).card * (C j).card)
      ≤ (A j).card * (A j).card := by
    split
    next hmem =>
      have both := card_le_card (union_subset (subB j) (subC j))
      rw [card_union_of_disjoint (split j hmem)] at both
      apply le_trans _ (Nat.mul_le_mul both both)
      zify
      nlinarith only [sq_nonneg (((B j).card : ℤ) - ((C j).card : ℤ))]
    next =>
      rw [one_mul]
      exact Nat.mul_le_mul (card_le_card (subB j)) (card_le_card (subC j))
  have eq : ((Ioc 0 q).filter (fun j => j ∈ Ioc l h)) = Ioc l h := by
    ext j
    simp only [mem_filter, mem_Ioc]
    omega
  have k := prod_le_prod (s := Ioc 0 q) (fun _ _ => Nat.zero_le _) (fun j _ => step j)
  simp only [prod_mul_distrib, ← prod_filter, eq, prod_const, Nat.card_Ioc] at k
  exact k

def ahead (W : ℕ → ℕ) (l k : ℕ) := W k < W l ∨ (W k = W l ∧ l < k)

instance (W : ℕ → ℕ) (l k : ℕ) : Decidable (ahead W l k) := by
  unfold ahead
  infer_instance

def rank (B : Finset ℕ) (W : ℕ → ℕ) (k : ℕ) :=
  (B.filter fun l => ahead W l k).card

theorem earlier {B : Finset ℕ} {W : ℕ → ℕ} {l k : ℕ}
    (hl : l ∈ B) (h : ahead W l k) : rank B W l < rank B W k := by
  apply card_lt_card
  apply (ssubset_iff_of_subset _).mpr
  · refine ⟨l, mem_filter.mpr ⟨hl, h⟩, ?_⟩
    simp [ahead]
  · intro j hj
    obtain ⟨hj, hjl⟩ := mem_filter.mp hj
    exact mem_filter.mpr ⟨hj, by unfold ahead at *; omega⟩

theorem decodes {B : Finset ℕ} {W : ℕ → ℕ} {l k : ℕ}
    (hl : l ∈ B) (hk : k ∈ B) (hr : rank B W l = rank B W k) : l = k := by
  by_cases h : l = k
  · exact h
  have e : ahead W l k ∨ ahead W k l := by unfold ahead; omega
  rcases e with e|e
  · exact ((earlier hl e).ne hr).elim
  · exact ((earlier hk e).ne hr.symm).elim

/-- Any r+1 children as heavy as k span an interval of length at least r. -/
theorem rankPrice {B : Finset ℕ} {W : ℕ → ℕ} {P k : ℕ}
    (hk : k ∈ B)
    (pair : ∀ l ∈ B, ∀ h ∈ B, 4^(h-l) * (W l * W h) ≤ P * P) :
    2^(rank B W k) * W k ≤ P := by
  let H := B.filter (fun i => W k ≤ W i)
  have km : k ∈ H := mem_filter.mpr ⟨hk, le_rfl⟩
  have larger : rank B W k < H.card := by
    apply card_lt_card
    apply (ssubset_iff_of_subset _).mpr
    · exact ⟨k, km, by simp [ahead]⟩
    · intro i hi
      obtain ⟨hi, e⟩ := mem_filter.mp hi
      exact mem_filter.mpr ⟨hi, by unfold ahead at e; omega⟩
  have ne : H.Nonempty := ⟨k, km⟩
  let l := H.min' ne
  let h := H.max' ne
  have hm : h ∈ H := H.max'_mem ne
  have lm : l ∈ H := H.min'_mem ne
  have sub : H ⊆ Icc l h := by
    intro i hi
    exact mem_Icc.mpr ⟨H.min'_le i hi, H.le_max' i hi⟩
  have c := card_le_card sub
  rw [Nat.card_Icc] at c
  have r : rank B W k ≤ h-l := by omega
  obtain ⟨bh, wh⟩ := mem_filter.mp hm
  obtain ⟨bl, wl⟩ := mem_filter.mp lm
  apply Nat.mul_self_le_mul_self_iff.mp
  rw [mul_mul_mul_comm, ← mul_pow]
  exact le_trans (Nat.mul_le_mul (Nat.pow_le_pow_right (by decide : 0 < 4) r)
    (Nat.mul_le_mul wl wh)) (pair l bl h bh)

theorem pathPrice {a b : ℕ} {r W : ℕ → ℕ}
    (root : W 0 ≤ 2^b) (leaf : 0 < W a)
    (step : ∀ i < a, 2^(r i) * W (i+1) ≤ W i) : (∑ i ∈ range a, r i) ≤ b := by
  have tower : ∀ n ≤ a, 2^(∑ i ∈ range n, r i) * W n ≤ W 0 := by
    intro n
    induction n with
    | zero => simp
    | succ n ih =>
      intro h
      rw [sum_range_succ, pow_add, mul_assoc]
      exact le_trans (Nat.mul_le_mul_left _ (step n h)) (ih (by omega))
  apply (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp
  exact le_trans (Nat.le_mul_of_pos_right _ leaf) ((tower _ le_rfl).trans root)

#print axioms separate
#print axioms earlier
#print axioms decodes
#print axioms rankPrice
#print axioms pathPrice
/-- Stars and bars, retaining an arbitrary domain and decoding hypothesis.
Encode by the strict running sums, so the last unused slack is allowed. -/
theorem paths {U : Type*} (F : Finset U) (a b : ℕ) (r : U → ℕ → ℕ)
    (price : ∀ u ∈ F, (∑ i ∈ range a, r u i) ≤ b)
    (decode : ∀ u ∈ F, ∀ v ∈ F, (∀ i < a, r u i = r v i) → u = v) :
    F.card ≤ (a + b).choose a := by
  let k (u : U) (i : Fin a) := i.val + ∑ j ∈ range (i.val+1), r u j
  have mono (u : U) : StrictMono (k u) := by
    intro i j hij
    have g := sum_le_sum_of_subset (f := r u)
      (range_mono (show i.val+1 ≤ j.val+1 from Nat.succ_le_succ (Fin.le_of_lt hij)))
    exact Nat.add_lt_add_of_lt_of_le hij g
  let code (u : U) := univ.image (k u)
  have size (u : U) : (code u).card = a := by
    unfold code
    rw [card_image_of_injective _ (mono u).injective, card_univ, Fintype.card_fin]
  suffices F.card ≤ (powersetCard a (range (a+b))).card by
    simpa only [card_powersetCard, card_range] using this
  apply card_le_card_of_injOn code
  · intro u hu
    refine mem_powersetCard.mpr ⟨?_, size u⟩
    intro z hz
    obtain ⟨i, _, rfl⟩ := mem_image.mp hz
    have le := (sum_le_sum_of_subset (f := r u) (range_mono (show i.val+1 ≤ a from i.isLt)))
    exact mem_range.mpr (Nat.add_lt_add_of_lt_of_le i.isLt (le.trans (price u hu)))
  · intro u hu v hv e
    have same : k u = k v := by
      have su (i : Fin a) : k u i ∈ code u := mem_image_of_mem _ (mem_univ i)
      have sv (i : Fin a) : k v i ∈ code u := by
        rw [e]
        exact mem_image_of_mem _ (mem_univ i)
      exact (orderEmbOfFin_unique (size u) su (mono u)).trans
        (orderEmbOfFin_unique (size u) sv (mono v)).symm
    have sums (i : ℕ) (hi : i ≤ a) :
        (∑ j ∈ range i, r u j) = ∑ j ∈ range i, r v j := by
      cases i with
      | zero => simp
      | succ i => exact Nat.add_left_cancel (congrFun same ⟨i, hi⟩)
    apply decode _ hu _ hv
    intro i hi
    have g := sums (i+1) hi
    rw [sum_range_succ, sum_range_succ, sums i hi.le] at g
    exact Nat.add_left_cancel g

#print axioms paths
section Grid
variable {U : Type*}

def potential (q : ℕ) (L : ℕ → U → Z) (F : Finset U) :=
  weight q (fun j => F.image (L j))

def node (F : Finset U) (w : U → ℕ → ℕ) (u : U) (i : ℕ) :=
  F.filter fun v => ∀ t ∈ range i, w v t = w u t

def groupBy (w : U → ℕ → ℕ) (B : Finset U) (i k : ℕ) :=
  B.filter fun v => w v i = k

theorem grid (a q b : ℕ) (F : Finset U) (w : U → ℕ → ℕ) (L : ℕ → U → Z)
    (bd : ∀ u ∈ F, ∀ i < a, w u i ≤ q)
    (key : ∀ u ∈ F, ∀ v ∈ F, (∀ i < a, w u i = w v i) → u = v)
    (split : ∀ u ∈ F, ∀ v ∈ F, ∀ i < a, ∀ j ∈ Ioc (w u i) (w v i), L j u ≠ L j v)
    (cap : potential q L F ≤ 2^b) :
    F.card ≤ 2^b ∧ F.card ≤ (a+b).choose a := by
  classical
  constructor
  · let labels (j : ↥(Ioc 0 q)) := F.image (L j.val)
    let f (u : ↥F) (j : ↥(Ioc 0 q)) : ↥(labels j) :=
      ⟨L j.val u.val, mem_image_of_mem _ u.property⟩
    have inj : Function.Injective f := by
      intro u v eq
      apply Subtype.ext
      apply key _ u.property _ v.property
      intro i hi
      rcases lt_trichotomy (w u.val i) (w v.val i) with h|h|h
      · let j : ↥(Ioc 0 q) := ⟨w v.val i, mem_Ioc.mpr ⟨by omega, bd _ v.property i hi⟩⟩
        exact False.elim (split _ u.property _ v.property i hi _ (mem_Ioc.mpr ⟨h, le_rfl⟩)
          (congrArg Subtype.val (congrFun eq j)))
      · exact h
      · let j : ↥(Ioc 0 q) := ⟨w u.val i, mem_Ioc.mpr ⟨by omega, bd _ u.property i hi⟩⟩
        exact False.elim (split _ v.property _ u.property i hi _ (mem_Ioc.mpr ⟨h, le_rfl⟩)
          (congrArg Subtype.val (congrFun eq.symm j)))
    have c := Fintype.card_le_of_injective f inj
    simp only [Fintype.card_coe, Fintype.card_pi, labels] at c
    apply le_trans _ cap
    unfold potential weight
    rw [prod_subtype (Ioc 0 q) (p := fun x => x ∈ Ioc 0 q) (fun _ => Iff.rfl)]
    exact c
  · let keys (B : Finset U) (i : ℕ) := B.image fun v => w v i
    let W (B : Finset U) (i k : ℕ) := potential q L (groupBy w B i k)
    let r (u : U) (i : ℕ) :=
      rank (keys (node F w u i) i) (W (node F w u i) i) (w u i)
    have member (u : U) (hu : u ∈ F) (i : ℕ) : u ∈ node F w u i :=
      mem_filter.mpr ⟨hu, fun _ _ => rfl⟩
    have valid (u : U) (hu : u ∈ F) (i : ℕ) : w u i ∈ keys (node F w u i) i :=
      mem_image_of_mem _ (member u hu i)
    apply paths F a b r
    · intro u hu
      apply pathPrice (W := fun i => potential q L (node F w u i))
      · simpa [node] using cap
      · exact prod_pos (s := Ioc 0 q) fun j _ => card_pos.mpr ((show (node F w u a).Nonempty from
          ⟨u, member u hu a⟩).image (L j))
      · intro i hi
        have nextNode : node F w u (i+1) = groupBy w (node F w u i) i (w u i) := by
          ext v
          simp only [node, groupBy, mem_filter, range_add_one, forall_mem_insert]
          tauto
        rw [nextNode]
        apply rankPrice (W := W (node F w u i) i) (valid u hu i)
        intro l _ h hh
        obtain ⟨v, hv, rfl⟩ := mem_image.mp hh
        unfold W potential
        apply separate (bd _ (mem_filter.mp hv).1 i hi)
        · exact fun _ => image_subset_image (filter_subset _ _)
        · exact fun _ => image_subset_image (filter_subset _ _)
        · intro j hj
          apply disjoint_left.mpr
          intro val hc hd
          obtain ⟨x, hx, ex⟩ := mem_image.mp hc
          obtain ⟨y, hy, ey⟩ := mem_image.mp hd
          obtain ⟨hx, wx⟩ := mem_filter.mp hx
          obtain ⟨hy, wy⟩ := mem_filter.mp hy
          exact split _ (mem_filter.mp hx).1 _ (mem_filter.mp hy).1 i hi j
            (by rw [wx, wy]; exact hj) (ex.trans ey.symm)
    · intro u hu v hv same
      apply key _ hu _ hv
      intro i
      induction i using Nat.strong_induction_on with
      | h i ih =>
        intro hi
        have e : node F w u i = node F w v i := by
          apply filter_congr
          intro x _
          exact forall_congr' fun t => forall_congr' fun ht => by
            rw [ih t (mem_range.mp ht) ((mem_range.mp ht).trans hi)]
        have eq := same i hi
        have mem := valid v hv i
        unfold r at eq
        rw [← e] at eq mem
        exact decodes (valid u hu i) mem eq

#print axioms grid
end Grid

end ColumnRanks
