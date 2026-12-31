import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

/-! Real-valued inequalities for the fixed readout's adverse test.
No implementation of the list logic is needed. -/
namespace TagFade
noncomputable section

/-- Vary the common reading on unused tags from zero to T with T held fixed. -/
structure Stable (T : ℝ) (u : ℝ → ℝ) : Prop where
  bounds : ∀ a, 0 ≤ a → a ≤ T → 0 ≤ u a ∧ u a ≤ T
  change : ∀ a b, u a ≤ u b + |a - b|

variable {T : ℝ} {u v : ℝ → ℝ}

theorem constant {c : ℝ} (h : 0 ≤ c) (k : c ≤ T) : Stable T (fun _ => c) :=
  ⟨fun _ _ _ => ⟨h, k⟩, fun _ _ => le_add_of_nonneg_right (abs_nonneg _)⟩

theorem reading (T : ℝ) : Stable T (fun a => a) := by
  refine ⟨fun _ h k => ⟨h,k⟩, ?_⟩
  intro a b
  linarith [le_abs_self (a-b)]

theorem complement (h : Stable T u) : Stable T (fun a => T - u a) := by
  constructor
  · intro a ha ka
    exact ⟨sub_nonneg.mpr (h.bounds a ha ka).2, sub_le_self _ (h.bounds a ha ka).1⟩
  · intro a b
    have c := h.change b a
    rw [abs_sub_comm] at c
    linarith

theorem meet (h : Stable T u) (k : Stable T v) :
    Stable T (fun a => min (u a) (v a)) := by
  constructor
  · intro a ha ka
    obtain ⟨p,q⟩ := h.bounds a ha ka
    exact ⟨le_min p (k.bounds a ha ka).1, (min_le_left _ _).trans q⟩
  · intro a b
    rcases le_total (u b) (v b) with l | l
    · rw [min_eq_left l]
      exact (min_le_left _ _).trans (h.change a b)
    · rw [min_eq_right l]
      exact (min_le_right _ _).trans (k.change a b)

theorem join (h : Stable T u) (k : Stable T v) :
    Stable T (fun a => max (u a) (v a)) := by
  constructor
  · intro a ha ka
    obtain ⟨p,q⟩ := h.bounds a ha ka
    exact ⟨p.trans (le_max_left _ _), max_le q (k.bounds a ha ka).2⟩
  · intro a b
    apply max_le
    · exact (h.change a b).trans (add_le_add_right (le_max_left _ _) _)
    · exact (k.change a b).trans (add_le_add_right (le_max_right _ _) _)

/-- Every filled prefix bit has opposite Boolean endpoint values. -/
theorem forced (h : Stable T u) (lo : u 0 = 0) (hi : u T = T)
    {s : ℝ} (hs : 0 ≤ s) (st : s ≤ T) : u s = s := by
  have a := h.change s 0
  have b := h.change T s
  rw [lo, sub_zero, abs_of_nonneg hs] at a
  rw [hi, abs_of_nonneg (sub_nonneg.mpr st)] at b
  linarith

def readTag (T z : ℝ) : ℝ := min T (max 0 (2*T+4*z))
def clip (u w : ℝ) : ℝ := max (-u) (min u w)

theorem high {z : ℝ} (hz : -T/4 ≤ z) : readTag T z = T := by
  unfold readTag
  exact min_eq_left (le_max_of_le_right (by linarith))

theorem transition {t : ℝ} (ht : 0 ≤ t) :
    readTag (max t (1-t)) (-t) = 0 ↔ 1/3 ≤ t := by
  unfold readTag
  have a : t ≤ max t (1-t) := le_max_left _ _
  have b : 1-t ≤ max t (1-t) := le_max_right _ _
  constructor
  · intro h
    by_contra! bad
    have p : 0 < 2 * max t (1-t) + 4 * -t := by linarith
    exact (lt_irrefl (0 : ℝ)) (lt_of_lt_of_eq
      (lt_min (by linarith) (p.trans_le (le_max_right _ _))) h)
  · intro h
    have c : max t (1-t) ≤ 2*t := max_le (by linarith) (by linarith)
    rw [max_eq_left (show 2 * max t (1-t) + 4 * -t ≤ 0 by linarith)]
    exact min_eq_right (ht.trans a)

theorem boundary {h : ℝ} (hp : 0 ≤ h) (hk : h ≤ 1/12) :
    readTag (2/3) (-1/3+h) = 4*h ∧ 4*h ≤ (2/3 : ℝ)/2 := by
  unfold readTag
  rw [show 2*(2/3 : ℝ) + 4*(-1/3+h) = 4*h by linarith]
  exact ⟨by rw [max_eq_right (by linarith), min_eq_right (by linarith)], by linarith⟩

variable {I : Type} [Fintype I]

/-- Perturbations at the transition. Each feature marked true at the
center still covers its negative price. False features cannot help. -/
theorem noExtra (w z : I → ℝ) (present : I → Prop) [DecidablePred present]
    (hw : ∀ i, w i ≤ 0) (hz : ∀ i, 0 ≤ z i)
    (cover : ∀ i, present i → -w i ≤ z i) :
    ∑ i, clip (z i) (w i) ≤ ∑ i, if present i then w i else 0 := by
  apply Finset.sum_le_sum
  intro i _
  unfold clip
  split
  · rename_i p
    exact max_le (by linarith [cover i p]) (min_le_right _ _)
  · exact max_le (neg_nonpos.mpr (hz i)) ((min_le_right _ _).trans (hw i))

/-- Near the transition the original score is still fully charged.
The entire nonempty prefix now incurs a further cost s per bit. -/
theorem nearLoss (w : I → ℝ) (a : I → ℝ → ℝ) (P : Finset I)
    (tp : 0 < T) {s : ℝ} (hs : 0 ≤ s) (ht : s ≤ T/2)
    (stable : ∀ i, Stable T (a i)) (hw : ∀ i, w i ≤ 0)
    (small : ∀ i, a i 0 = T → -w i ≤ T/2)
    (fixed : ∀ i ∈ P, w i = -T ∧ a i 0 = 0 ∧ a i T = T) :
    ∑ i, clip (a i s) (w i) ≤
      (∑ i, if a i 0 = T then w i else 0) - P.card * s := by
  classical
  have st : s ≤ T := by linarith
  have sub (i) : clip (a i s) (w i) ≤
      (if a i 0 = T then w i else 0) - (if i ∈ P then s else 0) := by
    have pos := ((stable i).bounds s hs st).1
    by_cases m : i ∈ P
    · obtain ⟨e,l,h⟩ := fixed i m
      rw [e, forced (stable i) l h hs st, if_pos m, if_neg (by linarith : a i 0 ≠ T)]
      unfold clip
      exact max_le (by linarith) ((min_le_right _ _).trans (by linarith))
    rw [if_neg m, sub_zero]
    unfold clip
    split
    · rename_i e
      have p := (stable i).change 0 s
      rw [e, zero_sub, abs_neg, abs_of_nonneg hs] at p
      exact max_le (by linarith [small i e]) (min_le_right _ _)
    · exact max_le (neg_nonpos.mpr pos) ((min_le_right _ _).trans (hw i))
  have total := Finset.sum_le_sum (s := Finset.univ) (fun i _ => sub i)
  simpa [Finset.sum_sub_distrib, ← Finset.sum_filter] using total

/-- After half the reading range even one fixed bit suffices. -/
theorem farLoss (w : I → ℝ) (a : I → ℝ → ℝ) (j : I)
    {s value : ℝ} (hs : 0 ≤ s) (ht : s ≤ T) (far : T/2 < s)
    (stable : ∀ i, Stable T (a i)) (hw : ∀ i, w i ≤ 0)
    (fixed : w j = -T ∧ a j 0 = 0 ∧ a j T = T) (hv : -T/2 ≤ value) :
    ∑ i, clip (a i s) (w i) < value := by
  classical
  obtain ⟨e,l,h⟩ := fixed
  have sub (i) : clip (a i s) (w i) ≤ if i = j then -s else 0 := by
    unfold clip
    split
    · subst i
      rw [e, forced (stable j) l h hs ht]
      exact max_le le_rfl ((min_le_right _ _).trans (neg_le_neg ht))
    · exact max_le (neg_nonpos.mpr ((stable i).bounds s hs ht).1)
        ((min_le_right _ _).trans (hw i))
  have total := Finset.sum_le_sum (s := Finset.univ) (fun i _ => sub i)
  simp only [Finset.sum_ite_eq', Finset.mem_univ, if_true] at total
  exact total.trans_lt (by linarith)

/-- A slope comparison at arbitrarily small positive steps forces a
comparison with an actual maximizer at the center. The competing vertex
may change completely from step to step. Use z = v(x) for inclusion
and z = v(x) + 4*d for the direction of the missing translation. -/
theorem faceSlope {E : Type} (B : Finset E) (p v : E → ℝ) (m z : ℝ)
    (bound : ∀ b ∈ B, p b ≤ m)
    (steps : ∀ δ : ℝ, 0 < δ → ∃ h : ℝ, 0 < h ∧ h ≤ δ ∧
      ∃ b ∈ B, m + h*z ≤ p b + h*v b) :
    ∃ b ∈ B, p b = m ∧ z ≤ v b := by
  classical
  induction B using Finset.induction_on with
  | empty =>
    obtain ⟨_,_,_,_,h,_⟩ := steps 1 one_pos
    simp at h
  | @insert a B _ ih =>
    have pa := bound a (Finset.mem_insert_self a B)
    by_cases win : p a = m ∧ z ≤ v a
    · exact ⟨a, Finset.mem_insert_self _ _, win⟩
    have exclude : ∃ ε : ℝ, 0 < ε ∧ ∀ h : ℝ, 0 < h → h ≤ ε →
        p a + h*v a < m + h*z := by
      rcases lt_trichotomy (v a) z with lo | eq | hi
      · refine ⟨1, one_pos, fun h hp _ => ?_⟩
        exact add_lt_add_of_le_of_lt pa (mul_lt_mul_of_pos_left lo hp)
      · have lt := pa.lt_of_ne (fun e => win ⟨e, eq.ge⟩)
        refine ⟨1, one_pos, fun h _ _ => ?_⟩
        rw [eq]
        exact add_lt_add_right lt _
      · have lt := pa.lt_of_ne (fun e => win ⟨e, hi.le⟩)
        have pos := sub_pos.mpr hi
        have ep := div_pos (sub_pos.mpr lt) pos
        refine ⟨(m - p a)/(v a - z)/2, by linarith, fun h _ hh => ?_⟩
        have sm : h < (m - p a)/(v a - z) := by linarith
        linarith [(lt_div_iff₀ pos).mp sm]
    obtain ⟨ε,ep,bad⟩ := exclude
    suffices ∃ b ∈ B, p b = m ∧ z ≤ v b by
      obtain ⟨b,hb,c⟩ := this
      exact ⟨b, Finset.mem_insert_of_mem hb, c⟩
    apply ih (fun b hb => bound b (Finset.mem_insert_of_mem hb))
    intro δ dp
    obtain ⟨h,hp,hd,b,hb,le⟩ := steps (min δ ε) (lt_min dp ep)
    rcases Finset.mem_insert.mp hb with e | mem
    · subst b
      exact (not_le.mpr (bad h hp (le_min_iff.mp hd).2) le).elim
    exact ⟨h,hp,(le_min_iff.mp hd).1,b,mem,le⟩

#print axioms constant
#print axioms reading
#print axioms complement
#print axioms meet
#print axioms join
#print axioms forced
#print axioms high
#print axioms transition
#print axioms boundary
#print axioms noExtra
#print axioms nearLoss
#print axioms farLoss
#print axioms faceSlope

end
end TagFade
