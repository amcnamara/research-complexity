import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Max
import Mathlib.Data.Finset.Lattice.Basic
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Rejection implies a strict depth bound. Active masks carry a deficit
only for their missing labels below the cap, so deletions can be batched. -/
namespace KnownZeroDepth
open Finset
open scoped Classical
noncomputable section

abbrev Labels (k : ℕ) := Finset (Fin k)
abbrev Predicate (k : ℕ) := Labels k → Labels k → Prop
variable {k : ℕ} {M : Type*} [Fintype M]

def sweep (child : Predicate k) (U D : Labels k) :=
  D.filter fun i => ¬child (insert i U) (D.erase i)

def atDepth (B : Predicate k) : ℕ → Predicate k
  | 0 => B
  | h+1 => fun U D => B U ((sweep (atDepth B h) U)^[k] D)

lemma settled (test : Predicate k) (U D : Labels k) :
    ∀ n : ℕ, D.card ≤ n →
      let R := (sweep test U)^[n] D
      R ⊆ D ∧ ∀ i ∈ R, ¬test (insert i U) (R.erase i) := by
  let f := sweep test U
  have sub (E : Labels k) : f E ⊆ E := filter_subset _ _
  suffices ∀ n : ℕ, ∀ E : Labels k, E.card ≤ n →
      f^[n] E ⊆ E ∧ f (f^[n] E) = f^[n] E by
    intro n h
    obtain ⟨hsub,heq⟩ := this n D h
    refine ⟨hsub, ?_⟩
    intro i hi
    have mem : i ∈ f (f^[n] D) := by rw [heq]; exact hi
    exact (mem_filter.mp mem).2
  intro n
  induction n with
  | zero =>
    intro E h
    have he : E = ∅ := card_eq_zero.mp (by omega)
    simp [he, f, sweep]
  | succ n ih =>
    intro E h
    by_cases he : f E = E
    · have eq : f^[n+1] E = E := Function.iterate_fixed he _
      rw [eq]
      exact ⟨Subset.rfl, he⟩
    · have ht := card_lt_card (Finset.ssubset_iff_subset_ne.mpr ⟨sub E,he⟩)
      rw [Function.iterate_succ_apply]
      obtain ⟨hs,hf⟩ := ih (f E) (by omega)
      exact ⟨hs.trans (sub E),hf⟩

variable (v : M → Labels k)

def hits (U : Labels k) (a : M) := (U ∩ v a).card

def load (b : M → ℝ) (i : Fin k) := ∑ a, if i ∈ v a then b a else 0

def held (U : Labels k) (c : M → ℝ) (a : M) :=
  if hits v U a < 3 then c a else 0

def large (w : M → ℝ) (s : ℕ) (U D : Labels k) (a : M) :=
  if hits v U a = 0 ∧ s < hits v D a then w a else 0

def total (w : M → ℝ) (s : ℕ) (U D : Labels k) :=
  ∑ a, large v w s U D a * (hits v D a : ℝ)

def triples (w : M → ℝ) (U : Labels k) :=
  ∑ a, if hits v U a < 3 then 0 else w a

def score (U : Labels k) (c : M → ℝ) :=
  ∑ a, c a * (min (hits v U a) 3 : ℕ)

def deficit (s : ℕ) (U D : Labels k) (c : M → ℝ) :=
  ∑ a, held v U c a * ((s - hits v D a : ℕ) : ℝ)

structure State (w : M → ℝ) (s : ℕ) (U D : Labels k) (c : M → ℝ) : Prop where
  pos : ∀ a, 0 ≤ c a
  zero : ∀ a, hits v U a = 0 → c a = 0
  norm : ∀ a, c a * total v w s U D ≤ k * w a
  cap : ∀ i ∈ D, load v (held v U c) i ≤ 2
  bank : deficit v s U D c + 2 * D.card ≤ 2 * (k : ℝ)

lemma incidence (D : Labels k) (b : M → ℝ) :
    ∑ i ∈ D, load v b i = ∑ a, b a * (hits v D a : ℝ) := by
  unfold load
  rw [sum_comm]
  refine sum_congr rfl fun a _ => ?_
  rw [← sum_filter, sum_const, nsmul_eq_mul, mul_comm]
  congr 2

lemma cap_sum (D : Labels k) (b : M → ℝ) (h : ∀ i ∈ D, load v b i ≤ 2) :
    ∑ a, b a * (hits v D a : ℝ) ≤ 2 * D.card := by
  rw [← incidence]
  calc
    _ ≤ ∑ _i ∈ D, (2:ℝ) := sum_le_sum h
    _ = _ := by rw [sum_const, nsmul_eq_mul, mul_comm]

omit [Fintype M] in
lemma hitMono {U V : Labels k} (h : U ⊆ V) (a : M) :
    hits v U a ≤ hits v V a :=
  card_le_card (inter_subset_inter h Subset.rfl)

variable {v} {w c : M → ℝ} {s : ℕ} {U D : Labels k}

lemma total_down (hw : ∀ a, 0 ≤ w a) {V R : Labels k}
    (hu : U ⊆ V) (hd : R ⊆ D) :
    total v w s V R ≤ total v w s U D := by
  refine sum_le_sum fun a _ => ?_
  have iu := hitMono v hu a
  have id := hitMono v hd a
  have h := hw a
  by_cases red : hits v V a = 0 ∧ s < hits v R a
  · have old : hits v U a = 0 ∧ s < hits v D a := by omega
    rw [large, large, if_pos red, if_pos old]
    exact mul_le_mul_of_nonneg_left (by exact_mod_cast id) h
  · rw [large, if_neg red, zero_mul]
    unfold large
    split <;> positivity

lemma held_pos (st : State v w s U D c) (a : M) : 0 ≤ held v U c a := by
  unfold held
  split
  · exact st.pos a
  · exact le_rfl

/-- Each removed label can increase the total shortfall by at most two.
No assumptions on which subset remains or which round removed it. -/
lemma shrink (st : State v w s U D c) (hw : ∀ a, 0 ≤ w a)
    {R : Labels k} (hr : R ⊆ D) : State v w s U R c := by
  refine ⟨st.pos, st.zero, fun a => ?_, fun i hi => st.cap i (hr hi), ?_⟩
  · exact (mul_le_mul_of_nonneg_left (total_down hw Subset.rfl hr) (st.pos a)).trans (st.norm a)
  have diff (a : M) :
      hits v (D \ R) a = hits v D a - hits v R a := by
    have h : (D \ R) ∩ v a = (D ∩ v a) \ (R ∩ v a) := by ext; simp; tauto
    unfold hits
    rw [h,card_sdiff (inter_subset_inter hr Subset.rfl)]
  have bound : deficit v s U R c ≤ deficit v s U D c +
      ∑ a, held v U c a * (hits v (D \ R) a : ℝ) := by
    unfold deficit
    rw [← sum_add_distrib]
    refine sum_le_sum fun a _ => ?_
    rw [← mul_add, diff]
    apply mul_le_mul_of_nonneg_left _ (held_pos st a)
    exact_mod_cast (show s - hits v R a ≤ s - hits v D a + (hits v D a - hits v R a)
      by omega)
  have lost := cap_sum v (D \ R) (held v U c)
    (fun i hi => st.cap i (mem_sdiff.mp hi).1)
  rw [card_sdiff hr, Nat.cast_sub (card_le_card hr)] at lost
  linarith [st.bank]

lemma end_bound (st : State v w s U D c) (hw : ∀ a, 0 ≤ w a)
    (hk : 0 < k) (hs : 0 < s)
    (bad : (s:ℝ) * triples v w U < total v w s U D) :
    (s:ℝ) * score v U c < 7 * (k:ℝ) := by
  let done := fun a => if hits v U a < 3 then (0:ℝ) else c a
  have g : 0 ≤ triples v w U := by
    refine sum_nonneg fun a _ => ?_
    split
    · exact le_rfl
    · exact hw a
  have ht : 0 < total v w s U D := lt_of_le_of_lt (by positivity) bad
  have active : (s:ℝ) * ∑ a, held v U c a ≤ 2 * (k:ℝ) := by
    calc
      _ ≤ deficit v s U D c + ∑ a, held v U c a * (hits v D a : ℝ) := by
        unfold deficit
        rw [mul_sum, ← sum_add_distrib]
        refine sum_le_sum fun a _ => ?_
        rw [mul_comm, ← mul_add]
        apply mul_le_mul_of_nonneg_left _ (held_pos st a)
        exact_mod_cast (show s ≤ s - hits v D a + hits v D a by omega)
      _ ≤ _ := (add_le_add_left (cap_sum v D _ st.cap) _).trans st.bank
  have cleared : (s:ℝ) * ∑ a, done a < (k:ℝ) := by
    have h : (∑ a, done a) * total v w s U D ≤ (k:ℝ) * triples v w U := by
      unfold triples
      rw [sum_mul, mul_sum]
      refine sum_le_sum fun a _ => ?_
      unfold done
      split
      · simp
      · exact st.norm a
    apply lt_of_mul_lt_mul_right _ ht.le
    rw [mul_assoc]
    calc
      _ ≤ (s:ℝ) * (k * triples v w U) := mul_le_mul_of_nonneg_left h (by positivity)
      _ = (k:ℝ) * (s * triples v w U) := mul_left_comm _ _ _
      _ < _ := mul_lt_mul_of_pos_left bad (by positivity)
  have h : score v U c ≤ 2 * (∑ a, held v U c a) + 3 * ∑ a, done a := by
    unfold score
    rw [mul_sum, mul_sum, ← sum_add_distrib]
    refine sum_le_sum fun a _ => ?_
    unfold held done
    have hp := st.pos a
    split
    · rename_i h
      have h2 : ((min (hits v U a) 3 : ℕ) : ℝ) ≤ 2 := by exact_mod_cast (show min (hits v U a) 3 ≤ 2 by omega)
      nlinarith
    · rename_i h
      rw [min_eq_right (by omega : 3 ≤ hits v U a)]
      push_cast
      linarith
  linarith [mul_le_mul_of_nonneg_left h (show (0:ℝ) ≤ s by positivity)]

/-- A witness to the next unit of progress among surviving children. -/
structure Extension (v : M → Labels k) (w : M → ℝ) (s : ℕ)
    (U D : Labels k) (c d : M → ℝ) (i : Fin k) : Prop where
  mem : i ∈ D
  pos : ∀ a, 0 ≤ d a
  fresh : ∀ a, d a ≠ 0 → hits v U a = 0 ∧ s < hits v D a ∧ i ∈ v a
  norm : ∀ a, d a * total v w s U D ≤ k * w a
  cap : ∀ l ∈ D, load v (held v U (c+d)) l ≤ 2
  gain : 1 ≤ load v (held v U (c+d)) i

lemma extend (st : State v w s U D c) (hw : ∀ a, 0 ≤ w a)
    (ht : 0 < total v w s U D) :
    ∃ i d, Extension v w s U D c d i := by
  by_cases big : ∃ i ∈ D, 1 ≤ load v (held v U c) i
  · obtain ⟨i,hi,hit⟩ := big
    refine ⟨i, 0, hi, fun _ => le_rfl, ?_, ?_, ?_, ?_⟩
    · simp
    · intro a
      simp only [Pi.zero_apply, zero_mul]
      exact mul_nonneg (by positivity) (hw a)
    · simpa using st.cap
    · simpa using hit
  push_neg at big
  let b := large v w s U D
  have bp (a : M) : 0 ≤ b a := by
    unfold b large
    split
    · exact hw a
    · exact le_rfl
  have mass : 0 < ∑ i ∈ D, load v b i := by rw [incidence]; exact ht
  have dn : D.Nonempty := by
    by_contra hn
    rw [not_nonempty_iff_eq_empty.mp hn, sum_empty] at mass
    exact lt_irrefl _ mass
  obtain ⟨i,hi,hm⟩ := exists_max_image D (load v b) dn
  let L := load v b i
  have positive : 0 < L := by
    by_contra! h
    exact (not_le.mpr mass) (sum_nonpos (fun l hl => (hm l hl).trans h))
  have norm : total v w s U D ≤ (k:ℝ)*L := by
    change ∑ a, b a * (hits v D a : ℝ) ≤ _
    rw [← incidence]
    calc
      _ ≤ ∑ _l ∈ D, L := sum_le_sum hm
      _ = (D.card:ℝ)*L := by rw [sum_const, nsmul_eq_mul]
      _ ≤ _ := mul_le_mul_of_nonneg_right
        (by exact_mod_cast (show D.card ≤ k by simpa using card_le_univ D)) positive.le
  let d (a : M) := (if i ∈ v a then b a else 0) / L
  have dp (a : M) : 0 ≤ d a := by
    unfold d
    exact div_nonneg (by split; exact bp a; exact le_rfl) positive.le
  have fresh (a : M) (ha : d a ≠ 0) :
      hits v U a = 0 ∧ s < hits v D a ∧ i ∈ v a := by
    have hm : i ∈ v a := by by_contra h; simp [d,h] at ha
    have hb : hits v U a = 0 ∧ s < hits v D a := by
      by_contra h
      simp [d,b,large,h] at ha
    exact ⟨hb.1,hb.2,hm⟩
  have sm : ∑ a, d a = 1 := by
    unfold d
    simp only [div_eq_mul_inv]
    rw [← sum_mul, ← div_eq_mul_inv]
    exact div_self positive.ne'
  have inc (l : Fin k) :
      load v (held v U (c+d)) l =
      load v (held v U c) l + ∑ a, if l ∈ v a then d a else 0 := by
    unfold load
    rw [← sum_add_distrib]
    refine sum_congr rfl fun a _ => ?_
    by_cases z : d a = 0
    · simp [held, z]
    · by_cases h : l ∈ v a <;> simp [held, (fresh a z).1, h]
  refine ⟨i,d,hi,dp,fresh,?_,?_,?_⟩
  · intro a
    by_cases h : d a = 0
    · rw [h,zero_mul]
      exact mul_nonneg (by positivity) (hw a)
    obtain ⟨h0,hs,hm⟩ := fresh a h
    have eq : d a * L = w a := by
      unfold d
      rw [div_mul_cancel₀ _ positive.ne', if_pos hm]
      exact if_pos ⟨h0,hs⟩
    calc
      _ ≤ d a * (k * L) := mul_le_mul_of_nonneg_left norm (dp a)
      _ = _ := by rw [mul_left_comm, eq]
  · intro l hl
    rw [inc]
    have h : (∑ a, if l ∈ v a then d a else 0) ≤ ∑ a, d a := by
      refine sum_le_sum fun a _ => ?_
      split
      · exact le_rfl
      · exact dp a
    linarith [big l hl]
  · rw [inc]
    have eq (a : M) : (if i ∈ v a then d a else 0) = d a := by
      by_cases h : d a = 0
      · simp [h]
      · exact if_pos (fresh a h).2.2
    simp_rw [eq]
    rw [sm]
    apply le_add_of_nonneg_left
    refine sum_nonneg fun a _ => ?_
    split
    · exact held_pos st a
    · exact le_rfl

variable {d : M → ℝ} {i : Fin k}

omit [Fintype M] in
lemma new_hit (hi : i ∉ U) (a : M) (ha : i ∈ v a) :
    hits v (insert i U) a = hits v U a + 1 := by
  unfold hits
  rw [insert_inter_of_mem ha, card_insert_of_not_mem]
  exact fun h => hi (mem_inter.mp h).1

lemma score_gain (st : State v w s U D c) (h : Extension v w s U D c d i)
    (hi : i ∉ U) : score v U c + 1 ≤ score v (insert i U) (c+d) := by
  calc
    _ ≤ score v U (c+d) + load v (held v U (c+d)) i := by
      refine add_le_add ?_ h.gain
      exact sum_le_sum fun a _ => mul_le_mul_of_nonneg_right
        (le_add_of_nonneg_right (h.pos a)) (by positivity)
    _ ≤ _ := by
      unfold score load
      rw [← sum_add_distrib]
      refine sum_le_sum fun a _ => ?_
      by_cases ha : i ∈ v a
      · rw [if_pos ha, new_hit hi a ha, held]
        by_cases live : hits v U a < 3
        · rw [if_pos live, min_eq_left (by omega : hits v U a ≤ 3),
              min_eq_left (by omega : hits v U a + 1 ≤ 3)]
          push_cast
          exact le_of_eq (by ring)
        · rw [if_neg live, min_eq_right (by omega : 3 ≤ hits v U a),
              min_eq_right (by omega : 3 ≤ hits v U a + 1), add_zero]
      · rw [if_neg ha,add_zero]
        exact mul_le_mul_of_nonneg_left
          (by exact_mod_cast min_le_min_right 3 (hitMono v (subset_insert i U) a))
          (add_nonneg (st.pos a) (h.pos a))

lemma advance (st : State v w s U D c) (hw : ∀ a, 0 ≤ w a)
    (h : Extension v w s U D c d i) (hi : i ∉ U) :
    State v w s (insert i U) (D.erase i) (c+d) := by
  -- First change U. The inequalities make sense during this intermediate
  -- update, before the selected label is removed from D.
  apply shrink (R := D.erase i) (D := D) _ hw (erase_subset i D)
  have hu := subset_insert i U
  have old (a : M) : held v (insert i U) (c+d) a ≤ held v U (c+d) a := by
    unfold held
    by_cases live : hits v (insert i U) a < 3
    · rw [if_pos live, if_pos ((hitMono v hu a).trans_lt live)]
    rw [if_neg live]
    split
    · exact add_nonneg (st.pos a) (h.pos a)
    · exact le_rfl
  refine ⟨fun a => add_nonneg (st.pos a) (h.pos a), ?_, ?_, ?_, ?_⟩
  · intro a ha
    have z : hits v U a = 0 := Nat.eq_zero_of_le_zero ((hitMono v hu a).trans ha.le)
    have zd : d a = 0 := by
      by_contra ne
      rw [new_hit hi a (h.fresh a ne).2.2] at ha
      omega
    simp [z, st.zero a z, zd]
  · intro a
    refine (mul_le_mul_of_nonneg_left (total_down hw hu Subset.rfl)
      (show 0 ≤ (c+d) a from add_nonneg (st.pos a) (h.pos a))).trans ?_
    rw [Pi.add_apply]
    by_cases ne : d a = 0
    · rw [ne,add_zero]
      exact st.norm a
    · rw [st.zero a (h.fresh a ne).1,zero_add]
      exact h.norm a
  · intro l hl
    refine le_trans ?_ (h.cap l hl)
    refine sum_le_sum fun a _ => ?_
    split
    · exact old a
    · exact le_rfl
  · refine le_trans (add_le_add_right ?_ _) st.bank
    refine sum_le_sum fun a _ => ?_
    by_cases ne : d a = 0
    · apply le_trans (mul_le_mul_of_nonneg_right (old a) (by positivity))
      simp [held, ne]
    · have hz := Nat.sub_eq_zero_of_le (h.fresh a ne).2.1.le
      simp [hz]

/-- The only property of the ordinary predicate used by the induction. -/
def Refusal (v : M → Labels k) (w : M → ℝ) (s : ℕ) (B : Predicate k) : Prop :=
  ∀ U D, Disjoint U D → ¬B U D → (s:ℝ) * triples v w U < total v w s U D

theorem rejection {B : Predicate k} (hw : ∀ a, 0 ≤ w a) (hk : 0 < k) (hs : 0 < s)
    (law : Refusal v w s B) (j : ℕ)
    (st : State v w s U D c) (sep : Disjoint U D) (bad : ¬atDepth B j U D) :
    (s:ℝ) * (score v U c + j) < 7 * (k:ℝ) := by
  induction j generalizing U D c with
  | zero =>
    rw [Nat.cast_zero,add_zero]
    exact end_bound st hw hk hs (law U D sep bad)
  | succ j ih =>
    let R := (sweep (atDepth B j) U)^[k] D
    obtain ⟨sub,stay⟩ := settled (atDepth B j) U D k (by simpa using card_le_univ D)
    have dis : Disjoint U R := sep.mono_right sub
    have gap := law U R dis bad
    have hg : 0 ≤ triples v w U := by
      refine sum_nonneg fun a _ => ?_
      split
      · exact le_rfl
      · exact hw a
    have sr : State v w s U R c := shrink st hw sub
    obtain ⟨l,d,ext⟩ := extend sr hw (lt_of_le_of_lt (by positivity) gap)
    have hn := disjoint_right.mp dis ext.mem
    have child : Disjoint (insert l U) (R.erase l) :=
      disjoint_insert_left.mpr ⟨by simp, dis.mono_right (erase_subset _ _)⟩
    have next := ih (advance sr hw ext hn) child (stay l ext.mem)
    apply lt_of_le_of_lt _ next
    apply mul_le_mul_of_nonneg_left _ (by positivity)
    rw [Nat.cast_succ]
    linarith [score_gain sr ext hn]

theorem enough {B : Predicate k} (hw : ∀ a, 0 ≤ w a) (hk : 0 < k) (hs : 0 < s)
    (law : Refusal v w s B) {h : ℕ} (depth : 7*k ≤ s*h) :
    atDepth B h ∅ univ := by
  have start : State v w s ∅ univ 0 := by
    refine ⟨fun _ => le_rfl, fun _ _ => rfl, ?_, ?_, ?_⟩
    · intro a
      rw [Pi.zero_apply, zero_mul]
      exact mul_nonneg (by positivity) (hw a)
    · intro i _
      simp [load,held]
    · simp [deficit,held]
  by_contra fail
  have hlt := rejection hw hk hs law h start (by simp) fail
  simp only [score, Pi.zero_apply, zero_mul, sum_const_zero, zero_add] at hlt
  exact (not_le_of_gt hlt) (by exact_mod_cast depth)

theorem root {B : Predicate k} (hw : ∀ a, 0 ≤ w a) (hk : 0 < k) (hs : 0 < s)
    (law : Refusal v w s B) : atDepth B ((7*k+s-1)/s) ∅ univ := by
  apply enough hw hk hs law
  have h := Nat.lt_div_mul_add (a := 7*k+s-1) hs
  rw [mul_comm s]
  omega

#print axioms settled
#print axioms shrink
#print axioms end_bound
#print axioms extend
#print axioms score_gain
#print axioms advance
#print axioms rejection
#print axioms enough
#print axioms root

end
end KnownZeroDepth
