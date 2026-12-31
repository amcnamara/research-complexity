import Mathlib.Data.Finset.Powerset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CoverCount
open Finset
variable {α : Type*} [DecidableEq α]

def localEdges (B : Finset (Finset α)) (T : Finset α) :=
  B.filter (fun F => F ⊆ T)
def wt (B : Finset (Finset α)) (T : Finset α) := (localEdges B T).card

def layer (B : Finset (Finset α)) (C : Finset α) (n : ℕ) :=
  ∑ T ∈ C.powersetCard n, wt B T

theorem flags (C : Finset α) (n : ℕ) (f : Finset α → α → ℕ) :
    (∑ T ∈ C.powersetCard (n+1), ∑ v ∈ T, f (T.erase v) v) =
    ∑ S ∈ C.powersetCard n, ∑ v ∈ C \ S, f S v := by
  rw [sum_sigma', sum_sigma']
  refine sum_bij' (fun p _ => ⟨p.1.erase p.2, p.2⟩)
    (fun p _ => ⟨insert p.2 p.1, p.2⟩) ?_ ?_ ?_ ?_ ?_
  · rintro ⟨T,v⟩ h
    simp only [mem_sigma, mem_powersetCard] at h
    simp only [mem_sigma, mem_powersetCard, mem_sdiff, not_mem_erase, not_false_eq_true, and_true]
    exact ⟨⟨(erase_subset _ _).trans h.1.1, by rw [card_erase_of_mem h.2, h.1.2]; omega⟩,h.1.1 h.2⟩
  · rintro ⟨S,v⟩ h
    simp only [mem_sigma, mem_powersetCard, mem_sdiff] at h
    simp only [mem_sigma, mem_powersetCard, mem_insert, true_or, and_true]
    exact ⟨insert_subset h.2.1 h.1.1, by rw [card_insert_of_not_mem h.2.2, h.1.2]⟩
  · rintro ⟨T,v⟩ h
    simp only [mem_sigma] at h
    simp [insert_erase h.2]
  · rintro ⟨S,v⟩ h
    simp only [mem_sigma, mem_sdiff] at h
    simp [erase_insert h.2.2]
  · intros
    rfl

theorem eraseCount {B : Finset (Finset α)} {r : ℕ}
    (uniform : ∀ F ∈ B, F.card = r) (T : Finset α) :
    (∑ v ∈ T, wt B (T.erase v)) = (T.card-r)*wt B T := by
  have sub (v : α) :
      localEdges B (T.erase v) = (localEdges B T).filter (fun F => v ∉ F) := by
    ext F
    simp only [localEdges, mem_filter, subset_erase, and_assoc]
  simp only [wt, sub, card_eq_sum_ones, sum_filter]
  rw [sum_comm]
  calc
    _ = ∑ _ ∈ localEdges B T, (T.card-r) := by
      refine sum_congr rfl fun F hF => ?_
      obtain ⟨hb,ht⟩ := mem_filter.mp hF
      simp only [sum_boole, Nat.cast_id, ← sdiff_eq_filter, card_sdiff ht, uniform F hb]
    _ = _ := by simp [mul_comm]

theorem walk {B : Finset (Finset α)} {r : ℕ}
    (uniform : ∀ F ∈ B, F.card = r) (C : Finset α) (n : ℕ) :
    (n+1-r) * layer B C (n+1) = (C.card-n) * layer B C n := by
  have e := flags C n (fun S _ => wt B S)
  unfold layer
  rw [mul_sum, mul_sum]
  refine Eq.trans ?_ (e.trans ?_)
  · apply sum_congr rfl
    intro T ht
    rw [eraseCount uniform, (mem_powersetCard.mp ht).2]
  · apply sum_congr rfl
    intro S hs
    obtain ⟨hc, hn⟩ := mem_powersetCard.mp hs
    rw [sum_const, card_sdiff hc, hn, nsmul_eq_mul, Nat.cast_id]



theorem atBase {B : Finset (Finset α)} {r : ℕ}
    (uniform : ∀ F ∈ B, F.card = r) (C : Finset α) :
    layer B C r = wt B C := by
  have step (T : Finset α) (ht : T ∈ C.powersetCard r) :
      wt B T = if T ∈ B then 1 else 0 := by
    have he : localEdges B T = B.filter (fun F => F = T) := by
      ext F
      simp only [localEdges, mem_filter]
      constructor
      · rintro ⟨hb,hf⟩
        exact ⟨hb, eq_of_subset_of_card_le hf (by rw [uniform F hb, (mem_powersetCard.mp ht).2])⟩
      · rintro ⟨hb,rfl⟩
        exact ⟨hb,Subset.rfl⟩
    rw [wt, he]
    by_cases h : T ∈ B <;> simp [filter_eq',h]
  unfold layer
  rw [sum_congr rfl step, sum_boole, Nat.cast_id]
  apply congrArg Finset.card
  ext F
  simp only [mem_filter, mem_powersetCard, localEdges]
  constructor
  · exact fun h => ⟨h.2,h.1.1⟩
  · exact fun h => ⟨⟨h.2, uniform F h.1⟩,h.1⟩

theorem propagate {B : Finset (Finset α)} {r d : ℕ}
    (uniform : ∀ F ∈ B, F.card = r) (C : Finset α)
    (dense : C.card.choose r ≤ d * wt B C) (m : ℕ) (hm : r ≤ m) :
    C.card.choose m * m.choose r ≤ d * layer B C m := by
  let A := C.powersetCard r
  have ua : ∀ F ∈ A, F.card = r := fun F hf => (mem_powersetCard.mp hf).2
  have eq (u : ℕ) : layer A C u = C.card.choose u * u.choose r := by
    have step (T : Finset α) (ht : T ∈ C.powersetCard u) :
        wt A T = u.choose r := by
      have e : localEdges A T = T.powersetCard r := by
        ext F
        simp only [localEdges, A, mem_filter, mem_powersetCard]
        constructor
        · exact fun h => ⟨h.2,h.1.2⟩
        · exact fun h => ⟨⟨h.1.trans (mem_powersetCard.mp ht).1,h.2⟩,h.1⟩
      rw [wt,e,card_powersetCard,(mem_powersetCard.mp ht).2]
    rw [layer,sum_congr rfl step,sum_const,card_powersetCard,nsmul_eq_mul,Nat.cast_id]
  rw [← eq]
  induction m, hm using Nat.le_induction with
  | base => simpa [eq r, atBase uniform] using dense
  | succ n hn ih =>
    apply Nat.le_of_mul_le_mul_left _ (show 0 < n+1-r by omega)
    rw [walk ua, mul_left_comm _ d, walk uniform, mul_left_comm d]
    exact Nat.mul_le_mul_left _ ih

def close (B : Finset (Finset α)) (S : Finset α) :=
  S ∪ B.biUnion (fun F => F.filter fun v => F ⊆ insert v S)

theorem memClose (B : Finset (Finset α)) (S : Finset α) (v : α) :
    v ∈ close B S ↔ v ∈ S ∨ ∃ F ∈ B, v ∈ F ∧ F ⊆ insert v S := by
  simp [close]

def missing (B : Finset (Finset α)) (T : Finset α) :=
  T.filter (fun v => v ∉ close B (T.erase v))

theorem edgeHit {B : Finset (Finset α)} {T F : Finset α} (hf : F ∈ localEdges B T)
    {v : α} (hv : v ∈ F) : v ∈ close B (T.erase v) := by
  obtain ⟨hb, ht⟩ := mem_filter.mp hf
  exact (memClose _ _ _).mpr (.inr ⟨F,hb,hv,by rw [insert_erase (ht hv)]; exact ht⟩)

theorem flagMiss (B : Finset (Finset α)) (C : Finset α) (n : ℕ) :
    (∑ T ∈ C.powersetCard (n+1), (missing B T).card * wt B T) =
    ∑ S ∈ C.powersetCard n, (C \ close B S).card * wt B S := by
  have e := flags C n (fun S v => if v ∉ close B S then wt B S else 0)
  refine Eq.trans ?_ (e.trans ?_)
  · apply sum_congr rfl
    intro T _
    rw [← sum_filter]
    have he (v : α) (hv : v ∈ missing B T) : wt B (T.erase v) = wt B T := by
      apply congrArg Finset.card
      ext F
      simp only [localEdges,mem_filter,subset_erase]
      exact ⟨fun h => ⟨h.1,h.2.1⟩,
        fun h => ⟨h.1,h.2,fun h' => (mem_filter.mp hv).2 (edgeHit (mem_filter.mpr h) h')⟩⟩
    change (missing B T).card * wt B T = ∑ v ∈ missing B T, wt B (T.erase v)
    rw [sum_congr (s₁ := missing B T) rfl he, sum_const, nsmul_eq_mul, Nat.cast_id]
  · apply sum_congr rfl
    intro S _
    have hs : (C \ S).filter (fun v => v ∉ close B S) = C \ close B S := by
      ext v
      simp only [mem_filter,mem_sdiff]
      exact ⟨fun h => ⟨h.1.1,h.2⟩,fun h => ⟨⟨h.1,fun hv =>
        h.2 ((memClose _ _ _).mpr (.inl hv))⟩,h.2⟩⟩
    rw [← sum_filter, hs, sum_const, nsmul_eq_mul, Nat.cast_id]




theorem half (r t : ℕ) (ht : t ≤ 2*r) :
    2^t * (2*r-t).choose r ≤ (2*r).choose r := by
  induction t with
  | zero => simp
  | succ t ih =>
    have h := ih (by omega)
    let n := 2*r-(t+1)
    have hn : n+1 = 2*r-t := by unfold n; omega
    have hn' : 2*(n+1-r) ≤ n+1 := by omega
    have eq : 2 * n.choose r ≤ (n+1).choose r := by
      apply Nat.le_of_mul_le_mul_right _ (show 0 < n+1 by omega)
      rw [mul_assoc, Nat.choose_mul_succ_eq, mul_left_comm]
      exact Nat.mul_le_mul_left _ hn'
    rw [pow_succ, mul_assoc]
    apply le_trans _ h
    rw [← hn]
    exact Nat.mul_le_mul_left _ eq

theorem charge {B : Finset (Finset α)} {r : ℕ}
    (uniform : ∀ F ∈ B, F.card = r) (T : Finset α) (ht : T.card = 2*r) :
    2^(missing B T).card * wt B T ≤ (2*r).choose r := by
  have hm : missing B T ⊆ T := filter_subset _ _
  have sub : localEdges B T ⊆ (T \ missing B T).powersetCard r := by
    intro F hf
    obtain ⟨hb,hs⟩ := mem_filter.mp hf
    refine mem_powersetCard.mpr ⟨?_, uniform F hb⟩
    intro v hv
    exact mem_sdiff.mpr ⟨hs hv,fun h => (mem_filter.mp h).2 (edgeHit hf hv)⟩
  have bound := card_le_card sub
  rw [card_powersetCard, card_sdiff hm, ht] at bound
  exact (Nat.mul_le_mul_left _ bound).trans
    (half r _ ((card_le_card hm).trans_eq ht))

theorem tangent (t b : ℕ) : 2^b * (t+1) ≤ 2^b*b + 2^t := by
  rcases le_or_gt b t with h|h
  · obtain ⟨a,rfl⟩ := Nat.exists_eq_add_of_le h
    rw [add_assoc, mul_add, pow_add]
    exact Nat.add_le_add_left (Nat.mul_le_mul_left _ Nat.lt_two_pow_self) _
  · exact (Nat.mul_le_mul_left _ h).trans (Nat.le_add_right _ _)

theorem mean {B : Finset (Finset α)} {r b : ℕ} (C : Finset α)
    (uniform : ∀ F ∈ B, F.card = r) (dense : C.card.choose r ≤ 2^b * wt B C) :
    (∑ T ∈ C.powersetCard (2*r), (missing B T).card * wt B T) ≤ b * layer B C (2*r) := by
  have hi := propagate uniform C dense (2*r) (by omega)
  have hstep (T : Finset α) (ht : T ∈ C.powersetCard (2*r)) :
      2^b * ((missing B T).card * wt B T) + 2^b * wt B T ≤
      2^b * (b * wt B T) + (2*r).choose r := by
    have h := Nat.mul_le_mul_right (wt B T) (tangent (missing B T).card b)
    rw [add_mul, mul_assoc, add_mul, one_mul, mul_add, mul_assoc] at h
    exact h.trans (Nat.add_le_add_left (charge uniform T (mem_powersetCard.mp ht).2) _)
  have hsum := sum_le_sum hstep
  rw [sum_add_distrib, sum_add_distrib, ← mul_sum, ← mul_sum, ← mul_sum, ← mul_sum,
      sum_const, card_powersetCard, nsmul_eq_mul, Nat.cast_id] at hsum
  exact Nat.le_of_mul_le_mul_left
    (Nat.le_of_add_le_add_right (hsum.trans (Nat.add_le_add_left hi _))) (by positivity)


theorem seed {B : Finset (Finset α)} {r b : ℕ} (C : Finset α)
    (uniform : ∀ F ∈ B, F.card = r) (dense : C.card.choose r ≤ 2^b * wt B C)
    (hr : 0 < r) (hr' : 2*r ≤ C.card) :
    ∃ S ∈ C.powersetCard (2*r-1),
      r * (C \ close B S).card ≤ b*(C.card-(2*r-1)) := by
  let n := 2*r-1
  have hn : n+1 = 2*r := by unfold n; omega
  have hnr : n+1-r = r := by omega
  have he := flagMiss B C n
  rw [hn] at he
  have hm := mean C uniform dense
  rw [he] at hm
  have hw := walk uniform C n
  rw [hnr,hn] at hw
  have hl : 0 < layer B C n := by
    have hi := propagate uniform C dense n (by omega)
    have hh : 0 < C.card.choose n * n.choose r :=
      Nat.mul_pos (Nat.choose_pos (by omega)) (Nat.choose_pos (by omega))
    exact Nat.pos_of_mul_pos_left (hh.trans_le hi)
  by_contra h
  have hstep (S : Finset α) (hs : S ∈ C.powersetCard n) :
      (b*(C.card-n)+1)*wt B S ≤ r*((C \ close B S).card * wt B S) := by
    have hbad : b*(C.card-n) < r*(C \ close B S).card :=
      lt_of_not_ge fun hu => h ⟨S,hs,hu⟩
    rw [← mul_assoc r]
    exact Nat.mul_le_mul_right _ hbad
  have hs := sum_le_sum hstep
  rw [← mul_sum, ← mul_sum] at hs
  have hp := hs.trans (Nat.mul_le_mul_left r hm)
  rw [mul_left_comm r,hw,← mul_assoc b,add_mul,one_mul] at hp
  exact (Nat.not_le_of_gt (Nat.lt_add_of_pos_right hl)) hp

theorem closed {B : Finset (Finset α)} {S C : Finset α} (hs : S ⊆ C)
    (h : ∀ F ∈ B, (F \ C).card ≠ 1) : close B S ⊆ C := by
  intro v hv
  rcases (memClose _ _ _).mp hv with hs'|⟨F,hb,hv',hf⟩
  · exact hs hs'
  by_contra hnot
  have he : F \ C = {v} := by
    ext u
    simp only [mem_sdiff, mem_singleton]
    constructor
    · intro hu
      exact (mem_insert.mp (hf hu.1)).resolve_right fun h => hu.2 (hs h)
    · rintro rfl
      exact ⟨hv',hnot⟩
  apply h F hb
  rw [he,card_singleton]

theorem enlarge (B : Finset (Finset α)) {S T : Finset α} (h : S ⊆ T) :
    close B S ⊆ close B T := by
  intro v hv
  rw [memClose] at hv ⊢
  rcases hv with hv|⟨F,hb,hf,ht⟩
  · exact .inl (h hv)
  · exact .inr ⟨F,hb,hf,ht.trans (insert_subset_insert v h)⟩

def sizeBound (n r b : ℕ) := 2*r-1 + (b*(n-(2*r-1)))/r

theorem compress {B : Finset (Finset α)} {r b : ℕ} (C : Finset α)
    (uniform : ∀ F ∈ B, F.card = r) (dense : C.card.choose r ≤ 2^b * wt B C)
    (hr : 0 < r) (hr' : 2*r ≤ C.card) (h : ∀ F ∈ B, (F \ C).card ≠ 1) :
    ∃ R ⊆ C, R.card ≤ sizeBound C.card r b ∧ close B R = C := by
  obtain ⟨S,hs,hbound⟩ := seed C uniform dense hr hr'
  obtain ⟨hsc,hcard⟩ := mem_powersetCard.mp hs
  let R := S ∪ (C \ close B S)
  have hrC : R ⊆ C := union_subset hsc sdiff_subset
  refine ⟨R,hrC,?_,Subset.antisymm (closed hrC h) ?_⟩
  · apply (card_union_le _ _).trans
    rw [hcard,sizeBound]
    apply Nat.add_le_add_left
    exact (Nat.le_div_iff_mul_le hr).mpr (by rw [mul_comm]; exact hbound)
  · intro v hv
    by_cases hm : v ∈ close B S
    · exact enlarge B (show S ⊆ R from subset_union_left) hm
    · exact (memClose _ _ _).mpr (.inl (mem_union.mpr (.inr (mem_sdiff.mpr ⟨hv,hm⟩))))

#print axioms compress


theorem denseMember {C : Finset α} {r b : ℕ} (hr : r ≤ C.card)
    (P : Finset (Finset (Finset α))) (hp : P.card ≤ 2^b)
    (cover : ∀ F ∈ C.powersetCard r, ∃ B ∈ P, F ∈ B) :
    ∃ B ∈ P, C.card.choose r ≤ 2^b * wt B C := by
  have sub : C.powersetCard r ⊆ P.biUnion (fun B => localEdges B C) := by
    intro F hf
    obtain ⟨B,hb,hf'⟩ := cover F hf
    exact mem_biUnion.mpr ⟨B,hb,mem_filter.mpr ⟨hf',(mem_powersetCard.mp hf).1⟩⟩
  have hc := (card_le_card sub).trans (card_biUnion_le)
  rw [card_powersetCard] at hc
  have hne : P.Nonempty := by
    by_contra hn
    rw [not_nonempty_iff_eq_empty.mp hn, sum_empty] at hc
    exact (not_le.mpr (Nat.choose_pos hr)) hc
  obtain ⟨D,hd,hm⟩ := exists_max_image P (fun B => wt B C) hne
  refine ⟨D,hd,hc.trans ?_⟩
  calc
    _ ≤ ∑ _ ∈ P, wt D C := sum_le_sum hm
    _ ≤ _ := by rw [sum_const, nsmul_eq_mul, Nat.cast_id]; exact Nat.mul_le_mul_right _ hp

/-- The catalog contains all possible r-word parts of the supplier sets.
    The subfamily P of sets used on one row has at most 2^b members. -/
theorem rowBound (V : Finset α) (catalog : Finset (Finset (Finset α))) (n r b : ℕ)
    (hr : 0 < r) (hr' : 2*r ≤ n) (uniform : ∀ B ∈ catalog, ∀ F ∈ B, F.card = r)
    (cover : ∀ C ∈ V.powersetCard n, ∃ P ⊆ catalog, P.card ≤ 2^b ∧
      (∀ F ∈ C.powersetCard r, ∃ B ∈ P, F ∈ B) ∧
      (∀ B ∈ P, ∀ F ∈ B, (F \ C).card ≠ 1)) :
    V.card.choose n ≤ catalog.card * ∑ j ∈ range (sizeBound n r b + 1), V.card.choose j := by
  let seeds := (range (sizeBound n r b + 1)).biUnion (fun j => V.powersetCard j)
  have cnt : seeds.card ≤ ∑ j ∈ range (sizeBound n r b + 1), V.card.choose j := by
    apply card_biUnion_le.trans
    exact sum_le_sum fun j _ => le_of_eq (card_powersetCard _ _)
  have sub : V.powersetCard n ⊆ catalog.biUnion (fun B => seeds.image (close B)) := by
    intro C hc
    obtain ⟨hcv,hn⟩ := mem_powersetCard.mp hc
    obtain ⟨P,hpc,hp,hcov,havoid⟩ := cover C hc
    obtain ⟨B,hb,hd⟩ := denseMember (by omega : r ≤ C.card) P hp hcov
    obtain ⟨R,hR,hsize,he⟩ :=
      compress C (uniform B (hpc hb)) hd hr (by omega) (havoid B hb)
    rw [hn] at hsize
    have hseed : R ∈ seeds := mem_biUnion.mpr ⟨R.card,
      mem_range.mpr (by omega),mem_powersetCard.mpr ⟨hR.trans hcv, rfl⟩⟩
    exact mem_biUnion.mpr ⟨B,hpc hb,mem_image.mpr ⟨R,hseed,he⟩⟩
  rw [← card_powersetCard n V]
  apply (card_le_card sub).trans
  apply card_biUnion_le.trans
  apply (sum_le_sum (s := catalog) (g := fun _ => seeds.card)
    (fun _ _ => card_image_le)).trans
  rw [sum_const, nsmul_eq_mul, Nat.cast_id]
  exact Nat.mul_le_mul_left _ cnt

#print axioms rowBound

end CoverCount
