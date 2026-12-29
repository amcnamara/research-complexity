import Mathlib.Tactic

namespace DirectArcs.Recovery

/- Zero-based positions. The fault sentinel is m+h.
a is the honest payload extended by h cyclic copies at the end. -/
abbrev Bits := ℕ → Bool

def want (a : Bits) (i h t : ℕ) :=
  if t ≤ i then a t else if t ≤ i+h then a i else a (t-h)

def record (a : Bits) (i h t : ℕ) :=
  if t = i then !(a i) else want a i h t

def Mixed (a : Bits) (i h : ℕ) :=
  ∀ v : Bool, ∃ t, i < t ∧ t < i+h ∧ a t = v

def Before (a b : Bits) (m : ℕ) :=
  a = b ∨ ∃ p, p < m ∧ (∀ t, t < p → a t = b t) ∧ a p = false ∧ b p = true

def Split (a b : Bits) (i j h m : ℕ) :=
  ∃ t, t < m+h ∧ record a i h t = false ∧ record b j h t = true ∧
    ∀ s, s ≤ t → want a i h s ≤ want b j h s

variable {a b : Bits} {i j h m : ℕ}

/-- Even a later discrepancy inside the comparison window cannot
suppress the designated sign through the last position. -/
theorem present (lt : i < j) (mix : Mixed a i h) (v : Bool) :
    ∃ t, i < t ∧ t ≤ i+h ∧ record a j h t = v := by
  obtain ⟨s, lo, hi, hs⟩ := mix v
  by_cases early : s < j
  · exact ⟨s, lo, hi.le, by simp [record, early.ne, want, early.le, hs]⟩
  by_cases bit : a j = v
  · exact ⟨j+1, by omega, by omega, by simp [record, want, show j+1 ≤ j+h by omega, bit]⟩
  · refine ⟨j, lt, by omega, ?_⟩
    simp [record]
    cases v <;> simp_all

theorem oneLeft (lt : i < j) (ok : i < m) (mix : Mixed b i h)
    (pre : ∀ t, t < i → a t = b t) (edge : a i ≤ b i) : Split a b i j h m := by
  have pre' (s : ℕ) (hs : s ≤ i) : want a i h s ≤ want b j h s := by
    simp only [want, if_pos hs, if_pos (hs.trans lt.le)]
    rcases hs.eq_or_lt with rfl | hl
    · exact edge
    · exact le_of_eq (pre s hl)
  cases ha : a i with
  | true =>
    have hb : b i = true := le_antisymm (Bool.le_true _) (ha ▸ edge : true ≤ b i)
    exact ⟨i, by omega, by simp [record, ha],
      by simp [record, want, lt.ne, lt.le, hb], pre'⟩
  | false =>
    obtain ⟨t, lo, hi, ht⟩ := present lt mix true
    refine ⟨t, by omega, by simp [record, lo.ne', want, not_le.mpr lo, hi, ha], ht, ?_⟩
    intro s hs
    by_cases le : s ≤ i
    · exact pre' s le
    · rw [want, if_neg le, if_pos (hs.trans hi), ha]
      exact Bool.false_le _

theorem oneRight (lt : j < i) (ok : j < m) (mix : Mixed a j h)
    (pre : ∀ t, t < j → a t = b t) (edge : a j ≤ b j) : Split a b i j h m := by
  have pre' (s : ℕ) (hs : s ≤ j) : want a i h s ≤ want b j h s := by
    simp only [want, if_pos hs, if_pos (hs.trans lt.le)]
    rcases hs.eq_or_lt with rfl | hl
    · exact edge
    · exact le_of_eq (pre s hl)
  cases hb : b j with
  | false =>
    have ha : a j = false := le_antisymm (hb ▸ edge : a j ≤ false) (Bool.false_le _)
    exact ⟨j, by omega, by simp [record, want, lt.ne, lt.le, ha],
      by simp [record, hb], pre'⟩
  | true =>
    obtain ⟨t, lo, hi, ht⟩ := present lt mix false
    refine ⟨t, by omega, ht, by simp [record, lo.ne', want, not_le.mpr lo, hi, hb], ?_⟩
    intro s hs
    by_cases le : s ≤ j
    · exact pre' s le
    · simp only [want, if_neg le, if_pos (hs.trans hi), hb]
      exact Bool.le_true _

theorem samePlace (pos : 0 < h)
    (p : ℕ) (pm : p < m) (pre : ∀ t, t < p → a t = b t)
    (ha : a p = false) (hb : b p = true) : Split a b i i h m := by
  have weak (s : ℕ) (hs : s ≤ p) : a s ≤ b s := by
    rcases hs.eq_or_lt with rfl | hl
    · rw [ha, hb]; exact Bool.false_le _
    · exact le_of_eq (pre _ hl)
  rcases lt_trichotomy p i with lt | eq | gt
  · refine ⟨p, by omega, by simp [record, want, lt.ne, lt.le, ha],
      by simp [record, want, lt.ne, lt.le, hb], ?_⟩
    intro s hs
    simpa only [want, if_pos (hs.trans lt.le)] using weak s hs
  · subst i
    refine ⟨p+1, by omega, by simp [record, want, show p+1 ≤ p+h by omega, ha],
      by simp [record, want, show p+1 ≤ p+h by omega, hb], ?_⟩
    intro s hs
    unfold want
    split_ifs <;> exact weak _ (by omega)
  · refine ⟨p+h, by omega, ?_, ?_, ?_⟩
    · simp [record, want, show p+h ≠ i by omega, show ¬p+h ≤ i by omega,
        show ¬p+h ≤ i+h by omega, ha]
    · simp [record, want, show p+h ≠ i by omega, show ¬p+h ≤ i by omega,
        show ¬p+h ≤ i+h by omega, hb]
    · intro s hs
      unfold want
      split_ifs <;> exact weak _ (by omega)

/-- Either the first genuine difference occurs now, or an earlier
discrepancy forces a separation with ordered intended digits. -/
theorem separation (pos : 0 < h) (ord : Before a b m)
    (fi : i = m+h ∨ i < m ∧ Mixed b i h)
    (fj : j = m+h ∨ j < m ∧ Mixed a j h) :
    (a = b ∧ i = j) ∨ Split a b i j h m := by
  by_cases eq : i = j
  · subst j
    rcases ord with e | ⟨p,pm,pre,ha,hb⟩
    · exact Or.inl ⟨e,rfl⟩
    · exact Or.inr (samePlace pos p pm pre ha hb)
  right
  have mid : Split a b i j h m ∨
      ((∀ s, s < min i j → a s = b s) ∧ a (min i j) ≤ b (min i j)) := by
    rcases ord with e | ⟨p,pm,pre,ha,hb⟩
    · subst b; exact Or.inr ⟨fun _ _ => rfl, le_rfl⟩
    by_cases early : p < min i j
    · left
      obtain ⟨pi,pj⟩ := lt_min_iff.mp early
      refine ⟨p, by omega, by simp [record, want, pi.ne, pi.le, ha],
        by simp [record, want, pj.ne, pj.le, hb], ?_⟩
      intro s hs
      simp only [want, if_pos (hs.trans pi.le), if_pos (hs.trans pj.le)]
      rcases hs.eq_or_lt with rfl | hl
      · rw [ha, hb]; exact Bool.false_le _
      · exact le_of_eq (pre _ hl)
    right
    refine ⟨fun t ht => pre t (by omega), ?_⟩
    rcases (le_of_not_gt early).eq_or_lt with e | l
    · rw [e, ha, hb]; exact Bool.false_le _
    · exact le_of_eq (pre _ l)
  rcases mid with done | ⟨pre, edge⟩
  · exact done
  rcases lt_or_gt_of_ne eq with lt | gt
  · rw [min_eq_left lt.le] at pre edge
    exact oneLeft lt (by omega) ((fi.resolve_left (by omega)).2) pre edge
  · rw [min_eq_right gt.le] at pre edge
    exact oneRight gt (by omega) ((fj.resolve_left (by omega)).2) pre edge

theorem producer (ok : (a = b ∧ i = j) ∨ Split a b i j h m)
    (t : ℕ) (dom : ∀ s, s < t → record b j h s ≤ record a i h s) :
    want a i h t ≤ want b j h t := by
  rcases ok with ⟨rfl, rfl⟩ | ⟨v, _, l, r, side⟩
  · exact le_rfl
  by_cases early : v < t
  · have bad := dom v early
    rw [l, r] at bad
    exact False.elim ((by decide : ¬ (true ≤ false)) bad)
  exact side t (by omega)

theorem decoder (ok : (a = b ∧ i = j) ∨ Split a b i j h m)
    (dom : ∀ s, s < m+h → record b j h s ≤ record a i h s) : a = b := by
  rcases ok with ⟨eq, _⟩ | ⟨v, hv, l, r, _⟩
  · exact eq
  have bad := dom v hv
  rw [l, r] at bad
  exact False.elim ((by decide : ¬ (true ≤ false)) bad)

#print axioms present
#print axioms oneLeft
#print axioms oneRight
#print axioms samePlace
#print axioms separation
#print axioms producer
#print axioms decoder
end DirectArcs.Recovery
